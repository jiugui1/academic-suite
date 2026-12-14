#!/usr/bin/env python3
"""核查多轮准确率的均值和标准差能否来自整数答对数。仅用 Python 标准库。"""

import argparse
import math
import os
import re
import sys
from fractions import Fraction


def positive(text):
    if not re.fullmatch(r"[0-9]{1,30}", text) or int(text) < 1:
        raise argparse.ArgumentTypeError("请输入正整数（最多 30 位）")
    return int(text)


def interval(text):
    """按显示小数位确定半个末位单位，保留两个舍入端点。"""
    text = text.strip()
    if text.endswith("%"):
        text = text[:-1]
    if len(text) > 60 or not re.fullmatch(r"(?:[0-9]+(?:\.[0-9]+)?|\.[0-9]+)", text):
        raise argparse.ArgumentTypeError("请用普通十进制百分数，保留末尾的零")
    value = Fraction(text)
    if value > 100:
        raise argparse.ArgumentTypeError("百分制输入应在 0 到 100 之间")
    half = Fraction(1, 2 * 10 ** len(text.partition(".")[2]))
    return max(0, value - half), min(100, value + half)


def total_bounds(n, runs, mean):
    scale = Fraction(n * runs, 100)
    return math.ceil(mean[0] * scale), math.floor(mean[1] * scale)


class SearchLimit(Exception):
    pass


def search(n, runs, totals, sd, divisor, max_nodes):
    """返回非降序答对数元组，穷尽后无解返回 None。每个口径单独计数。"""
    nodes = 0

    def visit(k, total, minimum, low, high):
        nonlocal nodes
        nodes += 1
        if nodes > max_nodes:
            raise SearchLimit
        # 剩余 k 个数尽量均分时平方和最小。整数的平方与自身同奇偶。
        base, extra = divmod(total, k)
        smallest = k * base**2 + extra * (2 * base + 1)
        low = max(low, smallest)
        low += (total - low) % 2
        if low > high or low > total * n:
            return None
        if low == smallest:
            return (base,) * (k - extra) + (base + 1,) * extra
        if k == 1:
            return None
        # 固定最小的一个，剩余各数的取值不超过 n。跳过顺序不同的重复解。
        for x in range(max(minimum, total - (k - 1) * n), base + 1):
            tail = visit(k - 1, total - x, x, low - x*x, high - x*x)
            if tail is not None:
                return (x,) + tail
        return None

    # 总答对数为 S，平方和为 Q。标准差² = (100/n)² * (Q - S²/runs) / divisor。
    lower, upper = ((bound * Fraction(n, 100))**2 * divisor for bound in sd)
    for s in range(totals[0], totals[1] + 1):
        offset = Fraction(s * s, runs)
        result = visit(runs, s, 0, math.ceil(lower + offset), math.floor(upper + offset))
        if result is not None:
            return result
    return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--n", type=positive, required=True, help="每轮题数")
    parser.add_argument("--runs", type=positive, required=True, help="等权轮数")
    parser.add_argument("--mean", type=interval, required=True, help="百分制均值，保留原小数位")
    parser.add_argument("--sd", type=interval, help="轮间标准差（百分点），省略则仅核查均值")
    parser.add_argument("--mode", choices=["sample", "population", "both"], default="both",
                        help="样本、总体或两者（默认两者）")
    parser.add_argument("--max-nodes", type=positive, default=200_000,
                        help="每种口径的搜索节点上限（默认 200000）")
    args = parser.parse_args()
    n, runs = args.n, args.runs
    print("假设每轮题数相同，每题一次二值计分，各轮等权，直接汇总未舍入的准确率。")
    print("按显示精度保留两侧舍入边界。仅核查算术相容性，不能验证原始数据或用于标准误、置信区间。")
    totals = total_bounds(n, runs, args.mean)
    first, last = totals
    if first > last:
        print(f"均值不相容，{n*runs} 次计分中没有整数总答对数落在舍入区间。")
        return
    possible = str(first) if first == last else f"{first} 到 {last}"
    if args.sd is None:
        base, extra = divmod(first, runs)
        example = f"{runs-extra} 轮各答对 {base} 题"
        if extra:
            example += f"，另 {extra} 轮各答对 {base+1} 题"
        print(f"均值相容，总答对数可为 {possible}。例如 {example}。")
        return
    print(f"均值允许的总答对数为 {possible}。")
    for mode, label, divisor in (("sample", "样本标准差", runs-1), ("population", "总体标准差", runs)):
        if args.mode not in (mode, "both"):
            continue
        if divisor == 0:
            print(f"{label}未定义，仅有一轮。")
            continue
        if runs > 200:
            print(f"{label}未判定，联合搜索最多支持 200 轮。")
            continue
        try:
            result = search(n, runs, totals, args.sd, divisor, args.max_nodes)
        except SearchLimit:
            print(f"{label}未判定，已达到 {args.max_nodes} 个搜索节点的上限。")
            continue
        if result is None:
            print(f"{label}不相容，没有整数答对数组合能同时满足均值与标准差。")
        else:
            print(f"{label}相容，例如各轮答对数为 {list(result)}。")


if __name__ == "__main__":
    if sys.platform == "win32" and not os.getenv("PYTHONIOENCODING"):
        for stream in (sys.stdout, sys.stderr):
            if not stream.isatty():
                stream.reconfigure(encoding="utf-8")
    main()
