"""第 10 步渠道可行性：核对打分表，按课程规则排名、定结论。零调用。

2026-12-13 由原第 18 步挪到第 10 步，吸收原第 10 步 growth-channels（它的打分表 channel_scorecard.csv 不再有，
step10_channel 列删掉；测试卡挪给第 16 步 growth-channel-ops，本脚本不再查 feasibility_tests/）。

用法（在 growth_ops 根目录）：
  python .claude/skills/growth-feasibility/tools/feasibility_score.py check <biz> [--write]
  python .claude/skills/growth-feasibility/tools/feasibility_score.py selftest

读 workflows/05_channels/channel_feasibility.csv（Claude 按 SKILL.md 填门槛、四项分数和依据），口径在 ../rubric.yaml。
  - 渠道和 rubric 一一对应。门槛是 pass / wait / fail 三种：wait 要写 trigger，fail 不打分。
  - 四项各 1.0–10.0 分，最多一位小数（因子来自 growth-strategy/27；1–10 刻度是业主 2026-12-11 定的）。
  - 总分只加 rubric 里 scored: true 的三项（相关度、竞争能力、潜在触达），满分 30，按它排名；资源匹配（scored: false）
    照打、照写依据，单列参考，不计入总分、不降档。资源低于 gap_below（5.0）的，resource_gap 要以"缺预算 / 缺技能 / 缺人手"
    开头写一句缺什么，5.0 以上留空（业主规则 2026-12-21；课程模板四项等权相加，5.0 这条线是 Claude 规则（待找课））。
  - 旧版表（2026-12-23 前，没有 resource_gap 列，total 是四项之和 /40）不重算：只打印一行提示，照常查门槛和依据，
    不比 total/rank/verdict、不查复评、--write 也不写回。
  - 每个分的依据以五种开头之一起头：采证 / 上游 / 业主事实 / 判断 / 没查（SKILL F06）。"采证"的格子要有网址，
    并且能在 raw/** 或上游表（竞品主表、VoC 台账、事实表）里找到（原 growth-channels channel_check.py 的做法）。
  - 证据把握（评审 3.2）：计分的三格里"判断"加"没查"超过一格算"低"，写进 confidence 列；不改排名。
  - 第 13、14 步还没出（没有 11_seo/seo_topic_sheet.csv、12_geo/geo_baseline.csv）时，seo、geo 两行的依据里
    要写"待第 13、14 步复核"（第 16 步 growth-channel-ops 用第 13、14 步数据复核）。
  - 前三名独立复评（评审 3.3）：增长、品牌两张表各取过门槛的前三名，子任务只看依据重打一次，写进 05_channels/rescore.csv
    （列 channel_id, relevance, compete, reach，resources 可带可不带、不参与比较）；按三项总分复评排出的前两名（含先后）要和主表一致。
  - 不假定任何渠道已定（业主 2026-12-11："我们没有定渠道不要假定渠道"）。
  - 结论：fail → 不做；rubric 标 digital: false 的传统（线下）渠道门槛不是 fail 时一律"传统渠道参考"：照常算分、排名，
    但不占本季测试、下季候选名额，也不进待测清单（业主 2026-12-15：我们是数字营销代理，只推荐数字渠道；不是课程结论）；
    其余 wait → 待测清单；其余过门槛的按 role 分表各自排名，两张表轮流取第一名进"本季测试"，
    合计不超过 testing_at_once_max；每张表接下来的一名进"下季候选"（合计 next_bets_max）；剩下的进待测清单。
--write：把 total、rank、verdict、confidence 写回 csv。不带时只比对，不一致就 FAIL。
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
FACTORS = list(_FACT)   # 四项都要打分、写依据
SCORED = [k for k in FACTORS if _FACT[k].get("scored", True)]   # 计入总分的三项（满分 30，业主规则 2026-12-21）
GAP_BELOW = {k: float(v["gap_below"]) for k, v in _FACT.items() if "gap_below" in v}   # resources: 低于 5.0 标"资源不够"
GAPS = ("缺预算", "缺技能", "缺人手")
OLD_NOTE = "旧版四项 /40 打分，重跑第 10 步时换成三项 /30"
KINDS = ("采证", "上游", "业主事实", "判断", "没查")   # 依据开头；后两种算"把握低"的格子
REVIEW = "待第 13、14 步复核"
OFFLINE = "传统渠道参考"   # rubric verdicts 第五档：digital: false 的渠道（业主 2026-12-15，只推荐数字渠道）
PENDING = {"seo": "11_seo/seo_topic_sheet.csv", "geo": "12_geo/geo_baseline.csv"}
UPSTREAM = ("workflows/00_intake/hangouts/evidence.csv", "workflows/12_geo/01_facts.csv", "workflows/01_voc/competitor_scan.csv", "workflows/01_voc/peer_activity.csv", "workflows/01_voc/evidence_ledger.csv")
URL = re.compile(r"https?://[^\s|，。；、）)\]]+")
SCORE = re.compile(r"(10(\.0)?|[1-9](\.\d)?)$")
COLS = ["channel_id", "channel", "role", "gate", "gate_evidence", "trigger",
        "relevance", "relevance_evidence", "compete", "compete_evidence", "reach", "reach_evidence",
        "resources", "resources_evidence", "resource_gap", "total", "rank", "verdict", "confidence"]
OLD_COLS = [c for c in COLS if c != "resource_gap"]   # 2026-12-23 前的四项 /40 版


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
    """证据把握：计分的三格里"判断"加"没查"超过一格是"低"（评审 3.2，阈值是 Claude 规则（待找课））。fail 不打分，返回空。"""
    if r["gate"] == "fail":
        return ""
    weak = sum(kind(r[k + "_evidence"]) in ("判断", "没查") for k in SCORED)
    return "低" if weak > 1 else "高"


def decide(rows, R):
    """按课程规则算 total、rank、verdict、confidence，直接改 rows。"""
    order = list(R["channels"])
    pf = R["portfolio"]
    for r in rows:
        r["total"] = f"{sum(float(r[k]) for k in SCORED):.1f}" if r["gate"] != "fail" else ""   # 资源不计入
        r["rank"] = ""
        r["verdict"] = {"fail": "不做", "wait": "待测清单"}.get(r["gate"], "")
        if r["gate"] != "fail" and R["channels"][r["channel_id"]].get("digital", True) is False:
            r["verdict"] = OFFLINE   # 传统渠道只作参考：有结论就不进下面的名额分配（业主 2026-12-15）
        r["confidence"] = confidence(r)
    free = {}
    for role in ("growth", "brand"):
        for i, r in enumerate(ranked(rows, role, order), 1):
            r["rank"] = str(i)
        free[role] = [r for r in ranked(rows, role, order) if not r["verdict"]]
    for verdict, quota in (("本季测试", pf["testing_at_once_max"]), ("下季候选", pf["next_bets_max"])):
        while quota and any(free.values()):
            for role in ("growth", "brand"):
                if quota and free[role]:
                    free[role].pop(0)["verdict"] = verdict
                    quota -= 1
    for r in rows:
        r["verdict"] = r["verdict"] or "待测清单"


def ranked(rows, role, order, key=lambda r: r):
    """一张表（增长或品牌）里过了 fail 门槛的渠道按三项总分、相关度、rubric 顺序排（资源不参与）。key 取分数来源（复评用）。"""
    tot = lambda r: sum(float(key(r)[k]) for k in SCORED)
    return sorted([r for r in rows if r["role"] == role and r["gate"] != "fail"],
                  key=lambda r: (-round(tot(r), 1), -float(key(r)["relevance"]), order.index(r["channel_id"])))


def norm_url(u):
    return re.sub(r"^https?://(www\.)?", "", u.split("#")[0]).rstrip("/")


def blob(b):
    """raw/** 和上游表的全部文字，"采证"的网址要能在这里找到（原 growth-channels channel_check.py）。"""
    files = [*b.glob("raw/**/*.txt"), *b.glob("raw/**/*.json"), *b.glob("raw/**/*.csv"), *(b / p for p in UPSTREAM)]
    t = "\n".join(p.read_text(encoding="utf-8", errors="ignore") for p in files if p.exists())
    return t, urllib.parse.unquote(t)


