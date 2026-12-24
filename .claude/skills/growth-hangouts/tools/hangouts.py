"""growth-hangouts 检查（零调用、不联网）。

用法（在 growth_ops 根目录）：
  python .claude/skills/growth-hangouts/tools/hangouts.py <目录> [--intake <intake.md>]
  python .claude/skills/growth-hangouts/tools/hangouts.py selftest

目录里四个文件：
  questions.md         每个画像一节 "### 画像 N…"，下面一张表 | Q | 问题 | 搜法 | LLM 问法 |，Q1–Q11 都要有
  llm_hypotheses.csv   hid,persona,q,model,answer,hangout,status,eids
  evidence.csv         eid,persona,q,hangout,quote,url,speaker,kind,date
  hangout_map.md       "## 去处地图" 下一张表，表头含 去处、类型、画像、触发、认知阶段、证据档、证据、规模、免登录可见、我们在不在
persona 列写画像编号（"画像 1"），和 questions.md 的小标题对得上。
地图"类型"列以课程三个桶之一开头：社群 / 内容 / 活动（可加细分，如"社群：人""内容：搜索"）；
front matter created 早于 2026-12-25 的旧地图还认旧的"搜索""人"两类，只出提示。
--intake 给了就核对：intake 里每个画像在 questions.md 都有一节。
检查不过退出码 1。
"""
import csv
import re
import sys
import tempfile
from pathlib import Path

QS = [f"Q{i}" for i in range(1, 12)]
STATUS = ("印证", "部分印证", "仅LLM")
SPEAKER = ("买家本人", "不明", "卖方", "媒体")
KIND = ("做过", "习惯", "观点", "假设")
TYPES = ("社群", "内容", "活动")   # b2b-gtm-strategy-get-10m-arr/03 三个桶
OLD_TYPES = ("搜索", "人")   # 2026-12-25 前的五类里多出的两类，旧地图只提示
TYPES_FROM = "2026-12-25"
MODELS = ("claude", "astra")
HYP = "hid,persona,q,model,answer,hangout,status,eids".split(",")
EVI = "eid,persona,q,hangout,quote,url,speaker,kind,date".split(",")
MAPCOLS = ("去处", "类型", "画像", "触发", "认知阶段", "证据档", "证据", "规模", "免登录可见", "我们在不在")


def table(block):
    """block 里第一张连续表：(表头, 行)。"""
    m = re.search(r"((?:^\|.*\n?)+)", block, re.M)
    rows = [[c.strip() for c in l.strip().strip("|").split("|")] for l in (m.group(1).splitlines() if m else [])]
    rows = [r for r in rows if not set("".join(r)) <= set("-: ")]
    return (rows[0], rows[1:]) if rows else ([], [])


def read_csv(p, cols, bad):
    if not p.exists():
        bad.append(f"缺 {p.name}")
        return []
    rows = list(csv.DictReader(open(p, encoding="utf-8-sig", newline="")))
    if rows and list(rows[0].keys())[: len(cols)] != cols:
        bad.append(f"{p.name} 列名要是 {','.join(cols)}")
        return []
    return rows


def pnum(s):
    m = re.search(r"画像\s*(\d+)", s or "")
    return m.group(1) if m else None


