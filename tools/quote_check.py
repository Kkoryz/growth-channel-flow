"""课程引语核对（0 调用）：每条出处回本地原文逐字比对，查长度。

用法：python tools/quote_check.py <md 文件或目录>...    自检：--selftest
认的写法：`slug/NN "英文引语"`、`vs/<文件名开头>/00 "..."`（video_script_1215 的口播材料，含 george_blackman/ 子目录）、`sg/<字幕文件名开头>/00 "..."`（seo_geo_courses_1208 的 YouTube 字幕；web_ 开头的是网页摘要、不是原文，不认）、`tiktok/<课>/NN "..."`、`meta/<课>/NN "..."`、`MS/NN "中文"`；`slug/00` = 课程总览和 _doc/_course 附件；引语里的 … 当省略，分段核对；
同一个反引号里可以有多句 "…"、"…"。只认反引号里的出处。
引用台账 .csv（ledger/citations.csv，列 slug,lesson_no,quote）：每行按 slug/lesson_no 回原文核对（slug 写 - 的"课程没讲"行跳过，
source_type 以 missing_local 结尾的当"本地课程文件缺失"单列）；有 slug、lesson_no、quote 三列的 csv 都这样读，其余 csv 跳过；文件名是 citations.csv 却读不到这三列或一条都没读到，算问题。
规则：英文 ≤15 词，中文 ≤15 字（CLAUDE.md 通用红线 5）；原文去空白、统一引号后要能找到。
"""
import csv
import glob
import os
import re
import sys

ROOT = "D:/korey_seo/scratch_offload"
BASES = {
    "MS": f"{ROOT}/mediastorm_1209/yingshijufeng_editing_course",
    "tiktok": f"{ROOT}/local_b2c_courses_1210/tiktok",
    "meta": f"{ROOT}/local_b2c_courses_1210/meta",
    "brightlocal": f"{ROOT}/local_b2c_courses_1210/brightlocal",
    "whitespark": f"{ROOT}/local_b2c_courses_1210/whitespark",
    "klaviyo": f"{ROOT}/local_b2c_courses_1210/klaviyo",
}
CXL = f"{ROOT}/cxl_1209/courses"
SG = f"{ROOT}/seo_geo_courses_1208/transcripts"
FREE = f"{ROOT}/free_sources_1212"  # free/<stem>/00：免费公开材料（官方文档、从业者长文、YouTube 字幕），不是课
VS = f"{ROOT}/video_script_1215"  # vs/<stem>/00：口播脚本免费材料（长文、通讯、YouTube/B 站字幕），子目录 george_blackman/ 也找
ALIAS = {"ppc": "plan-validate-and-scale-your-ppc-campaigns"}
CITE = re.compile(r"`([A-Za-z][\w-]*(?:/[\w-]+)*/(\d{2})[\w-]*)\s+((?:\"[^\"`]+\"[、，,\s]*)+)`")
QUOTE = re.compile(r"\"([^\"`]+)\"")
_cache = {}


def norm(s):
    s = s.replace("\u2019", "'").replace("\u2018", "'").replace("\u201c", '"').replace("\u201d", '"')
    return re.sub(r"\s+", "", s).lower()


def files(path, nn):
    path = re.sub(r"^local_b2c_courses_1210/", "", path)
    parts = path.split("/")
    head = parts[0]
    if head == "free":
        stem = parts[1] if len(parts) > 2 else ""
        return glob.glob(os.path.join(FREE, f"{stem}*.txt")) if stem else []
    if head == "vs":
        stem = parts[1] if len(parts) > 2 else ""
        return (glob.glob(os.path.join(VS, f"{stem}*.txt")) + glob.glob(os.path.join(VS, "*", f"{stem}*.txt"))) if stem else []
    if head == "sg":
        stem = parts[1] if len(parts) > 2 else ""
        return [] if not stem or stem.startswith("web_") else glob.glob(os.path.join(SG, f"{stem}*.txt"))
    if head in BASES:
        d = BASES[head] if head == "MS" else os.path.join(BASES[head], *parts[1:-1])
    else:
        d = os.path.join(CXL, ALIAS.get(head, head), *parts[1:-1])
    return glob.glob(os.path.join(d, f"{nn}_*")) + (glob.glob(os.path.join(d, "_*.txt")) if nn == "00" else [])


def text(fs):
    key = tuple(fs)
    if key not in _cache:
        _cache[key] = norm("".join(open(f, encoding="utf-8", errors="ignore").read() for f in fs if os.path.isfile(f)))
    return _cache[key]


def too_long(q):
    cjk = len(re.findall(r"[\u4e00-\u9fff]", q))
    return cjk > 15 if cjk else len(q.split()) > 15


BARE = re.compile(r"^\s*-\s+([A-Za-z][\w-]*(?:/[\w-]+)*/(\d{2})[\w-]*)\s+((?:\"[^\"`]+\"[、，,\s]*)+)$")  # front matter citations：列表行不带反引号也认
SAME = re.compile(r"同课\s*`((?:\"[^\"`]+\"[、，,\s]*)+)`")  # 同课 `"..."` = 同一文件里上一条出处的课


known = []  # 已标"本地课程文件缺失"的出处：单列，不算 FAIL