def rescore_problems(rows, R, d):
    """两张表各取过门槛（pass）的数字渠道前三名（传统渠道参考不算），比复评排出的前两名（含先后）和主表是否一致（评审 3.3）。"""
    p = d / "rescore.csv"
    if not p.exists():
        return [f"没有 {p.name}：两张表前三名要另开子任务只看依据重打一次"]
    re_ = {r["channel_id"]: r for r in load(p)}
    order = list(R["channels"])
    bad = [f"{p.name} {c} {k}={re_[c].get(k)!r} 不在 1–10" for c in re_ for k in FACTORS
           if (k in SCORED or re_[c].get(k)) and not SCORE.fullmatch(re_[c].get(k) or "")]   # 资源可不填
    for role in ("growth", "brand"):
        top = [r for r in ranked(rows, role, order) if r["gate"] == "pass" and r["verdict"] != OFFLINE][:3]   # 传统渠道不推荐，不复评（业主 2026-12-15）
        miss = [r["channel_id"] for r in top if r["channel_id"] not in re_]
        bad += [f"{p.name} 缺 {c}（{role} 表前三名）" for c in miss]
        if miss or bad:
            continue
        main = [r["channel_id"] for r in top[:2]]
        again = [r["channel_id"] for r in ranked(top, role, order, key=lambda r: re_[r["channel_id"]])[:2]]
        if main != again:
            bad.append(f"{role} 表前两名复评不一致：主表 {main}，复评 {again}（回到相差的格子重看依据，最多两轮，仍不一致设 approved_weak）")
    return bad


