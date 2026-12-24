"""第 10 步渠道可行性：核对打分表，按课程规则排名、定结论。零调用。

2026-12-13 由原第 18 步挪到第 10 步，吸收原第 10 步 growth-channels（它的打分表 channel_scorecard.csv 不再有，
step10_channel 列删掉；测试卡挪给第 16 步 growth-channel-ops，本脚本不再查 feasibility_tests/）。
2026-12-24 按课程改（业主：和课程不一样的都按课程改）：
  - 不设打分前门槛（gate 列删掉）：课程 growth-strategy/27 的 "hurdle race" 就是四个因子本身；先打分排名，
    入围后算获客成本（F09），"成本太高或受众太小"才剔除（growth-strategy/29），剔除的写 trigger（什么情况下再看）。
  - 品牌渠道另评（growth-strategy/26、27）：不打三项分、不算获客成本，只判"买家每周在"（fit）、"进得去"（access），
    不看规模；两项都是"是"的由 Claude 排主场先后（rank），第 1 名本季做（品牌注意力课：选一个主场）。

用法（在 growth_ops 根目录）：
  python .claude/skills/growth-feasibility/tools/feasibility_score.py check <biz> [--write]
  python .claude/skills/growth-feasibility/tools/feasibility_score.py selftest

读 workflows/05_channels/channel_feasibility.csv（Claude 按 SKILL.md 填），口径在 ../rubric.yaml。
  - 渠道和 rubric 一一对应，role 和 rubric 一致。
  - 增长渠道：四项各 1.0–10.0 分，最多一位小数（因子来自 growth-strategy/27；课程模板 1–5，1–10 刻度是业主 2026-12-11 定的）。
    总分只加 rubric 里 scored: true 的三项（相关度、竞争能力、潜在触达），满分 30，按它排名（同分看相关度，Claude 规则（待找课））；
    资源匹配（scored: false）照打、照写依据，单列参考，不计入总分、不降档。资源低于 gap_below（5.0）的，resource_gap 要以
    "缺预算 / 缺技能 / 缺人手"开头写一句缺什么，5.0 以上留空（业主规则 2026-12-21；5.0 这条线是 Claude 规则（待找课））。
    fit、access、brand_evidence 留空。
  - 入围和算账（F09）：增长表数字渠道按排名往下走，还有本季测试、下季候选名额时，这一名就算入围，cac_check 要写
    ok / 成本太高 / 受众太小，cac_evidence 写那行账；后两种 = 不做，trigger 必填。没写 cac_check 的入围渠道报 FAIL，
    并列出要先算账的渠道。名额外的渠道可以不算账。
  - 品牌渠道：四项分数、resource_gap、cac_check 都留空（算账只用于增长渠道，growth-strategy/28）；fit、access 只能写
    是 / 否 / 不清楚，brand_evidence 依据照五种开头写；fit=否 → 不做；两项都是"是"的数字渠道 = 候选，rank 写 1、2、3……
    （Claude 排主场先后，依据里写为什么），第 1 名本季测试（brand_now_max），往下 brand_next_max 个下季候选，其余待测清单；
    其余（有一项否或不清楚）进待测清单。不做和"不清楚 / 进不去"的都要写 trigger。
  - 每个依据以五种开头之一起头：采证 / 上游 / 业主事实 / 判断 / 没查（SKILL F06）。"采证"的格子要有网址，
    并且能在 raw/** 或上游表（竞品主表、VoC 台账、事实表）里找到（原 growth-channels channel_check.py 的做法）。
  - 证据把握（评审 3.2）：增长渠道计分的三格里"判断"加"没查"超过一格算"低"；品牌渠道 brand_evidence 以"判断""没查"开头算"低"；
    写进 confidence 列，不改排名。
  - 第 13、14 步还没出（没有 11_seo/seo_topic_sheet.csv、12_geo/geo_baseline.csv）时，seo、geo 两行的依据里
    要写"待第 13、14 步复核"（第 16 步 growth-channel-ops 用第 13、14 步数据复核）。
  - 前三名独立复评（评审 3.3）：增长表数字渠道排名前三，子任务只看依据重打一次，写进 05_channels/rescore.csv
    （列 channel_id, relevance, compete, reach，resources 可带可不带、不参与比较）；复评排出的前两名（含先后）要和主表一致。
    品牌表不打分，不复评。
  - 传统（线下）渠道（rubric digital: false）：照常评，结论"传统渠道参考"（剔除或买家不在仍是"不做"），不占名额、
    不入围、不算账（业主 2026-12-15：我们是数字营销代理，只推荐数字渠道；不是课程结论）。
  - 不假定任何渠道已定（业主 2026-12-11："我们没有定渠道不要假定渠道"）。
  - 旧版表只提示、不重算（2026-12-24 前的两版都带 gate 列：四项 /40 版没有 resource_gap，三项 /30 版有）：
    照常查门槛写法、分数和依据，role 和 rubric 不同只提示，不比 total/rank/verdict、不查复评，--write 也不写回。
--write：把 total、rank（增长表）、verdict、confidence 写回 csv。不带时只比对，不一致就 FAIL。
"""
import csv
import re
import sys
import tempfile
import urllib.parse
from pathlib import Path

