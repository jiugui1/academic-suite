#!/usr/bin/env python3
"""按输入顺序逐对比较本地 UTF-8 CSV 的非空唯一键。只输出统计量。"""

import argparse
import csv
from hashlib import sha256
from itertools import combinations
import json
import os
from pathlib import Path
import stat
import sys


class InputError(Exception):
    """可向用户显示的输入问题，不包含字段内容。"""


def read_group(stream, column, mode):
    reader = csv.reader(stream, strict=True)
    header = next(reader, None)
    if not header or header.count(column) != 1:
        raise InputError("表头应包含且仅包含一个指定列。")
    index = header.index(column)
    keys = set()
    total = missing = 0
    for row in reader:
        total += 1
        if row and len(row) != len(header):
            raise InputError(f"截至第 {reader.line_num} 行的记录列数与表头不符。")
        value = row[index] if row else ""
        key = " ".join(value.split()) if mode == "text" else value.strip()
        if key:
            keys.add(sha256(key.encode("utf-8")).digest())
        else:
            missing += 1
    stats = dict(rows=total, missing=missing, unique=len(keys),
                 duplicates=total - missing - len(keys))
    return stats, keys


def compare(paths, columns, mode):
    if len(paths) < 2:
        raise InputError("请提供至少两份 CSV。")
    if len(columns) == 1:
        columns = columns * len(paths)
    if len(columns) != len(paths) or not all(c.strip() for c in columns):
        raise InputError("请给出一个公共列名，或按文件顺序为每份 CSV 分别指定 -c。")
    groups = []
    keysets = []
    for i, (path, column) in enumerate(zip(paths, columns), start=1):
        try:
            if str(path).replace("\\", "/").startswith("//"):
                raise InputError("请使用本地普通文件。")
            path = Path(os.path.abspath(path))
            for item in (*reversed(path.parents), path):
                info = item.lstat()
                if (stat.S_ISLNK(info.st_mode) or
                        getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT):
                    raise InputError("请使用本地普通文件，避免链接或重解析点。")
            if not stat.S_ISREG(info.st_mode):
                raise InputError("请使用本地普通文件。")
            with path.open("r", encoding="utf-8-sig", newline="") as stream:
                stats, keys = read_group(stream, column, mode)
        except InputError as exc:
            raise InputError(f"第 {i} 份文件，{exc}") from None
        except (OSError, UnicodeError, csv.Error):
            raise InputError(f"第 {i} 份文件无法读取。请检查路径、UTF-8 编码、CSV 格式和字段长度。") from None
        groups.append(dict(group=i, **stats))
        keysets.append(keys)
    pairs = []
    for i, j in combinations(range(len(keysets)), 2):
        a, b = keysets[i], keysets[j]
        n = len(a & b)
        pairs.append(dict(left=i+1, right=j+1, overlap=n,
                          left_pct=100 * n / len(a) if a else None,
                          right_pct=100 * n / len(b) if b else None))
    return dict(mode=mode, groups=groups, pairs=pairs)


def display(report):
    def pct(value):
        return "无分母" if value is None else f"{value:.4g}%"

    print("按输入顺序编号。重复行指同一非空键首次出现以外的行。")
    print("组\t总行数\t空缺\t唯一键\t重复行")
    for g in report["groups"]:
        print("{group}\t{rows}\t{missing}\t{unique}\t{duplicates}".format(**g))
    print("占比分母为各组非空唯一键数。键相同本身不能判定泄漏或解答相同。")
    print("左组\t右组\t交集\t占左组\t占右组")
    for p in report["pairs"]:
        print(p["left"], p["right"], p["overlap"],
              pct(p["left_pct"]), pct(p["right_pct"]), sep="\t")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", type=Path, nargs="+", help="每组一份带表头的 CSV，至少两组")
    parser.add_argument("-c", "--column", action="append", help="公共列名（默认 id）。列名不同时按文件顺序重复 -c")
    parser.add_argument("--mode", choices=("id", "text"), default="id",
                        help="id 仅去首尾空白，text 另将连续空白折叠成一个空格。均保留大小写、标点和前导零")
    parser.add_argument("--json", action="store_true", help="输出 JSON。双侧百分比按各组非空唯一键计算，分母为零时输出 null")
    args = parser.parse_args(argv)
    # 长题干或同一行的其他字段可能超过 csv 模块默认长度限制。
    old_limit = csv.field_size_limit(64 * 1024 * 1024)
    try:
        report = compare(args.files, args.column or ["id"], args.mode)
    except InputError as exc:
        parser.error(str(exc))
    finally:
        csv.field_size_limit(old_limit)
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        display(report)


if __name__ == "__main__":
    if sys.platform == "win32" and not os.getenv("PYTHONIOENCODING"):
        for stream in (sys.stdout, sys.stderr):
            if not stream.isatty():
                stream.reconfigure(encoding="utf-8")
    main()