def check(biz, write=False, root=ROOT):
    R = yaml.safe_load(open(SKILL / "rubric.yaml", encoding="utf-8"))
    b = root / "businesses" / biz
    d = b / "workflows" / "05_channels"
    p = d / "channel_feasibility.csv"
    if not p.exists():
        return [f"没有 {p}"]
    rows = load(p)
    old = bool(rows) and list(rows[0].keys()) == OLD_COLS
    if old:
        print(f"  提示：{OLD_NOTE}")   # 旧产出不重算、不判失败（业主 2026-12-23）
    elif not rows or list(rows[0].keys()) != COLS:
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
    bad = []
    for r in rows:
        cid, c = r["channel_id"], R["channels"][r["channel_id"]]
        if r["role"] != c["role"]:
            bad.append(f"{cid} role 应为 {c['role']}")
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
            ev = r[k + "_evidence"]
            if not SCORE.fullmatch(r[k]):
                bad.append(f"{cid} {k}={r[k]!r} 不在 1–10（最多一位小数）")
            elif len(ev) < 10:
                bad.append(f"{cid} {k} 没写依据")
            elif not kind(ev):
                bad.append(f"{cid} {k} 依据要以 {'/'.join(KINDS)} 之一开头")
            elif kind(ev) == "采证":
                urls = URL.findall(ev)
                if not urls:
                    bad.append(f"{cid} {k} 写了采证但没有网址")
                bad += [f"{cid} {k} 采证网址只有域名，要写到具体页面：{u}" for u in urls if "/" not in norm_url(u)]  # 裸域名总能对上
                bad += [f"{cid} {k} 采证网址在 raw 和上游表里找不到：{u}" for u in urls
                        if "/" in norm_url(u) and norm_url(u) not in text and urllib.parse.unquote(norm_url(u)) not in dec]
        for k, line in GAP_BELOW.items():
            if old or not SCORE.fullmatch(r[k]):
                continue
            if float(r[k]) < line and not r["resource_gap"].startswith(GAPS):
                bad.append(f"{cid} {k}={r[k]} 低于 {line}，resource_gap 要以 {'/'.join(GAPS)} 开头写缺什么")
            elif float(r[k]) >= line and r["resource_gap"]:
                bad.append(f"{cid} {k}={r[k]} 不低于 {line}，resource_gap 应留空")
        if cid in PENDING and not (d.parent / PENDING[cid]).exists():
            if not any(REVIEW in r[x] for x in ["gate_evidence"] + [k + "_evidence" for k in FACTORS]):
                bad.append(f"{cid} 第 13、14 步还没出，依据里要写\"{REVIEW}\"")
    if old:   # 旧版四项 /40：只读核对 total = 四项之和，不重算 rank/verdict、不查复评、不写回
        for r in rows:
            try:
                s4 = sum(float(r[k]) for k in ("relevance", "compete", "reach", "resources"))
                if abs(float(r["total"]) - s4) > 0.05:
                    bad.append(f"{r['channel_id']} 旧版 total={r['total']}，四项之和是 {s4:g}")
            except (KeyError, ValueError):
                pass
    if bad or old:
        return bad
    was = [(r["total"], r["rank"], r["verdict"], r["confidence"]) for r in rows]
    decide(rows, R)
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
    with tempfile.TemporaryDirectory() as t:
        root = Path(t)
        b = root / "businesses" / "x"
        d = b / "workflows" / "05_channels"
        d.mkdir(parents=True)
        (b / "raw" / "growth-feasibility" / "r1").mkdir(parents=True)
        (b / "raw" / "growth-feasibility" / "r1" / "p.txt").write_text("https://www.example.com/groups/a 12K members", encoding="utf-8")
        rows = []
        for i, (cid, c) in enumerate((k, c) for k, c in R["channels"].items() if applies(c, set())):
            r = dict.fromkeys(COLS, "")
            r.update(channel_id=cid, channel=c["name"], role=c["role"], gate="pass")
            for k in FACTORS:
                r[k], r[k + "_evidence"] = f"{1 + i % 9}.{i % 10}", "上游：依据依据依据依据"
            r["resource_gap"] = "缺人手：没人出镜" if float(r["resources"]) < 5 else ""
            rows.append(r)
        by = {r["channel_id"]: r for r in rows}
        for cid in PENDING:
            by[cid]["reach_evidence"] = f"判断：结果页前 10 名多是大站，{REVIEW}"
        by["gbp"].update(gate="fail", gate_evidence="纯线上服务，没有门店地址")
        for k in FACTORS:
            by["gbp"][k] = by["gbp"][k + "_evidence"] = ""
        by["gbp"]["resource_gap"] = ""
        by["google_ads"].update(gate="wait", gate_evidence="业主不规定预算，等预算", trigger="有了测试预算")
        for k in SCORED:   # 传统渠道（digital: false）三项总分最高：照常排第一，但不占本季测试名额
            by["sponsorship"][k] = "10"
        by["sponsorship"].update(resources="1.0", resource_gap="缺人手：没人去现场")   # 资源最低也不降档、不扣总分
        by["cold_outreach"].update(gate="wait", gate_evidence="没人能亲自打电话或上门", trigger="有了专人")
        p = d / "channel_feasibility.csv"
        save(p, rows)
        bad = check("x", write=True, root=root)
        out = {r["channel_id"]: r for r in load(p)}
        got = {c: r["verdict"] for c, r in out.items()}
        assert got["gbp"] == "不做" and got["google_ads"] == "待测清单" and "在做" not in got.values(), got
        assert got["sponsorship"] == OFFLINE and out["sponsorship"]["rank"] == "1" and out["sponsorship"]["total"] == "30.0", out["sponsorship"]
        assert got["cold_outreach"] == OFFLINE, got   # wait 的传统渠道也不进待测清单
        assert all(R["channels"][c].get("digital", True) for c, v in got.items() if v in ("本季测试", "下季候选", "待测清单")), got
        assert list(got.values()).count("本季测试") == 2, got
        assert list(got.values()).count("下季候选") == 2, got
        assert bad == ["没有 rescore.csv：两张表前三名要另开子任务只看依据重打一次"], bad
        # 复评：照抄主表分数 → 一致；把增长表第二名抬到第一 → 不一致
        rows, order = load(p), list(R["channels"])
        top = {role: [r for r in ranked(rows, role, order) if r["gate"] == "pass" and r["verdict"] != OFFLINE][:3] for role in ("growth", "brand")}
        def write_re(bump=None, ks=FACTORS):
            with open(d / "rescore.csv", "w", encoding="utf-8", newline="") as f:
                w = csv.writer(f)
                w.writerow(["channel_id"] + ks)
                for r in top["growth"] + top["brand"]:
                    w.writerow([r["channel_id"]] + ["10" if r["channel_id"] == bump else r[k] for k in ks])
        write_re()
        assert check("x", root=root) == [], check("x", root=root)
        write_re(ks=SCORED)   # 复评可以不打资源
        assert check("x", root=root) == [], check("x", root=root)
        write_re(bump=top["growth"][1]["channel_id"])
        assert any("growth 表前两名复评不一致" in x for x in check("x", root=root)), check("x", root=root)
        write_re()
        # 资源低于 5.0 要写 resource_gap；5.0 以上要留空；资源分不影响排名
        rows = load(p)
        g = next(r for r in rows if r["gate"] == "pass" and float(r["resources"]) >= 5)
        g["resource_gap"] = "缺预算"
        save(p, rows)
        assert any("应留空" in x for x in check("x", root=root)), check("x", root=root)
        g["resource_gap"], g["resources"] = "", "2.0"
        save(p, rows)
        assert any("resource_gap 要以" in x for x in check("x", root=root)), check("x", root=root)
        g["resource_gap"] = "缺技能、缺人手：要剪辑，没人做"
        save(p, rows)
        assert check("x", root=root) == [], check("x", root=root)   # 总分、排名都没变
        # 证据把握：两格"判断/没查" → 低
        rows = load(p)
        rows[3]["resources_evidence"] = "判断：资源格不算把握"
        save(p, rows)
        assert check("x", root=root) == [], check("x", root=root)
        rows[3]["relevance_evidence"], rows[3]["compete_evidence"] = "判断：没有采集证据，按常识打分", "没查：要登录才看得到成员数"
        save(p, rows)
        assert any("跑 --write" in x for x in check("x", root=root))
        check("x", write=True, root=root)
        assert load(p)[3]["confidence"] == "低", load(p)[3]
        # 采证要有能在 raw 找到的网址
        rows = load(p)
        rows[3]["reach_evidence"] = "采证：https://example.com/groups/a/ 成员 12K，2026-12-13"
        save(p, rows)
        assert check("x", write=True, root=root) == [], check("x", root=root)
        rows[3]["reach_evidence"] = "采证：https://example.com/groups/zzz 成员 12K"
        save(p, rows)
        assert any("找不到" in x for x in check("x", root=root))
        rows[3]["reach_evidence"] = "采证：https://www.example.com/ 成员 12K"
        save(p, rows)
        assert any("只有域名" in x for x in check("x", root=root)), check("x", root=root)
        rows[3]["reach_evidence"] = "成员 12K（没写开头）"
        save(p, rows)
        assert any("依据要以" in x for x in check("x", root=root))
        rows[3]["reach_evidence"] = "上游：竞品主表 C02"
        # 第 13、14 步没出时 seo、geo 要标复核；出了就不要求
        by = {r["channel_id"]: r for r in rows}
        by["seo"]["reach_evidence"] = "判断：结果页前 10 名多是大站"
        save(p, rows)
        assert any("seo 第 13、14 步还没出" in x for x in check("x", root=root))
        (b / "workflows" / "11_seo").mkdir()
        (b / "workflows" / "11_seo" / "seo_topic_sheet.csv").write_text("keyword\n", encoding="utf-8")
        assert not any(x.startswith("seo ") for x in check("x", write=True, root=root)), check("x", root=root)
        rows = load(p)
        rows[3]["reach"] = "10.5"
        save(p, rows)
        assert any("不在 1–10" in x for x in check("x", root=root))
        rows[3]["reach"] = "7.4"
        rows[5]["total"] = "99"
        save(p, rows)
        assert any("跑 --write" in x for x in check("x", root=root))
        # 向后兼容：2026-12-15 前的旧 csv 没有当天后补的行，只提示、不报渠道不一致
        save(p, [r for r in load(p) if R["channels"][r["channel_id"]].get("added") != "2026-12-15"])
        assert not any("渠道和 rubric 不一致" in x for x in check("x", write=True, root=root)), check("x", root=root)
        # 旧版四项 /40 表（没有 resource_gap）：只提示，不判失败，--write 也不改文件
        rows = load(p)
        for r in rows:
            r.pop("resource_gap")
            if r["total"]:
                r["total"] = f"{sum(float(r[k]) for k in FACTORS):.1f}"
        with open(p, "w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=OLD_COLS)
            w.writeheader()
            w.writerows(rows)
        before = p.read_bytes()
        assert check("x", write=True, root=root) == [] and p.read_bytes() == before, check("x", root=root)
        save(p, [{**r, "resource_gap": "缺人手：没人出镜" if r["resources"] and float(r["resources"]) < 5 else ""} for r in rows])
        check("x", write=True, root=root)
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
