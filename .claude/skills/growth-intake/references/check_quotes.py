# 核对 business_model.md 里每条引语是否在原文件中（去标点、转小写后子串匹配）
import re, sys, glob, os, unicodedata
SP = r"C:/Users/zhouk/AppData/Local/Temp/claude/s/900607740563/scratchpad/course_notes3/business_model.md"
CXL = r"D:/korey_seo/scratch_offload/cxl_1209/courses"
LOC = r"D:/korey_seo/scratch_offload/local_b2c_courses_1210"
def norm(s):
    s = unicodedata.normalize("NFKC", s).lower()
    return re.sub(r"[^0-9a-z]", "", s)
def files_for(path):
    d, n = path.rsplit("/", 1)
    out = []
    for root, kind in ((CXL, "cxl"), (LOC, "loc")):
        pat = f"{root}/{d}/{n}_*"
        for f in glob.glob(pat):
            if f.endswith((".txt", ".md")) and "_doc_" not in f:
                out.append((f, kind))
    return out
rx = re.compile(r'^- (S\d+) (\S+/\d\d) "(.+?)"(.*)$')
bad = 0; total = 0; ids = {}
for line in open(SP, encoding="utf-8"):
    m = rx.match(line.rstrip("\n"))
    if not m: continue
    sid, path, q, tail = m.groups(); total += 1
    ids[sid] = path
    words = len(q.split())
    fs = files_for(path)
    if not fs:
        print("找不到文件", sid, path); bad += 1; continue
    nq = norm(q); in_tr = in_pg = False
    for f, kind in fs:
        t = norm(open(f, encoding="utf-8-sig", errors="ignore").read())
        if nq in t:
            if f.endswith(".page.txt") or kind == "loc": in_pg = True
            else: in_tr = True
    if words > 15: print("超15词", sid, words); bad += 1
    if not (in_tr or in_pg): print("对不上", sid, path, q); bad += 1
    elif in_pg and not in_tr and "（页面）" not in tail:
        print("缺（页面）标记", sid, path); bad += 1
print(f"引语共 {total} 条，问题 {bad} 条")
# 统计每个模式 Top 渠道行引用了多少条不同出处
for line in open(SP, encoding="utf-8"):
    m = re.match(r"^- \[([A-F])\] ", line)
    if m:
        s = set(re.findall(r"S\d+", line)); miss = [x for x in s if x not in ids]
        print("模式", m.group(1), "不同出处", len(s), "未定义:", miss)
sys.exit(1 if bad else 0)
