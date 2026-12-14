"""离线记录和核对稿件主张所依赖文件的 SHA-256 指纹。"""
import argparse
import csv
import hashlib
import json
import os
from pathlib import Path, PureWindowsPath
import re
import stat
import sys


HEADER = ["claim_id", "location", "path", "sha256"]
NOTE = "指纹仅核对文件字节。变动或缺失需重核对应主张，指纹不能判定结论真假。"
DEVICE = re.compile(r"^(CON|PRN|AUX|NUL|CONIN\$|CONOUT\$|(?:COM|LPT)[1-9¹²³]) *(\.|$)", re.I)


def local_stat(path):
    info = path.lstat()
    if (stat.S_ISLNK(info.st_mode) or
            getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT):
        raise ValueError(f"不接受符号链接、目录联接或其他重解析点 {path}")
    return info


def local_path(raw, beside=None):
    raw = os.fspath(raw)
    if raw.replace("\\", "/").startswith("//"):
        raise ValueError("不接受 UNC 或设备路径")
    if beside and Path(raw).parent == Path("."):
        raw = beside / raw
    path = Path(os.path.abspath(raw))
    if path.as_posix().startswith("//"):
        raise ValueError("不接受 UNC 路径")
    if ":" in path.name or DEVICE.match(path.name):
        raise ValueError("不接受备用数据流或设备名")
    for parent in reversed(path.parents):
        local_stat(parent)
    return path


def relative_file(raw):
    # Apply Windows path rules even when verifying the same CSV on POSIX.
    path = PureWindowsPath(raw)
    if (path.anchor or not path.parts or ":" in raw or "\0" in raw
            or any(part == ".." or part.endswith((".", " ")) or DEVICE.match(part)
                   for part in path.parts)):
        raise ValueError(f"仅接受清单目录内的相对文件路径 {raw!r}")
    return Path(*path.parts)


def fingerprint(root, relative):
    path = root
    try:
        for part in relative.parts:
            path /= part
            info = local_stat(path)
        if not stat.S_ISREG(info.st_mode):
            raise ValueError(f"证据必须是普通文件 {relative}")
        digest = hashlib.sha256()
        with path.open("rb") as stream:
            for block in iter(lambda: stream.read(1024 * 1024), b""):
                digest.update(block)
        end = local_stat(path)
        if not os.path.samestat(info, end) or info.st_mtime_ns != end.st_mtime_ns or info.st_size != end.st_size:
            raise ValueError(f"读取期间文件有变动，请重试 {relative}")
        return digest.hexdigest()
    except (FileNotFoundError, NotADirectoryError):
        return None


def read_manifest(path, snapshot):
    if not stat.S_ISREG(local_stat(path).st_mode):
        raise ValueError("清单必须是普通文件")
    with path.open(encoding="utf-8-sig", newline="") as stream:
        rows = csv.reader(stream, strict=True)
        if next(rows, None) != HEADER:
            raise ValueError("表头须为 " + ",".join(HEADER))
        entries = []
        for row in rows:
            if not row:
                continue
            if len(row) != 4 or not all(field.strip() for field in row[:3]):
                raise ValueError(f"第 {rows.line_num} 行须为四列且前三列非空")
            if not (snapshot and not row[3]) and not re.fullmatch(r"[a-fA-F0-9]{64}", row[3]):
                raise ValueError(f"第 {rows.line_num} 行缺少有效的 SHA-256")
            entries.append((row, relative_file(row[2])))
        if not entries:
            raise ValueError("清单不能为空")
        return entries


def check(manifest, snapshot=None):
    source = local_path(manifest)
    target = None
    if snapshot is not None:
        if not snapshot:
            raise ValueError("请指定新清单文件名")
        target = local_path(snapshot, beside=source.parent)
        if target.parent != source.parent:
            raise ValueError("新清单必须与原清单同目录，以保持相对路径有效")
    entries = read_manifest(source, target is not None)
    hashes, affected = {}, []
    for (claim, location, raw, expected), relative in entries:
        if relative not in hashes:
            hashes[relative] = fingerprint(source.parent, relative)
        actual = hashes[relative]
        if actual is None or (expected and actual != expected.lower()):
            affected.append(dict(claim_id=claim, location=location, path=raw,
                                 status="missing" if actual is None else "changed",
                                 expected_sha256=expected, actual_sha256=actual))
    saved = None
    if target and not affected:
        with target.open("x", encoding="utf-8", newline="") as stream:
            writer = csv.writer(stream)
            writer.writerow(HEADER)
            writer.writerows([*row[:3], hashes[relative]] for row, relative in entries)
        saved = str(target)
    return dict(status="needs_review" if affected else "ok", rows=len(entries),
                files=len(hashes), snapshot=saved, affected=affected, note=NOTE)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, epilog="退出码 0 成功，1 有变动或缺失，2 输入或读取错误。")
    parser.add_argument("manifest", help="UTF-8 CSV，表头 " + ",".join(HEADER))
    parser.add_argument("--snapshot", metavar="NEW.csv", help="在清单同目录新建指纹清单，输入的 sha256 可留空，不覆盖已有文件")
    parser.add_argument("--json", action="store_true", help="输出 JSON")
    args = parser.parse_args(argv)
    try:
        result = check(args.manifest, args.snapshot)
    except (ValueError, OSError, csv.Error) as exc:
        error = dict(status="error", error=str(exc))
        print(json.dumps(error) if args.json else f"错误 {exc}", file=sys.stdout if args.json else sys.stderr)
        return 2
    if args.json:
        print(json.dumps(result, ensure_ascii=False))
    else:
        print(f"{result['status']}  清单 {result['rows']} 行，证据 {result['files']} 份")
        if result["snapshot"]:
            print("已另存", result["snapshot"])
        elif args.snapshot:
            print("有证据变动或缺失，未创建新清单。")
        for item in result["affected"]:
            print("{status}  {claim_id}  {location}  {path}".format(**item))
        print(NOTE)
    return int(bool(result["affected"]))


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    sys.exit(main())