import yaml

SKILL = Path(__file__).resolve().parents[1]
ROOT = Path(__file__).resolve().parents[4]
_FACT = yaml.safe_load(open(SKILL / "rubric.yaml", encoding="utf-8"))["factors"]
FACTORS = list(_FACT)   # 增长渠道四项都要打分、写依据
SCORED = [k for k in FACTORS if _FACT[k].get("scored", True)]   # 计入总分的三项（满分 30，业主规则 2026-12-21）
GAP_BELOW = {k: float(v["gap_below"]) for k, v in _FACT.items() if "gap_below" in v}   # resources: 低于 5.0 标"资源不够"
GAPS = ("缺预算", "缺技能", "缺人手")
OLD_NOTE = "旧版（打分前过门槛、品牌和增长同一套打分）的表，重跑第 10 步时换成 2026-12-24 新版：不设门槛、品牌另评、入围后算账"
KINDS = ("采证", "上游", "业主事实", "判断", "没查")   # 依据开头；后两种算"把握低"的格子
REVIEW = "待第 13、14 步复核"
OFFLINE = "传统渠道参考"   # rubric verdicts 第五档：digital: false 的渠道（业主 2026-12-15，只推荐数字渠道）
YN = ("是", "否", "不清楚")   # 品牌渠道 fit、access 的取值
CAC = ("ok", "成本太高", "受众太小")   # 入围后算账的结论；后两种剔除（growth-strategy/29）
DROP = CAC[1:]
PENDING = {"seo": "11_seo/seo_topic_sheet.csv", "geo": "12_geo/geo_baseline.csv"}
UPSTREAM = ("workflows/00_intake/hangouts/evidence.csv", "workflows/12_geo/01_facts.csv", "workflows/01_voc/competitor_scan.csv", "workflows/01_voc/peer_activity.csv", "workflows/01_voc/evidence_ledger.csv")
URL = re.compile(r"https?://[^\s|，。；、）)\]]+")
SCORE = re.compile(r"(10(\.0)?|[1-9](\.\d)?)$")
COLS = ["channel_id", "channel", "role",
        "relevance", "relevance_evidence", "compete", "compete_evidence", "reach", "reach_evidence",
        "resources", "resources_evidence", "resource_gap",
        "fit", "access", "brand_evidence",
        "cac_check", "cac_evidence", "trigger",
        "total", "rank", "verdict", "confidence"]
V2_COLS = ["channel_id", "channel", "role", "gate", "gate_evidence", "trigger",
           "relevance", "relevance_evidence", "compete", "compete_evidence", "reach", "reach_evidence",
           "resources", "resources_evidence", "resource_gap", "total", "rank", "verdict", "confidence"]   # 2026-12-23 版（三项 /30）
OLD_COLS = [c for c in V2_COLS if c != "resource_gap"]   # 2026-12-23 前的四项 /40 版
EVID = [k + "_evidence" for k in FACTORS] + ["brand_evidence"]


def applies(c, models):
    """rubric 渠道带 models 时，只有 profile business_model 里的模式命中才要评（growth-intake）。"""
    return "models" not in c or bool(set(c["models"]) & models)


def biz_models(biz, root):
    """profile 的 business_model 行里取课程四象限代码（BL BE CL CE，growth-intake 判定），例 `BL`、`BL CL`。没有就返回空集。"""
    p = root / "businesses" / biz / "profile.md"
    m = re.search(r"^\|\s*business_model\s*\|(.*)$", p.read_text(encoding="utf-8"), re.M) if p.exists() else None
    v = " ".join(re.findall(r"`([^`]*)`", m.group(1))) if m else ""   # 值写在反引号里，例 `BL CL`
    return set(re.findall(r"\b(BL|BE|CL|CE)\b", v))