def check(d, intake=None):
    d, bad = Path(d), []
    q = d / "questions.md"
    personas = {}
    if not q.exists():
        bad.append("缺 questions.md")
    else:
        for m in re.finditer(r"^### (.+?)\s*$(.*?)(?=^### |\Z)", q.read_text(encoding="utf-8"), re.M | re.S):
            n = pnum(m.group(1))
            if not n:
                continue
            head, rows = table(m.group(2))
            got = {r[0] for r in rows if r}
            miss = [x for x in QS if x not in got]
            if miss:
                bad.append(f"questions.md 画像 {n} 缺 {'、'.join(miss)}")
            personas[n] = m.group(1)
        if not personas:
            bad.append("questions.md 没有 ### 画像 N 小节")
    if intake:
        it = Path(intake).read_text(encoding="utf-8")
        sec = re.search(r"^## 画像\s*$(.*?)(?=^## |\Z)", it, re.M | re.S)
        want = {pnum(h) for h in re.findall(r"^### (.+)$", sec.group(1) if sec else "", re.M)} - {None}
        if want - set(personas):
            bad.append(f"intake 里的画像 {'、'.join(sorted(want - set(personas)))} 在 questions.md 没有")

    hyp = read_csv(d / "llm_hypotheses.csv", HYP, bad)
    evi = read_csv(d / "evidence.csv", EVI, bad)
    eids = {r["eid"]: r for r in evi}
    for r in evi:
        if not r["quote"].strip() or not r["url"].strip().startswith("http"):
            bad.append(f"evidence {r['eid']} 原话或网址空")
        if r["speaker"] not in SPEAKER:
            bad.append(f"evidence {r['eid']} speaker 要是 {'/'.join(SPEAKER)}")
        if r["kind"] not in KIND:
            bad.append(f"evidence {r['eid']} kind 要是 {'/'.join(KIND)}")
    if len(eids) != len(evi):
        bad.append("evidence.csv 有重复的 eid")
    seen, cover = {}, {}
    for r in hyp:
        cover.setdefault((pnum(r["persona"]), r["model"]), set()).add(r["q"])
        if r["model"] not in MODELS:
            bad.append(f"llm_hypotheses {r['hid']} model 要是 {'/'.join(MODELS)}")
        if r["status"] not in STATUS:
            bad.append(f"llm_hypotheses {r['hid']} status 要是 {'/'.join(STATUS)}")
        ids = [x for x in re.split(r"[;；\s]+", r["eids"]) if x]
        if r["status"] != "仅LLM" and not ids:
            bad.append(f"llm_hypotheses {r['hid']} 写了{r['status']}但没有 eids")
        if [x for x in ids if x not in eids]:
            bad.append(f"llm_hypotheses {r['hid']} 的证据号在 evidence.csv 里没有")
        strong = [eids[x] for x in ids if x in eids and eids[x]["speaker"] == "买家本人" and eids[x]["kind"] in ("做过", "习惯")]
        if r["status"] == "印证" and not strong:
            bad.append(f"llm_hypotheses {r['hid']} 印证要至少一条买家本人的做过 / 习惯原话")
        if r["status"] == "印证" and strong and not any(pnum(e["persona"]) == pnum(r["persona"]) or not pnum(e["persona"]) for e in strong):
            bad.append(f"llm_hypotheses {r['hid']} 印证的原话要对上同一画像（证据 persona 写同一画像，或写买家类型不写编号）")
        seen.setdefault(pnum(r["persona"]), set()).add(r["model"])
    for n in personas:
        if seen.get(n, set()) != set(MODELS):
            bad.append(f"画像 {n} 在 llm_hypotheses 里要 claude 和 astra 都有回答")
        for m in MODELS:
            miss = [x for x in QS if x != "Q10" and x not in cover.get((n, m), set())]
            if seen.get(n) == set(MODELS) and miss:
                bad.append(f"画像 {n} 的 {m} 没答 {'、'.join(miss)}")

    mp = d / "hangout_map.md"
    if not mp.exists():
        bad.append("缺 hangout_map.md")
    else:
        mtext = mp.read_text(encoding="utf-8")
        cm = re.search(r"^created:\s*(\S+)", mtext, re.M)
        created = cm.group(1)[:10] if cm else ""
        if not re.match(r"---\s*\n(?:.*\n)*?run_id:\s*\S+", mtext):
            bad.append("hangout_map.md 开头要有 front matter，含 run_id")
        sec = re.search(r"^## 去处地图\s*$(.*?)(?=^## |\Z)", mtext, re.M | re.S)
        head, rows = table(sec.group(1) if sec else "")
        col = {c: next((i for i, h in enumerate(head) if h == c), next((i for i, h in enumerate(head) if h.startswith(c)), None)) for c in MAPCOLS}
        if None in col.values():
            bad.append(f"去处地图表头缺 {'、'.join(c for c, i in col.items() if i is None)}")
        elif not 10 <= len(rows) <= 20:
            bad.append(f"去处地图要 10–20 行，现在 {len(rows)} 行")
        else:
            for r in rows:
                g = lambda c: r[col[c]] if col[c] < len(r) else ""
                name = g("去处")
                if not g("类型").startswith(TYPES):
                    msg = f"地图 {name} 类型要以 {'/'.join(TYPES)} 开头（可写细分，如 社群：人）"
                    if g("类型") in OLD_TYPES and created and created < TYPES_FROM:
                        print(f"  提示：{msg}（{TYPES_FROM} 前建的地图，重跑时改）")
                    else:
                        bad.append(msg)
                if g("证据档") not in STATUS:
                    bad.append(f"地图 {name} 证据档要是 {'/'.join(STATUS)}")
                if g("证据档") == "仅LLM":
                    if not (g("证据").startswith("搜过") or g("证据").startswith("没搜")):
                        bad.append(f"地图 {name} 仅LLM 的证据列要写 搜过：<搜索词> 或 没搜")
                    ids = []
                else:
                    ids = [x for x in re.split(r"[;；,，\s]+", g("证据")) if x and x != "—"]
                    if not ids:
                        bad.append(f"地图 {name} {g('证据档')}要写证据号")
                if [x for x in ids if x not in eids]:
                    bad.append(f"地图 {name} 的证据号在 evidence.csv 里没有")
                if [x for x in ids if x in eids and eids[x]["hangout"] != name]:
                    bad.append(f"地图 {name} 用的证据 hangout 列要写成同一个去处名")
                if g("证据档") == "印证" and not any(eids[x]["speaker"] == "买家本人" and eids[x]["kind"] in ("做过", "习惯") for x in ids if x in eids):
                    bad.append(f"地图 {name} 印证要至少一条买家本人的做过 / 习惯原话")
                if not (g("免登录可见").startswith("是") or g("免登录可见").startswith("否")):
                    bad.append(f"地图 {name} 免登录可见要写 是 / 否：原因")
    return bad


