"""每个 skill 的步骤表：每一步要么课程引语核对通过，要么写明"课程没讲"和做法来源（0 调用）。

用法：python tools/step_check.py [--gaps] [skill 目录或 SKILL.md ...]（不给就查 .claude/skills/*/SKILL.md）
--gaps：另外列出全部"课程没讲"的步骤（待找课清单），"Claude 规则（待找课）"排在前面（业主 12-12）。
步骤表 = 表头里有"课程引用 / 课程出处 / 出处 / 依据"的 Markdown 表。每一行：
- 有反引号出处（`slug/NN "引语"`）：每句都要在原文逐字找到、不超长（同 quote_check）；
- 没有能核对的出处：这一格必须有"课程没讲"，后面写做法来源（业主、profile、红线、第 N 步、某工具或开源项目……）；
- 都不是：不通过。"（推断）"不算出处（业主 12-11：课程没讲就照实写，不拿推断当方法）。
"""
import glob
import os
import re
import sys

sys.path.insert(0, os.path.dirname(__file__))
from quote_check import CITE, QUOTE, files, norm, text, too_long  # noqa: E402

HEAD = re.compile(r"课程引用|课程出处|出处|依据")
SOURCE = re.compile(r"课程没讲[^|]{2,}")
GAPS = []   # (skill, 第一格, 课程没讲后面的话)


def cells(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def check(md):
    bad, ok, rows = [], 0, 0
    col = None
    for i, line in enumerate(open(md, encoding="utf-8"), 1):
        if not line.startswith("|"):
            col = None
            continue
        c = cells(line)
        if col is None:
            hit = [k for k, x in enumerate(c) if HEAD.search(x)]
            col = hit[-1] if hit else -1
            continue
        if col < 0 or set(line.strip()) <= set("|-: "):
            continue
        rows += 1
        cell = c[col] if col < len(c) else ""
        whole = line
        cites = list(CITE.finditer(whole))
        problems = []
        for m in cites:
            path, nn = m.group(1), m.group(2)
            path = path[: path.rfind("/" + nn)] + "/" + nn
            fs = files(path, nn)
            for q in QUOTE.findall(m.group(3)):
                if not fs:
                    problems.append(f"{path} 找不到课程文件")
                elif any(norm(p) not in text(fs) for p in re.split(r"…|\.\.\.", q) if p.strip()):
                    problems.append(f"{path} 原文里没有「{q[:30]}」")
                if too_long(q):  # 原文找不到也照样查长度
                    problems.append(f"{path} 引语超长")
        g = SOURCE.search(whole)
        if g:
            GAPS.append((os.path.basename(os.path.dirname(md)), c[0][:16], g.group(0)[:90]))
        if not cites and not SOURCE.search(cell):
            problems.append("没有能核对的课程出处，也没写「课程没讲 + 做法来源」")
        if "（推断）" in whole or "(推断)" in whole:
            problems.append("还有「（推断）」：课程没讲的部分改写成「课程没讲：做法来源」")
        if re.search(r"`/\d{2}", whole):
            problems.append("出处缺课程名（`/NN` 开头），核对不了")
        if problems:
            bad.append(f"{md.split('skills')[-1].lstrip(os.sep + '/')}:{i} 第一格「{c[0][:12]}」：" + "；".join(problems))
        else:
            ok += 1
    return rows, ok, bad


def main(args):
    gaps = "--gaps" in args
    args = [a for a in args if a != "--gaps"]
    targets = args or glob.glob(os.path.join(os.path.dirname(__file__), "..", ".claude", "skills", "*", "SKILL.md"))
    mds = []
    for a in targets:
        mds += [os.path.join(a, "SKILL.md")] if os.path.isdir(a) else [a]
    all_bad = []
    for md in sorted(mds):
        rows, ok, bad = check(md)
        if rows:
            print(f"{os.path.basename(os.path.dirname(md)):28s} 步骤 {rows:3d}  通过 {ok:3d}  不通过 {len(bad):3d}")
        all_bad += bad
    for b in all_bad:
        print("  - " + b)
    if gaps:
        mine = [g for g in GAPS if "Claude 规则" in g[2]]
        print(f"\n待找课：{len(GAPS)} 步（其中 Claude 规则 {len(mine)} 步）")
        print("| skill | 步骤 | 课程没讲 |\n|---|---|---|")
        for s, step, why in sorted(GAPS, key=lambda g: ("Claude 规则" not in g[2], g[0])):
            print(f"| {s} | {step} | {why} |")
    print("RESULT " + ("FAIL" if all_bad else "PASS"))
    sys.exit(1 if all_bad else 0)


if __name__ == "__main__":
    main(sys.argv[1:])