def load(p):
    with open(p, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def save(p, rows):
    with open(p, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=COLS)
        w.writeheader()
        w.writerows(rows)


def kind(ev):
    """依据开头是哪一种（KINDS），不是就返回空串。"""
    return next((k for k in KINDS if ev.startswith(k)), "")


def confidence(r):
    """证据把握（评审 3.2，阈值是 Claude 规则（待找课））：增长渠道计分三格里"判断"加"没查"超过一格是"低"；品牌渠道看 brand_evidence。"""
    if r["role"] == "brand":
        return "低" if kind(r["brand_evidence"]) in ("判断", "没查") else "高"
    weak = sum(kind(r[k + "_evidence"]) in ("判断", "没查") for k in SCORED)
    return "低" if weak > 1 else "高"


def offline(R, r):
    return R["channels"][r["channel_id"]].get("digital", True) is False


def ranked(rows, order, key=lambda r: r):
    """增长表按三项总分、相关度（同分看相关度：Claude 规则（待找课））、rubric 顺序排（资源不参与）。key 取分数来源（复评用）。"""
    tot = lambda r: sum(float(key(r)[k]) for k in SCORED)
    return sorted([r for r in rows if r["role"] == "growth"],
                  key=lambda r: (-round(tot(r), 1), -float(key(r)["relevance"]), order.index(r["channel_id"])))


def decide(rows, R):
    """按课程规则算 total、rank、verdict、confidence，直接改 rows。返回入围了还没算账的渠道（要先做 F09）。"""
    order, pf = list(R["channels"]), R["portfolio"]
    for r in rows:
        growth = r["role"] == "growth"
        r["total"] = f"{sum(float(r[k]) for k in SCORED):.1f}" if growth else ""   # 资源不计入；品牌不打分
        if growth:
            r["rank"] = ""
        r["confidence"] = confidence(r)
        out = r["cac_check"] in DROP if growth else r["fit"] == "否"
        r["verdict"] = "不做" if out else OFFLINE if offline(R, r) else ""
    # 增长表：按分排名，往下走；有名额就算入围，算完账 ok 的才占名额（growth-strategy/29：入围后估获客成本）
    slots = ["本季测试"] * pf["testing_at_once_max"] + ["下季候选"] * pf["next_bets_max"]
    todo = []
    for i, r in enumerate(ranked(rows, order), 1):
        r["rank"] = str(i)
        if r["verdict"] or not slots:
            continue
        if r["cac_check"] != "ok":
            todo.append(r["channel_id"])   # 还没算账：先按占名额算，好一次列全要算的渠道
        r["verdict"] = slots.pop(0)
    # 品牌表：fit、access 都是"是"的数字渠道按 Claude 排的 rank 取主场（品牌注意力课：选一个主场）
    cand = sorted((r for r in rows if r["role"] == "brand" and not r["verdict"] and r["fit"] == r["access"] == "是"),
                  key=lambda r: int(r["rank"]) if r["rank"].isdigit() else 999)
    for r, v in zip(cand, ["本季测试"] * pf["brand_now_max"] + ["下季候选"] * pf["brand_next_max"]):
        r["verdict"] = v
    for r in rows:
        r["verdict"] = r["verdict"] or "待测清单"
    return todo


def norm_url(u):
    return re.sub(r"^https?://(www\.)?", "", u.split("#")[0]).rstrip("/")


def blob(b):
    """raw/** 和上游表的全部文字，"采证"的网址要能在这里找到（原 growth-channels channel_check.py）。"""
    files = [*b.glob("raw/**/*.txt"), *b.glob("raw/**/*.json"), *b.glob("raw/**/*.csv"), *(b / p for p in UPSTREAM)]
    t = "\n".join(p.read_text(encoding="utf-8", errors="ignore") for p in files if p.exists())
    return t, urllib.parse.unquote(t)


def evidence_problems(cid, k, ev, text, dec):
    """一格依据：要有、要以五种开头之一起头，采证要有能在 raw 或上游表找到的具体网址。"""
    if len(ev) < 10:
        return [f"{cid} {k} 没写依据"]
    if not kind(ev):
        return [f"{cid} {k} 依据要以 {'/'.join(KINDS)} 之一开头"]
    if kind(ev) != "采证":
        return []
    urls = URL.findall(ev)
    bad = [] if urls else [f"{cid} {k} 写了采证但没有网址"]
    bad += [f"{cid} {k} 采证网址只有域名，要写到具体页面：{u}" for u in urls if "/" not in norm_url(u)]  # 裸域名总能对上
    return bad + [f"{cid} {k} 采证网址在 raw 和上游表里找不到：{u}" for u in urls
                  if "/" in norm_url(u) and norm_url(u) not in text and urllib.parse.unquote(norm_url(u)) not in dec]


def rescore_problems(rows, R, d):
    """增长表数字渠道排名前三，比复评排出的前两名（含先后）和主表是否一致（评审 3.3）。品牌表不打分，不复评。"""
    p = d / "rescore.csv"
    if not p.exists():
        return [f"没有 {p.name}：增长表前三名要另开子任务只看依据重打一次"]
    re_ = {r["channel_id"]: r for r in load(p)}
    order = list(R["channels"])
    bad = [f"{p.name} {c} {k}={re_[c].get(k)!r} 不在 1–10" for c in re_ for k in FACTORS
           if (k in SCORED or re_[c].get(k)) and not SCORE.fullmatch(re_[c].get(k) or "")]   # 资源可不填
    top = [r for r in ranked(rows, order) if not offline(R, r)][:3]   # 传统渠道不推荐，不复评（业主 2026-12-15）
    miss = [r["channel_id"] for r in top if r["channel_id"] not in re_]
    bad += [f"{p.name} 缺 {c}（增长表前三名）" for c in miss]
    if miss or bad:
        return bad
    main = [r["channel_id"] for r in top[:2]]
    again = [r["channel_id"] for r in ranked(top, order, key=lambda r: re_[r["channel_id"]])[:2]]
    if main != again:
        bad.append(f"增长表前两名复评不一致：主表 {main}，复评 {again}（回到相差的格子重看依据，最多两轮，仍不一致设 approved_weak）")
    return bad


def check_old(rows, R, ms, text, dec, four):
    """2026-12-24 前的两版（带 gate 列）：只提示、不重算。照常查门槛写法、分数和依据；role 和现在的 rubric 不同只提示。"""
    print(f"  提示：{OLD_NOTE}")
    bad = []
    for r in rows:
        cid, c = r["channel_id"], R["channels"][r["channel_id"]]
        if r["role"] != c["role"]:
            print(f"  提示：{cid} 旧表 role 是 {r['role']}，现在 rubric 是 {c['role']}（2026-12-24 按课程改归类），重跑时换")
        if r["gate"] not in ("pass", "wait", "fail"):
            bad.append(f"{cid} gate 只能是 pass/wait/fail")
            continue
        if r["gate"] != "pass" and len(r["gate_evidence"]) < 10:
            bad.append(f"{cid} 门槛 {r['gate']} 没写依据")
        if r["gate"] == "wait" and not r["trigger"]:
            bad.append(f"{cid} wait 没写触发条件")
        if r["gate"] == "fail":
            continue
        for k in FACTORS:
            if not SCORE.fullmatch(r[k]):
                bad.append(f"{cid} {k}={r[k]!r} 不在 1–10（最多一位小数）")
            else:
                bad += evidence_problems(cid, k, r[k + "_evidence"], text, dec)
        if not four:
            for k, line in GAP_BELOW.items():
                if SCORE.fullmatch(r[k]) and float(r[k]) < line and not r["resource_gap"].startswith(GAPS):
                    bad.append(f"{cid} {k}={r[k]} 低于 {line}，resource_gap 要以 {'/'.join(GAPS)} 开头写缺什么")
                elif SCORE.fullmatch(r[k]) and float(r[k]) >= line and r["resource_gap"]:
                    bad.append(f"{cid} {k}={r[k]} 不低于 {line}，resource_gap 应留空")
        if four and r["total"]:   # 四项 /40：只读核对 total = 四项之和
            try:
                s4 = sum(float(r[k]) for k in FACTORS)
                if abs(float(r["total"]) - s4) > 0.05:
                    bad.append(f"{cid} 旧版 total={r['total']}，四项之和是 {s4:g}")
            except ValueError:
                pass
    return bad


def check(biz, write=False, root=ROOT):
    R = yaml.safe_load(open(SKILL / "rubric.yaml", encoding="utf-8"))
    b = root / "businesses" / biz
    d = b / "workflows" / "05_channels"
    p = d / "channel_feasibility.csv"
    if not p.exists():
        return [f"没有 {p}"]
    rows = load(p)
    head = list(rows[0].keys()) if rows else []
    old = head in (V2_COLS, OLD_COLS)
    if not old and head != COLS:
        return [f"列不对，应为 {COLS}"]
    ms = biz_models(biz, root)
    prof = b / "profile.md"
    if not ms and prof.exists() and re.search(r"^\|\s*business_model\s*\|", prof.read_text(encoding="utf-8"), re.M):
        return ["profile 有 business_model 行，但没读到反引号里的象限代码（应写成 `BL`、`BL CL`）"]
    R["channels"] = {k: c for k, c in R["channels"].items() if applies(c, ms)}
    ids = [r["channel_id"] for r in rows]
    late = [k for k, c in R["channels"].items() if c.get("added") and k not in ids]   # 后补渠道（rubric 带 added）
    if late and ids == [k for k in R["channels"] if k not in late]:
        # 向后兼容：后补渠道之前跑的 csv 没有这几行，只提示补评，不判失败
        print(f"  提示：rubric 后补的 {len(late)} 个渠道这张表还没评（{'、'.join(late)}），下次补评追加到 csv 末尾")
        R["channels"] = {k: c for k, c in R["channels"].items() if k not in late}
    if ids != list(R["channels"]):
        return [f"渠道和 rubric 不一致（business_model={''.join(sorted(ms)) or '未填'}）：应为 {list(R['channels'])}"]
    text, dec = blob(b)
    if old:
        return check_old(rows, R, ms, text, dec, head == OLD_COLS)
    bad = []
    for r in rows:
        cid, c = r["channel_id"], R["channels"][r["channel_id"]]
        if r["role"] != c["role"]:
            bad.append(f"{cid} role 应为 {c['role']}")
            continue
        if r["role"] == "growth":
            for k in FACTORS:
                if not SCORE.fullmatch(r[k]):
                    bad.append(f"{cid} {k}={r[k]!r} 不在 1–10（最多一位小数）")
                else:
                    bad += evidence_problems(cid, k, r[k + "_evidence"], text, dec)
            for k, line in GAP_BELOW.items():
                if not SCORE.fullmatch(r[k]):
                    continue
                if float(r[k]) < line and not r["resource_gap"].startswith(GAPS):
                    bad.append(f"{cid} {k}={r[k]} 低于 {line}，resource_gap 要以 {'/'.join(GAPS)} 开头写缺什么")
                elif float(r[k]) >= line and r["resource_gap"]:
                    bad.append(f"{cid} {k}={r[k]} 不低于 {line}，resource_gap 应留空")
            if any(r[k] for k in ("fit", "access", "brand_evidence")):
                bad.append(f"{cid} 增长渠道 fit、access、brand_evidence 留空（那是品牌渠道的评法）")
            if r["cac_check"] not in ("",) + CAC:
                bad.append(f"{cid} cac_check 只能是 {'/'.join(CAC)} 或留空")
            elif r["cac_check"] and len(r["cac_evidence"]) < 10:
                bad.append(f"{cid} 写了 cac_check，cac_evidence 要写那行账（F09）")
            if r["cac_check"] in DROP and not r["trigger"]:
                bad.append(f"{cid} 算账后剔除（{r['cac_check']}），trigger 要写什么情况下再看（别永远否定一个渠道）")
        else:
            if any(r[k] for k in FACTORS + ["resource_gap"]):
                bad.append(f"{cid} 品牌渠道不打三项分，relevance…resources、resource_gap 留空（品牌另评：fit、access）")
            if r["cac_check"] or r["cac_evidence"]:
                bad.append(f"{cid} 品牌渠道不算获客成本，cac_check、cac_evidence 留空")
            if r["fit"] not in YN or r["access"] not in YN:
                bad.append(f"{cid} 品牌渠道 fit、access 只能是 {'/'.join(YN)}")
                continue
            bad += evidence_problems(cid, "brand", r["brand_evidence"], text, dec)
            if (r["fit"] != "是" or r["access"] != "是") and not r["trigger"]:
                bad.append(f"{cid} 买家不在或进不去（fit={r['fit']}，access={r['access']}），trigger 要写什么情况下再看")
            cand = r["fit"] == r["access"] == "是" and not offline(R, r)
            if cand and not r["rank"].isdigit():
                bad.append(f"{cid} 品牌候选（买家每周在、进得去）要写 rank：主场先后 1、2、3……")
            elif not cand and r["rank"]:
                bad.append(f"{cid} 不是品牌候选，rank 留空")
        if cid in PENDING and not (d.parent / PENDING[cid]).exists():
            if not any(REVIEW in r[x] for x in EVID):
                bad.append(f"{cid} 第 13、14 步还没出，依据里要写\"{REVIEW}\"")
    ranks = sorted(int(r["rank"]) for r in rows if r["role"] == "brand" and r["rank"].isdigit())
    if ranks != list(range(1, len(ranks) + 1)):
        bad.append(f"品牌候选的 rank 要从 1 起连续不重复，现在是 {ranks}")
    if bad:
        return bad
    was = [(r["total"], r["rank"], r["verdict"], r["confidence"]) for r in rows]
    todo = decide(rows, R)
    if todo:
        return [f"{c} 增长表入围了（排名在名额内），先按 F09 算一行账，cac_check 写 {'/'.join(CAC)}" for c in todo]
    new = [(r["total"], r["rank"], r["verdict"], r["confidence"]) for r in rows]
    if write:
        save(p, rows)
    elif was != new:
        bad += [f"{r['channel_id']} 表里是 {o}，应为 {n}（跑 --write）" for r, o, n in zip(rows, was, new) if o != n]
    return bad + rescore_problems(rows, R, d)


def plan_fields(R, role):
    """增长渠道用测试卡（test_plan），品牌渠道用品牌衡量方案（brand_plan）。2026-12-13 起给第 16 步 growth-channel-ops 用。"""
    return R["brand_plan" if role == "brand" else "test_plan"]["fields"]


def selftest():
    R = yaml.safe_load(open(SKILL / "rubric.yaml", encoding="utf-8"))
    order = list(R["channels"])
    with tempfile.TemporaryDirectory() as t:
        root = Path(t)
        b = root / "businesses" / "x"
        d = b / "workflows" / "05_channels"
        d.mkdir(parents=True)
        (b / "raw" / "growth-feasibility" / "r1").mkdir(parents=True)
        (b / "raw" / "growth-feasibility" / "r1" / "p.txt").write_text("https://www.example.com/groups/a 12K members", encoding="utf-8")
        rows, n = [], 0
        for cid, c in R["channels"].items():
            if not applies(c, set()):
                continue
            r = dict.fromkeys(COLS, "")
            r.update(channel_id=cid, channel=c["name"], role=c["role"])
            if c["role"] == "growth":
                for k in FACTORS:
                    r[k], r[k + "_evidence"] = f"{1 + n % 9}.{n % 10}", "上游：依据依据依据依据"
                r["resource_gap"] = "缺人手：没人出镜" if float(r["resources"]) < 5 else ""
                r["cac_check"], r["cac_evidence"] = "ok", "粗算：含工时获客成本低于上限（assumed_rates r01）"
                n += 1
            else:
                r.update(fit="是", access="是", brand_evidence="上游：hangout_map 印证 H03，说得出版主")
            rows.append(r)
        by = {r["channel_id"]: r for r in rows}
        for cid in PENDING:
            by[cid]["brand_evidence"] = f"判断：结果页前 10 名多是大站，{REVIEW}"
        brands = [r for r in rows if r["role"] == "brand" and not offline(R, r)]
        for i, r in enumerate(brands, 1):
            r["rank"] = str(i)
        for k in SCORED:   # 传统渠道（digital: false）三项总分最高：照常排第一，但不占本季测试名额
            by["cold_outreach"][k] = "10"
        by["cold_outreach"].update(resources="1.0", resource_gap="缺人手：没人打电话", cac_check="", cac_evidence="")   # 资源最低不降档
        p = d / "channel_feasibility.csv"
        save(p, rows)
        assert check("x", write=True, root=root) == ["没有 rescore.csv：增长表前三名要另开子任务只看依据重打一次"]
        out = {r["channel_id"]: r for r in load(p)}
        got = {c: r["verdict"] for c, r in out.items()}
        assert got["cold_outreach"] == OFFLINE and out["cold_outreach"]["rank"] == "1" and out["cold_outreach"]["total"] == "30.0", out["cold_outreach"]
        assert all(R["channels"][c].get("digital", True) for c, v in got.items() if v in ("本季测试", "下季候选", "待测清单")), got
        g = [c for c, r in out.items() if r["role"] == "growth" and r["verdict"] in ("本季测试", "下季候选")]
        assert [got[c] for c in sorted(g, key=lambda c: int(out[c]["rank"]))] == ["本季测试", "本季测试", "下季候选", "下季候选"], got
        assert got[brands[0]["channel_id"]] == "本季测试" and got[brands[1]["channel_id"]] == "下季候选", got
        assert got[brands[2]["channel_id"]] == "待测清单" and out[brands[0]["channel_id"]]["total"] == "", got
        assert sum(v == "本季测试" for v in got.values()) == 3, got   # 增长 2 + 品牌主场 1
        # 入围后算账：第一名成本太高 → 不做（要写 trigger），名额顺延给下一名；顺延到的没算账 → 报要先算账
        rows = load(p)
        top = [r for r in ranked(rows, order) if not offline(R, r)]
        top[0].update(cac_check="成本太高", cac_evidence="粗算：含工时获客成本是上限的 3 倍")
        save(p, rows)
        assert any("trigger 要写" in x for x in check("x", root=root)), check("x", root=root)
        top[0]["trigger"] = "客户价值查实比估计高一倍时再看"
        top[4]["cac_check"] = ""
        save(p, rows)
        assert check("x", root=root) == [f"{top[4]['channel_id']} 增长表入围了（排名在名额内），先按 F09 算一行账，cac_check 写 ok/成本太高/受众太小"], check("x", root=root)
        top[4].update(cac_check="受众太小", trigger="服务区域扩大到两个城市时再看")
        top[6]["cac_check"] = ""   # 名额外：不用算账
        save(p, rows)
        check("x", write=True, root=root)
        got = {r["channel_id"]: r["verdict"] for r in load(p)}
        assert got[top[0]["channel_id"]] == got[top[4]["channel_id"]] == "不做" and got[top[5]["channel_id"]] == "下季候选", got
        assert got[top[6]["channel_id"]] == "待测清单", got
        rows = load(p)
        by = {r["channel_id"]: r for r in rows}
        # 品牌：买家不在 → 不做；进不去 → 待测清单；都要 trigger；不打三项分、不算账
        b1, b2 = by[brands[1]["channel_id"]], by[brands[2]["channel_id"]]
        b1.update(fit="否", rank="", trigger="")
        save(p, rows)
        assert any("trigger 要写" in x for x in check("x", root=root)), check("x", root=root)
        assert any("rank 要从 1 起连续" in x for x in check("x", root=root)), check("x", root=root)
        b1["trigger"] = "买家开始在这里发问时再看"
        for r in brands[2:]:
            by[r["channel_id"]]["rank"] = str(int(by[r["channel_id"]]["rank"]) - 1)
        save(p, rows)
        check("x", write=True, root=root)
        got = {r["channel_id"]: r["verdict"] for r in load(p)}
        assert got[b1["channel_id"]] == "不做" and got[b2["channel_id"]] == "下季候选", got
        rows = load(p)
        by = {r["channel_id"]: r for r in rows}
        by[b2["channel_id"]]["relevance"] = "7.0"
        save(p, rows)
        assert any("品牌渠道不打三项分" in x for x in check("x", root=root))
        by[b2["channel_id"]]["relevance"] = ""
        by[b2["channel_id"]]["cac_check"] = "ok"
        save(p, rows)
        assert any("品牌渠道不算获客成本" in x for x in check("x", root=root))
        by[b2["channel_id"]]["cac_check"] = ""
        by[b2["channel_id"]]["access"] = "进得去"
        save(p, rows)
        assert any("只能是 是/否/不清楚" in x for x in check("x", root=root))
        by[b2["channel_id"]]["access"] = "是"
        save(p, rows)
        assert check("x", write=True, root=root)[0].startswith("没有 rescore.csv")
        # 复评：照抄主表分数 → 一致；把第二名抬到第一 → 不一致
        rows = load(p)
        top3 = [r for r in ranked(rows, order) if not offline(R, r)][:3]
        def write_re(bump=None, ks=FACTORS):
            with open(d / "rescore.csv", "w", encoding="utf-8", newline="") as f:
                w = csv.writer(f)
                w.writerow(["channel_id"] + ks)
                for r in top3:
                    w.writerow([r["channel_id"]] + ["10" if r["channel_id"] == bump else r[k] for k in ks])
        write_re()
        assert check("x", root=root) == [], check("x", root=root)
        write_re(ks=SCORED)   # 复评可以不打资源
        assert check("x", root=root) == [], check("x", root=root)
        write_re(bump=top3[1]["channel_id"])
        assert any("增长表前两名复评不一致" in x for x in check("x", root=root)), check("x", root=root)
        write_re()
        # 资源低于 5.0 要写 resource_gap；5.0 以上要留空；资源分不影响排名
        rows = load(p)
        g = next(r for r in rows if r["role"] == "growth" and float(r["resources"]) >= 5)
        g["resource_gap"] = "缺预算"
        save(p, rows)
        assert any("应留空" in x for x in check("x", root=root)), check("x", root=root)
        g["resource_gap"], g["resources"] = "", "2.0"
        save(p, rows)
        assert any("resource_gap 要以" in x for x in check("x", root=root)), check("x", root=root)
        g["resource_gap"] = "缺技能、缺人手：要剪辑，没人做"
        save(p, rows)
        assert check("x", root=root) == [], check("x", root=root)   # 总分、排名都没变
        # 证据把握：增长两格"判断/没查" → 低；品牌依据以"判断"开头 → 低
        rows = load(p)
        g = next(r for r in rows if r["role"] == "growth" and r["verdict"] == "待测清单")
        g["resources_evidence"] = "判断：资源格不算把握"
        save(p, rows)
        assert check("x", root=root) == [], check("x", root=root)
        g["relevance_evidence"], g["compete_evidence"] = "判断：没有采集证据，按常识打分", "没查：要登录才看得到成员数"
        save(p, rows)
        assert any("跑 --write" in x for x in check("x", root=root))
        check("x", write=True, root=root)
        assert next(r for r in load(p) if r["channel_id"] == g["channel_id"])["confidence"] == "低"
        assert next(r for r in load(p) if r["channel_id"] == "seo")["confidence"] == "低"
        # 采证要有能在 raw 找到的网址
        rows = load(p)
        g = next(r for r in rows if r["channel_id"] == g["channel_id"])
        g["reach_evidence"] = "采证：https://example.com/groups/a/ 成员 12K，2026-12-13"
        save(p, rows)
        assert check("x", write=True, root=root) == [], check("x", root=root)
        g["reach_evidence"] = "采证：https://example.com/groups/zzz 成员 12K"
        save(p, rows)
        assert any("找不到" in x for x in check("x", root=root))
        g["reach_evidence"] = "采证：https://www.example.com/ 成员 12K"
        save(p, rows)
        assert any("只有域名" in x for x in check("x", root=root)), check("x", root=root)
        g["reach_evidence"] = "成员 12K（没写开头）"
        save(p, rows)
        assert any("依据要以" in x for x in check("x", root=root))
        g["reach_evidence"] = "上游：竞品主表 C02"
        # 第 13、14 步没出时 seo、geo 要标复核；出了就不要求
        by = {r["channel_id"]: r for r in rows}
        by["seo"]["brand_evidence"] = "判断：结果页前 10 名多是大站"
        save(p, rows)
        assert any("seo 第 13、14 步还没出" in x for x in check("x", root=root))
        (b / "workflows" / "11_seo").mkdir()
        (b / "workflows" / "11_seo" / "seo_topic_sheet.csv").write_text("keyword\n", encoding="utf-8")
        assert not any(x.startswith("seo ") for x in check("x", write=True, root=root)), check("x", root=root)
        rows = load(p)
        g = next(r for r in rows if r["role"] == "growth")
        g["reach"], keep = "10.5", g["reach"]
        save(p, rows)
        assert any("不在 1–10" in x for x in check("x", root=root))
        g["reach"] = keep
        rows[5]["verdict"] = "本季测试" if rows[5]["verdict"] != "本季测试" else "待测清单"
        save(p, rows)
        assert any("跑 --write" in x for x in check("x", root=root))
        check("x", write=True, root=root)
        # 向后兼容：2026-12-15 前的旧 csv 没有当天后补的行，只提示、不报渠道不一致
        new_rows = load(p)
        save(p, [r for r in new_rows if R["channels"][r["channel_id"]].get("added") != "2026-12-15"])
        assert not any("渠道和 rubric 不一致" in x for x in check("x", write=True, root=root)), check("x", root=root)
        # 旧版（带 gate 列）：只提示，不判失败，--write 也不改文件；旧表 role 和现在 rubric 不同也只提示
        for cols, four in ((V2_COLS, False), (OLD_COLS, True)):
            old = []
            for r in new_rows:
                o = dict.fromkeys(cols, "")
                o.update({k: v for k, v in r.items() if k in cols}, gate="pass", role="growth")
                if "resource_gap" in o:
                    o["resource_gap"] = ""
                for k in FACTORS:
                    o[k], o[k + "_evidence"] = "5.0", "上游：竞品主表 C02"
                o["total"] = "20.0" if four else "15.0"
                old.append(o)
            with open(p, "w", encoding="utf-8", newline="") as f:
                w = csv.DictWriter(f, fieldnames=cols)
                w.writeheader()
                w.writerows(old)
            before = p.read_bytes()
            assert check("x", write=True, root=root) == [] and p.read_bytes() == before, check("x", root=root)
        save(p, new_rows)
        pt = R["channels"]["public_tenders"]  # 公开招标门户只在 BL 下评：BL 业务缺这一行要报渠道不一致
        assert applies(pt, {"BL"}) and not applies(pt, {"CL"}) and not applies(pt, set()), pt
        (b / "profile.md").write_text("| business_model | `BL` |\n", encoding="utf-8")
        assert any("public_tenders" in x for x in check("x", root=root)), check("x", root=root)
    print("selftest ok")


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["selftest"]:
        selftest()
    elif a[:1] == ["check"] and len(a) >= 2:
        bad = check(a[1], write="--write" in a)
        for b in bad:
            print("  -", b)
        print("RESULT", "FAIL" if bad else "PASS")
        sys.exit(1 if bad else 0)
    else:
        print(__doc__)
        sys.exit(2)