def verify(where, path, nn, q, line, bad):
    """一句引语回原文核对 + 查长度（md 和 csv 共用）。"""
    fs = files(path, nn)
    if not fs and "本地课程文件缺失" in line:
        known.append(f"{where} 本地课程文件缺失（已标注，不算问题）")
    elif not fs:
        bad.append(f"{where} 找不到课程文件")
    elif any(norm(p) not in text(fs) for p in re.split(r"…|\.\.\.", q) if p.strip()):
        bad.append(f"{where} 原文里没有「{q[:40]}」")
    if too_long(q):
        bad.append(f"{where} 引语超长「{q[:40]}」")


def check_csv(path):
    """引用台账：slug,lesson_no,quote 三列；lesson_no 补成两位。"""
    with open(path, encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    name = os.path.basename(path)
    if not rows or not {"slug", "lesson_no", "quote"} <= set(rows[0]):
        return 0, ([f"{name} 是引用台账，但没读到 slug、lesson_no、quote 三列的数据行"] if name == "citations.csv" else [])
    bad, n = [], 0
    for i, r in enumerate(rows, 2):
        if (r["slug"] or "").strip() in ("", "-"):  # 课程没讲的行（slug 写 -）：没有出处可核
            continue
        n += 1
        nn = str(r["lesson_no"] or "").strip().zfill(2)
        path_ = f"{r['slug'].strip()}/{nn}"
        note = "本地课程文件缺失" if (r.get("source_type") or "").endswith("missing_local") else ""
        verify(f"{name}:{i} {path_}", path_, nn, r["quote"].strip(), note, bad)
    if not n and name == "citations.csv":
        bad.append(f"{name} 一条能核对的引用都没读到")
    return n, bad


def check(md):
    if md.endswith(".csv"):
        return check_csv(md)
    bad, n, last = [], 0, None
    for i, line in enumerate(open(md, encoding="utf-8"), 1):
        hits = [(m.start(), m.group(1), m.group(2), m.group(3)) for m in CITE.finditer(line)]
        hits += [(m.start(), None, None, m.group(1)) for m in SAME.finditer(line)]
        if not hits and (m := BARE.match(line.rstrip("\n"))):
            hits = [(m.start(), m.group(1), m.group(2), m.group(3))]
        for _, path, nn, qs in sorted(hits, key=lambda h: h[0]):
            if path is None:
                if last is None:
                    bad.append(f"{os.path.basename(md)}:{i} 同课 前面没有出处"); continue
                path, nn = last
            else:
                path = path[: path.rfind("/" + nn)] + "/" + nn
                last = (path, nn)
            for q in QUOTE.findall(qs):
                n += 1
                verify(f"{os.path.basename(md)}:{i} {path}", path, nn, q, line, bad)
    return n, bad


def main(args):
    mds = []
    for a in args:
        mds += [f for e in ("md", "csv") for f in glob.glob(os.path.join(a, f"**/*.{e}"), recursive=True)] if os.path.isdir(a) else [a]
    total, bad = 0, []
    for md in mds:
        n, b = check(md)
        total += n
        bad += b
    for k in known:
        print("  · " + k)
    for b in bad:
        print("  - " + b)
    print(f"{total} 条引语，{len(bad)} 个问题")
    print("RESULT " + ("FAIL" if bad else "PASS"))
    sys.exit(1 if bad else 0)


def selftest():
    import tempfile
    ok, wrong = 'growth-strategy/04 "It comes down to five things."', 'growth-strategy/04 "We guarantee page one rankings."'
    assert files("growth-strategy/04", "04"), "本机没有 cxl_1209 课程原文，自检跑不了"
    with tempfile.TemporaryDirectory() as d:
        md = os.path.join(d, "a.md")
        with open(md, "w", encoding="utf-8") as f:
            f.write(f"x `{ok}` y\n- {ok}\nz `{wrong}`\n同课 `\"It comes down to five things.\"`\n")
        n, bad = check(md)
        assert n == 4 and len(bad) == 1 and "原文里没有" in bad[0], (n, bad)
        cz = os.path.join(d, "citations.csv")
        with open(cz, "w", encoding="utf-8", newline="") as f:
            f.write('slug,lesson_no,quote,source_type\ngrowth-strategy,4,"It comes down to five things.",transcript\n'
                    '-,-,课程没讲：Claude 规则,-\nno-such-course,01,"x",transcript\n'
                    'growth-strategy,04,"' + " ".join(["w"] * 16) + '",transcript\n')
        n, bad = check(cz)
        assert n == 3 and len(bad) == 3 and "找不到课程文件" in bad[0] and "超长" in bad[2], (n, bad)
        with open(cz, "w", encoding="utf-8") as f:
            f.write("a,b\n1,2\n")
        assert check(cz)[1], "列不对的引用台账要报问题"
    if files("vs/gb_your-hook-is-too-long/00", "00"):  # 口播材料根：子目录里的通讯也能找到
        assert norm("Your hook should only contain critical information.") in text(files("vs/gb_your-hook-is-too-long/00", "00"))
        assert not files("vs//00", "00")
    print("selftest ok: quote_check")


if __name__ == "__main__":
    if sys.argv[1:] == ["--selftest"]:
        sys.exit(selftest())
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    main(sys.argv[1:])
