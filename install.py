"""Install a verified local Codex skill from a ZIP or an extracted folder."""
import argparse
import hashlib
from pathlib import Path
import os
import stat
import sys
import tempfile
from zipfile import ZipFile, BadZipFile

NAME = "academic-suite-open"
INDEX_SHA = "3893bcc18b02e20aa8591aea2846cbf211df50d178d34dff8a39d10525958b38"
SOURCE = Path(__file__).resolve().parent


def parse_index(b):
    if hashlib.sha256(b).hexdigest() != INDEX_SHA:
        raise ValueError("Checksum list differs from the release.")
    files = {}
    for line in b.decode("utf-8").splitlines():
        sha, key = line.split("  ", 1)
        if (key in files or "\\" in key or ":" in key or
                any(x in {"", ".", ".."} for x in key.split("/"))):
            raise ValueError("Invalid package path")
        files[key] = sha
    if "SKILL.md" not in files:
        raise ValueError("Missing SKILL.md")
    return files


def read_release(key, archive):
    if archive:
        return archive.read(key)
    p = SOURCE / key
    if not p.resolve().is_relative_to(SOURCE) or not p.is_file():
        raise ValueError(f"Missing or invalid file: {key}")
    return p.read_bytes()


def verify_existing(target, files):
    if not target.is_dir():
        raise ValueError(f"No installed skill at {target}")
    for rel, expected in files.items():
        item = target / rel
        if not item.is_file() or not item.resolve().is_relative_to(target.resolve()):
            raise ValueError(f"Missing or invalid file: {rel}")
        if hashlib.sha256(item.read_bytes()).hexdigest() != expected:
            raise ValueError(f"Changed file: {rel}")
    print(f"OK. {len(files)} release files verified at {target}")


def install(root, verify, archive):
    files = parse_index(read_release("checksums.sha256", archive))
    target = root / NAME
    if verify:
        verify_existing(target, files)
        return
    if os.path.lexists(target):
        raise FileExistsError(f"Existing install unchanged: {target}. Use --verify or choose --skills-dir.")
    if root.is_relative_to(SOURCE / NAME):
        raise ValueError("Choose a destination outside the source skill.")
    root.mkdir(parents=True, exist_ok=True)
    print(f"Checking and installing {len(files)} files in {target} ...", flush=True)
    with tempfile.TemporaryDirectory(prefix=".as-", dir=root) as temporary:
        stage = Path(temporary) / "s"
        for rel, expected in files.items():
            content = read_release(NAME + "/" + rel, archive)
            if hashlib.sha256(content).hexdigest() != expected:
                raise ValueError(f"Changed release file: {rel}")
            new = stage / rel
            new.parent.mkdir(parents=True, exist_ok=True)
            with new.open("xb") as h:
                h.write(content)
            if os.name != "nt" and content.startswith(b"#!"):
                new.chmod(new.stat().st_mode | stat.S_IXUSR)
        if os.path.lexists(target):
            raise FileExistsError(f"Existing install unchanged: {target}")
        stage.rename(target)
    print(f"Installed {NAME}. Restart Codex if it does not appear.")


def main():
    if sys.version_info < (3, 10):
        sys.exit("Use Python 3.10 or newer.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--skills-dir", type=Path, default=Path.home()/".agents"/"skills",
                        help="Parent folder, default ~/.agents/skills")
    parser.add_argument("--verify", action="store_true", help="Verify installed release files without writing")
    args = parser.parse_args()
    root = args.skills_dir.expanduser().resolve()
    launch = Path(sys.argv[0]).resolve()
    if launch.suffix.lower() == ".zip":
        with ZipFile(launch) as z:
            install(root, args.verify, z)
    else:
        install(root, args.verify, None)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, BadZipFile) as error:
        sys.exit(f"Install stopped: {error}")