def selftest():
    qs = "\n".join(f"| {x} | q | s | l |" for x in QS)
    qmd = f"### 画像 1：a\n\n| Q | 问题 | 搜法 | LLM 问法 |\n|---|---|---|---|\n{qs}\n"
    more = "".join(f"x{m}{q},画像 1,{q},{m},a,Y,仅LLM,\n" for m in MODELS for q in QS if q != "Q10")
    hyp = ",".join(HYP) + "\nh1,画像 1,Q2,claude,a,p0,印证,E1\nh2,画像 1,Q2,astra,a,X,仅LLM,\n" + more
    evi = ",".join(EVI) + "\nE1,画像 1,Q2,p0,\"I asked here\",https://x.y,买家本人,做过,2026-12-23\n"
    rows = "\n".join(f"| p{i} | 社群 | 画像 1 | t | 知道问题 | {'印证' if i == 0 else '仅LLM'} | {'E1' if i == 0 else '没搜'} | 1k | 是 | — |" for i in range(10))
    mp = "---\nskill: growth-hangouts\nrun_id: 20261223-0000-growth-hangouts\n---\n## 去处地图\n\n| 去处 | 类型 | 画像 | 触发 | 认知阶段 | 证据档 | 证据 | 规模 | 免登录可见 | 我们在不在 |\n|---|---|---|---|---|---|---|---|---|---|\n" + rows + "\n"
    with tempfile.TemporaryDirectory() as td:
        d = Path(td)
        for n, t in (("questions.md", qmd), ("llm_hypotheses.csv", hyp), ("evidence.csv", evi), ("hangout_map.md", mp)):
            (d / n).write_text(t, encoding="utf-8")
        assert check(d) == [], check(d)
        (d / "llm_hypotheses.csv").write_text(hyp.replace("astra", "claude"), encoding="utf-8")
        assert any("claude 和 astra" in b for b in check(d))
        (d / "llm_hypotheses.csv").write_text(hyp, encoding="utf-8")
        (d / "evidence.csv").write_text(evi.replace("买家本人", "卖方"), encoding="utf-8")
        assert any("买家本人" in b for b in check(d))
        (d / "evidence.csv").write_text(evi.replace("E1,画像 1", "E1,画像 2"), encoding="utf-8")
        assert any("同一画像" in b for b in check(d))
        (d / "evidence.csv").write_text(evi.replace("做过", "观点"), encoding="utf-8")
        assert any("做过 / 习惯" in b for b in check(d))
        (d / "evidence.csv").write_text(evi, encoding="utf-8")
        (d / "hangout_map.md").write_text(mp.replace("| p9 |", "| p9 |", 1).rsplit("\n", 2)[0] + "\n", encoding="utf-8")
        assert any("10–20" in b for b in check(d))
        (d / "hangout_map.md").write_text(mp.replace("| p1 | 社群 |", "| p1 | 内容：搜索 |"), encoding="utf-8")
        assert check(d) == [], check(d)
        (d / "hangout_map.md").write_text(mp.replace("| p1 | 社群 |", "| p1 | 搜索 |"), encoding="utf-8")
        assert any("三" in b or "社群/内容/活动" in b for b in check(d)), check(d)
        (d / "hangout_map.md").write_text(mp.replace("| p1 | 社群 |", "| p1 | 搜索 |").replace("run_id:", "created: 2026-12-23\nrun_id:"), encoding="utf-8")
        assert check(d) == [], check(d)   # 旧地图的旧类型只提示
        (d / "hangout_map.md").write_text(mp, encoding="utf-8")
        (d / "questions.md").write_text(qmd.replace("| Q11 |", "| Q12 |"), encoding="utf-8")
        assert any("缺 Q11" in b for b in check(d))
    print("selftest ok")


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a:
        sys.exit(__doc__)
    if a[0] == "selftest":
        selftest()
        sys.exit(0)
    it = a[a.index("--intake") + 1] if "--intake" in a else None
    bad = check(a[0], it)
    for b in bad:
        print("  - " + b)
    print("RESULT " + ("FAIL" if bad else "PASS"))
    sys.exit(1 if bad else 0)
