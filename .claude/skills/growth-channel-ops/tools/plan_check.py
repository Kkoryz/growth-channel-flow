"""第 16 步单渠道方案的检查和客户版导出（0 调用）。

用法（在 growth_ops 根目录）：
  python .claude/skills/growth-channel-ops/tools/plan_check.py <biz> <channel_id> [--root DIR] [--agency BIZ]
  python .claude/skills/growth-channel-ops/tools/plan_check.py <biz> --all [--root DIR] [--agency BIZ]
--root：含 businesses/ 的目录（默认本仓库；试跑用临时目录）。--all：逐个查 plans/ 下的方案，
查本季测试的渠道都有完整方案，再重写 plans/_index.md（链条表第 16 步的状态文件）。

读 workflows/05_channels/plans/<channel_id>.md（内部版），查：
  1 渠道合法：在 channel_feasibility.csv 里且是本季测试 / 下季候选，或 front matter owner_requested: true；本季测试必须 depth: full
  2 小节齐全：full 要 15 节（## 1. 结论和角色 … ## 15. 第一批交付），light（下季候选轻量版）要第 1、2、10、11 节
  3 字段：role 和 csv 一致；full 按 rubric test_plan.fields（增长）或 brand_plan.fields（品牌）逐个写成 **字段**；light 要 **目标**、**触发条件**
  4 和第 10 步一致：第 1 节有 {.score} 表，该渠道三个计分项、总分、结论、资源参考分和 csv 逐字相同（旧版四项 csv 按旧列序；
    2026-12-24 起品牌渠道另评不打分，品牌行是 渠道 / 买家每周在 / 进得去 / 结论）；SEO、AI 搜索第 1 节写了"复核"
  5 每节有出处：每节有反引号课程出处或"课程没讲"；全文引语过 quote_check
  6 不是模板：第 4 节表格第一列每个对象都能在上游产出或 raw 里找到（full 至少 5 个）；第 6 节每行挂 T/E/F 编号；第 5 节每行挂 F 编号或"待业主给"
  7 客户版：去掉 front matter、"## 给业主的说明"、〔依据：…〕后没有内部说法、课程说法、推断/猜测、金额（profile 价格短语除外）；
    每个数字都能在上游产出、profile 或手册里找到；和别家同渠道方案句子重合 ≤30%
  8 草稿（full）：<channel_id>_drafts/ 过 growth-weekly 的 check_weekly.py；文件名用该渠道登记的前缀（DRAFT_PREFIX，取自各手册第 15 节）；
    Reddit 只出监听简报，不要求草稿目录
  9 读得懂（full）：front matter reader_check 三条（下周一做什么、每周花多久、怎么算成功）都答上
  10 摘要：<channel_id>.summary.md 正好五行（做什么 / 多久一次 / 先交什么 / 过线值 / 你们要做的事），数字都在客户版里
依据不足：手册 basis 里"没有课"的节，加上方案里只有"Claude 规则（待找课）"没有课程出处的节，合计超过 6 节 → 应设 approved_weak（weak_reason: evidence）。
全过才导出 plans/export/<channel_id>.zh.html（有 <channel_id>.en.md 时另出 .en.html），RESULT PASS。
自检：--selftest（rubric 的渠道都有手册、basis 15 项、草稿前缀登记）。
"""
import csv
import datetime
import re
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[4]
SK = REPO / ".claude/skills"
sys.path.insert(0, str(REPO / "tools"))
sys.path.insert(0, str(SK / "growth-proposal/tools"))
sys.path.insert(0, str(SK / "growth-weekly/tools"))
sys.path.insert(0, str(SK / "growth-feasibility/tools"))
import gops_params as gp  # noqa: E402
import md_mini  # noqa: E402
import quote_check  # noqa: E402
import render_brand  # noqa: E402
from build_report import INTERNAL, client_body  # noqa: E402

SECTIONS = ["结论和角色", "目标和假设", "受众和现状", "选点", "设置清单", "内容和信息", "渠道内的做法", "节奏",
            "投入", "衡量和过线", "停线和结果处理", "风险和红线", "业主要做的事", "线索交接", "第一批交付"]
LIGHT = [1, 2, 10, 11]
REFS = SK / "growth-channel-ops/references"


def handbooks():
    """{channel_id: 手册名}，从各手册 front matter 的 channels 读，不手写。"""
    out = {}
    for p in sorted(REFS.glob("*.md")):
        for cid in gp.front_matter(p).get("channels") or []:
            out[cid] = p.stem
    return out


HANDBOOK = handbooks()
# 草稿文件名前缀，以各手册第 15 节为准（li_ 是 LinkedIn 自然帖，LinkedIn 广告用 lia_，别混）
DRAFT_PREFIX = {
    "seo": ["article_"], "geo": ["article_", "entity_"], "gbp": ["gbp_"], "reviews": ["reviews_"],
    "facebook_groups": ["fb_"], "facebook_page": ["fb_"], "linkedin": ["li_"], "x": ["x_"],
    "borrowed": ["bw_"], "influencer": ["inf_"], "trade_shows": ["ts_"],
    "google_ads": ["gads_"], "meta_ads": ["mads_"], "linkedin_ads": ["lia_"], "shopping_ads": ["shop_"],
    "abm": ["abm_"], "email": ["email_"], "partners": ["partners_"], "referral": ["referral_"],
    "youtube": ["yt_"], "instagram": ["ig_"], "tiktok": ["tt_"],
    "reddit": ["reddit_"], "marketplace": ["mkt_"], "b2b_platforms": ["b2b_"], "xiaohongshu": ["xhs_"],
    "wechat": ["wx_"], "public_tenders": ["tender_"],
    # 2026-12-14 补的 6 个渠道
    "lsa": ["lsa_"], "display_video_ads": ["dva_"], "pr": ["pr_"], "own_events": ["ev_"], "affiliate": ["aff_"], "offline_ads": ["off_"],
}
NO_DRAFTS = {"reddit"}  # other.md A 章第 15 节：只读，只出监听简报，没有发帖草稿和草稿目录
SUMMARY = ["做什么", "多久一次", "先交什么", "过线值", "你们要做的事"]
WORDY = re.compile(r"推断|猜测|例子比率|待补|Inclusions to be confirmed|owner_queue|front matter")
MONEY = re.compile(gp.CURRENCY.pattern + r"|\d\s?(元|美元|加元|刀)", re.I)  # 和周草稿、落地页共用 tools/gops_params.py 的金额正则，加中文币种
NUM = re.compile(r"\d[\d,]*(?:\.\d+)?")
OVERLAP = 0.30   # 两家同渠道客户版句子重合上限：课程没讲，Claude 规则（待找课）
WEAK_MAX = 6     # 依据不足的节数上限（四成）：课程没讲，Claude 规则（待找课）


def nums(text):
    return {n.replace(",", "").rstrip(".") for n in NUM.findall(text)}


def fields(role):
    y = (SK / "growth-feasibility/rubric.yaml").read_text(encoding="utf-8")
    key = "test_plan" if role == "growth" else "brand_plan"
    m = re.search(rf"^{key}:.*?\n\s+fields:\s*\[([^\]]*)\]", y, re.M | re.S)
    return [f.strip() for f in m.group(1).split(",")] if m else []


def sections(md):
    """{节号: 正文}，按 '## N. 名称' 切。"""
    out, cur = {}, None
    for line in md.splitlines():
        m = re.match(r"^## (\d+)\. (.+?)\s*$", line)
        if m:
            cur = int(m.group(1))
            out[cur] = {"name": m.group(2), "text": ""}
        elif line.startswith("## "):
            cur = None
        elif cur is not None:
            out[cur]["text"] += line + "\n"
    return out


def table_rows(text):
    rows = [[c.strip() for c in l.strip().strip("|").split("|")] for l in text.splitlines() if l.startswith("|")]
    rows = [r for r in rows if not re.fullmatch(r"[\s:-]*", "".join(r))]
    return rows[1:]


def corpus(biz_dir):
    """上游产出 + raw + profile 的全文（不含 plans/ 自己）。"""
    parts = []
    for p in list((biz_dir / "workflows").rglob("*")) + list((biz_dir / "raw").rglob("*")):
        if p.is_file() and p.suffix in (".md", ".csv", ".txt", ".json", ".jsonl") and "plans" not in p.parts:
            parts.append(p.read_text(encoding="utf-8", errors="ignore"))
    parts.append((biz_dir / "profile.md").read_text(encoding="utf-8"))
    return "\n".join(parts)


def sentences(body):
    return {s.strip() for s in re.split(r"[。！？\n]", body) if len(s.strip()) >= 12}


def handbook_weak(cid):
    name = HANDBOOK.get(cid)
    if not name:
        return None
    fm = gp.front_matter(REFS / f"{name}.md")
    basis = fm.get(f"basis_{cid}") or fm.get("basis") or []
    return [i + 1 for i, b in enumerate(basis) if b == "没有课"]


def check(root, biz, cid, agency=None):
    bd = root / "businesses" / biz
    w = bd / "workflows/05_channels"
    plan = w / "plans" / f"{cid}.md"
    bad, notes = [], []
    if not plan.exists():
        return [f"没有方案文件 {plan}"], notes, {}
    md = plan.read_text(encoding="utf-8")
    fm = gp.front_matter(plan)
    rows = {r["channel_id"]: r for r in csv.DictReader(open(w / "channel_feasibility.csv", encoding="utf-8-sig"))}
    row = rows.get(cid)
    depth = fm.get("depth", "full")
    # 1 渠道合法
    if not row:
        bad.append(f"{cid} 不在 channel_feasibility.csv")
        row = {}
    verdict = row.get("verdict", "")
    if row and not verdict.startswith(("本季测试", "下季候选")) and fm.get("owner_requested") != "true":
        bad.append(f"{cid} 第 10 步结论是 {verdict}，不是本季测试或下季候选，front matter 要写 owner_requested: true")
    if verdict.startswith("本季测试") and depth != "full":
        bad.append("本季测试的渠道必须出完整方案（depth: full）")
    # 2 小节齐全
    secs = sections(md)
    need = range(1, 16) if depth == "full" else LIGHT
    for n in need:
        if n not in secs or secs[n]["name"] != SECTIONS[n - 1]:
            bad.append(f"缺第 {n} 节「## {n}. {SECTIONS[n - 1]}」")
    # 3 字段
    role = row.get("role", "")
    if row and fm.get("role") != role:
        bad.append(f"front matter role 是 {fm.get('role')}，第 10 步是 {role}")
    want = fields(role) if depth == "full" else ["目标", "触发条件"]
    bad += [f"缺字段 **{f}**（{'增长' if role == 'growth' else '品牌'}渠道）" for f in want if f"**{f}**" not in md]
    # 4 和第 10 步一致
    s1 = secs.get(1, {}).get("text", "")
    lines = s1.splitlines()
    got = None
    for i, l in enumerate(lines):
        if l.strip() == "{.score}":
            for r in table_rows("\n".join(x for x in lines[i + 1:] if x.startswith("|") or not x.strip())):
                if r and r[0] == row.get("channel"):
                    got = r
    if row:
        if "fit" in row and role == "brand":   # 2026-12-24 起品牌另评：渠道 / 买家每周在 / 进得去 / 结论
            exp = [row["fit"], row["access"]]
            ok = got and got[1:3] == exp and len(got) >= 4 and got[3].startswith(verdict)
            exp_show = exp + [verdict]
        elif "resource_gap" in row:   # 三项 /30（业主 2026-12-21）：渠道 / 相关度 / 竞争能力 / 潜在触达 / 总分 / 结论 / 资源匹配（参考）
            exp = [row[k] for k in ("relevance", "compete", "reach", "total")]
            ok = got and got[1:5] == exp and len(got) >= 7 and got[5].startswith(verdict) and got[6].startswith(row["resources"])
            exp_show = exp + [verdict, row["resources"]]
        else:                       # 旧版四项 /40 的 csv：资源在总分前
            exp = [row[k] for k in ("relevance", "compete", "reach", "resources", "total")]
            ok = got and got[1:6] == exp and len(got) >= 7 and got[6].startswith(verdict)
            exp_show = exp + [verdict]
        if not got:
            bad.append(f"第 1 节没有 {{.score}} 表或表里没有「{row.get('channel')}」这一行")
        elif not ok:
            bad.append(f"第 1 节评分 {got[1:7]}，第 10 步是 {exp_show}")
        if ("增长渠道" if role == "growth" else "品牌渠道") not in s1:
            bad.append(f"第 1 节没写角色（{'增长渠道' if role == 'growth' else '品牌渠道'}）")
    if cid in ("seo", "geo") and "复核" not in s1:
        bad.append("SEO / AI 搜索方案第 1 节要写用第 13、14 步数据复核的结论（含'复核'）")
    # 5 每节有出处
    only_mine = 0
    for n in need:
        t = secs.get(n, {}).get("text", "")
        cited = bool(quote_check.CITE.search(t))
        if not cited and "课程没讲" not in t:
            bad.append(f"第 {n} 节没有课程出处，也没写「课程没讲：来源」")
        if not cited and "Claude 规则" in t:
            only_mine += 1
    n_q, qbad = quote_check.check(str(plan))
    bad += [f"引语：{b}" for b in qbad]
    weak_hb = handbook_weak(cid)
    if weak_hb is None:
        notes.append(f"{cid} 还没有渠道手册（references/），按骨架和课程直接写")
        weak_hb = []
    weak = len(set(weak_hb)) + only_mine > WEAK_MAX
    # 6 不是模板
    up = corpus(bd)
    low = up.lower()
    if depth == "full":
        objs = [r[0].strip("`*\"' ") for r in table_rows(secs.get(4, {}).get("text", "")) if r and r[0].strip()]
        miss = [o for o in objs if o.lower() not in low]
        if len(objs) - len(miss) < 5:
            bad.append(f"第 4 节能在上游找到的具体对象不到 5 个（共 {len(objs)} 个）")
        bad += [f"第 4 节对象在上游产出和 raw 里找不到：{o}" for o in miss]
        for r in table_rows(secs.get(6, {}).get("text", "")):
            if not re.search(r"\b(T\d{2,3}|E\d{4}|F\d+)\b", " ".join(r)):
                bad.append(f"第 6 节选题没挂编号（T / E / F）：{r[0][:30]}")
        for r in table_rows(secs.get(5, {}).get("text", "")):
            if not re.search(r"\bF\d+\b|待业主给", " ".join(r)):
                bad.append(f"第 5 节设置项没挂事实编号或「待业主给」：{r[0][:30]}")
    # 7 客户版
    prof = gp.profile(bd / "profile.md")
    prices = prof.items("copy.price_phrases")
    hb = HANDBOOK.get(cid)
    hb_text = (REFS / f"{hb}.md").read_text(encoding="utf-8") if hb else ""
    known = nums(up) | nums(hb_text)
    bodies = {"zh": client_body(md)}
    en = w / "plans" / f"{cid}.en.md"
    if en.exists():
        bodies["en"] = client_body(en.read_text(encoding="utf-8"))
    for lang, body in bodies.items():
        tag = "客户版" if lang == "zh" else "英文客户版"
        bad += [f"{tag}内部说法：{l.strip()[:60]}" for l in body.splitlines() if INTERNAL.search(l) or WORDY.search(l)]
        bad += [f"{tag}课程说法：{l}" for l in md_mini.course_lines(body)]
        bad += [f"{tag}去掉依据后留下空项或空单元格：{l.strip()[:40]}" for l in body.splitlines()
                if re.fullmatch(r"\s*(?:[-*]|\d+\.)\s*", l) or re.search(r"\|\s*\|\s*$", l) and l.startswith("|") and not set(l) <= set("|-: ")]
        t = body
        for p in prices:
            t = t.replace(p, " ")
        bad += [f"{tag}金额（只许 profile 价格短语）：{m.group(0)}" for m in MONEY.finditer(t)]
        new = sorted(nums(body) - known, key=lambda x: (len(x), x))
        if new:
            bad.append(f"{tag}有上游和手册里都没有的数字：{new[:12]}")
    mine = sentences(bodies["zh"])
    for other in (root / "businesses").glob(f"*/workflows/05_channels/plans/{cid}.md"):
        if other.resolve() == plan.resolve() or not mine:
            continue
        share = len(mine & sentences(client_body(other.read_text(encoding="utf-8")))) / len(mine)
        if share > OVERLAP:
            bad.append(f"客户版和 {other.parts[-5]} 的同渠道方案句子重合 {share:.0%}（上限 {OVERLAP:.0%}）")
    # 8 草稿
    dd = w / "plans" / f"{cid}_drafts"
    if depth == "full" and not (cid in NO_DRAFTS and not dd.exists()):
        if not dd.exists() or not list(dd.glob("*.md")):
            bad.append(f"没有第一批草稿 {dd.name}/")
        else:
            pre = tuple(DRAFT_PREFIX.get(cid, []))
            if pre:
                bad += [f"草稿文件名要以 {' / '.join(pre)} 开头（手册第 15 节）：{f.name}" for f in sorted(dd.glob("*.md"))
                        if not f.name.startswith(pre)]
            r = subprocess.run([sys.executable, str(SK / "growth-weekly/tools/check_weekly.py"), "--biz", str(bd / "profile.md"),
                                "--dir", str(dd), "--facts", str(bd / "workflows/12_geo/01_facts.csv")],
                               capture_output=True, text=True, encoding="utf-8")
            if "RESULT PASS" not in r.stdout:
                bad.append("草稿 check_weekly 没过：" + " | ".join(l.strip() for l in r.stdout.splitlines() if l.strip().startswith("-"))[:300])
    # 9 读得懂
    if depth == "full":
        rc = fm.get("reader_check") or []
        if len(rc) < 3 or any(not x.split("：", 1)[-1].strip() or "答不出" in x for x in rc):
            bad.append("front matter reader_check 要三条答案（下周一做什么、每周花多久、怎么算成功），子任务扮业主读客户版后写")
    # 10 摘要
    sm = w / "plans" / f"{cid}.summary.md"
    if not sm.exists():
        bad.append(f"没有摘要 {sm.name}")
    else:
        sl = [l for l in sm.read_text(encoding="utf-8").splitlines() if l.strip()]
        if len(sl) != 5 or any(not l.startswith(k + "：") for l, k in zip(sl, SUMMARY)):
            bad.append("摘要要正好五行，依次以 " + "、".join(k + "：" for k in SUMMARY) + " 开头")
        st = "\n".join(sl)
        bad += [f"摘要内部或课程说法：{l[:40]}" for l in sl if INTERNAL.search(l) or WORDY.search(l) or md_mini.COURSE.search(l)]
        extra = sorted(nums(st) - nums(bodies["zh"]))
        if extra:
            bad.append(f"摘要里有客户版正文没有的数字：{extra}")
    info = {"fm": fm, "row": row, "depth": depth, "weak": weak, "bodies": bodies, "quotes": n_q,
            "weak_n": len(set(weak_hb)) + only_mine}
    if weak and fm.get("status") == "approved":
        bad.append(f"依据不足 {info['weak_n']} 节（>{WEAK_MAX}），status 应为 approved_weak、weak_reason: evidence")
    if not bad:
        export(root, biz, cid, bodies, agency)
    return bad, notes, info


def export(root, biz, cid, bodies, agency):
    bd = root / "businesses" / biz
    prof = gp.profile(bd / "profile.md")
    # 占位品牌（fact_status 不是 confirmed）不印客户名（业主 2026-12-13，同 build_proposal #49）
    brand = "" if prof.status("brand") not in ("", "confirmed") else render_brand.values(prof)["brand"]
    ag = ""
    if agency and "--agency-brand" in sys.argv:  # 业主 2026-12-13：暂不用代理名义，要印才加 --agency-brand
        ap = root / "businesses" / agency / "profile.md"
        ag = render_brand.values(gp.profile(ap if ap.exists() else agency))["brand"]
    out = bd / "workflows/05_channels/plans/export"
    out.mkdir(parents=True, exist_ok=True)
    for lang, body in bodies.items():
        zh = lang == "zh"
        lines = body.splitlines()
        title = re.sub(r"^#\s+", "", next((l for l in lines if l.startswith("# ")), cid))
        vals = {"lang": "zh-CN" if zh else "en", "title": title, "client": brand, "agency": ag,
                "date": datetime.date.today().isoformat(), "kicker": "单渠道方案" if zh else "Channel plan",
                "draft": "草稿，待确认" if zh else "Draft, to be confirmed",
                "prepared_label": "编制" if zh else "Prepared by", "date_label": "日期" if zh else "Date",
                "body": md_mini.convert("\n".join(l for l in lines if not l.startswith("# ")), "待确认" if zh else "To be confirmed")}
        t = md_mini.fill_report(SK / "growth-proposal/report_template.html", vals)  # 没给代理名时去掉封面空的"编制"和左上角的"."
        (out / f"{cid}.{lang}.html").write_text(t, encoding="utf-8")


def index(root, biz, agency=None):
    w = root / "businesses" / biz / "workflows/05_channels"
    rows = {r["channel_id"]: r for r in csv.DictReader(open(w / "channel_feasibility.csv", encoding="utf-8-sig"))}
    plans = sorted(p for p in (w / "plans").glob("*.md") if p.name != "_index.md" and not p.name.endswith((".summary.md", ".en.md")))
    bad_all, table, inputs, statuses, weak_reasons, run_ids = [], [], [], [], [], []
    for cid, r in rows.items():
        if r["verdict"].startswith("本季测试") and not (w / "plans" / f"{cid}.md").exists():
            bad_all.append(f"本季测试的 {cid} 还没有方案")
    for p in plans:
        cid = p.stem
        bad, notes, info = check(root, biz, cid, agency)
        fm = info.get("fm", {})
        ok = not bad
        for b in bad:
            bad_all.append(f"{cid}：{b}")
        st = fm.get("status", "draft") if ok else "draft"
        statuses.append(st)
        if fm.get("weak_reason"):
            weak_reasons.append(fm["weak_reason"])
        inputs += [i for i in fm.get("inputs", []) if i not in inputs]
        run_ids.append(fm.get("run_id", ""))
        table.append(f"| {rows.get(cid, {}).get('channel', cid)} | {cid} | {rows.get(cid, {}).get('verdict', '业主点名')} | "
                     f"{info.get('depth', '')} | {st} | {cid}.md | {'export/' + cid + '.zh.html' if ok else '—'} | {cid}.summary.md |")
    status = "draft" if bad_all or not statuses else ("approved" if all(s == "approved" for s in statuses) else "approved_weak")
    today = datetime.date.today().isoformat()
    fm = ["---", "skill: growth-channel-ops", "version: 1", f"run_id: {max(run_ids) if run_ids else today}", f"created: {today}",
          f"status: {status}"]
    if status == "approved_weak":
        fm.append(f"weak_reason: {weak_reasons[0] if weak_reasons else 'evidence'}")
    fm += ["inputs:"] + [f"  - {i}" for i in inputs] + ["outputs:"] + [f"  - workflows/05_channels/plans/{p.name}" for p in plans]
    fm += ["owner_gate: publish", "---", ""]
    body = ["# 单渠道方案索引", "", "plan_check.py --all 生成，不手改。", "",
            "| 渠道 | channel_id | 第 10 步结论 | 深度 | 状态 | 内部版 | 客户版 | 摘要 |", "|---|---|---|---|---|---|---|---|"] + table
    (w / "plans" / "_index.md").write_text("\n".join(fm + body) + "\n", encoding="utf-8")
    return bad_all, status


def selftest():
    y = (SK / "growth-feasibility/rubric.yaml").read_text(encoding="utf-8")
    block = re.split(r"^\S", y.split("\nchannels:\n", 1)[1], flags=re.M)[0]
    ids = re.findall(r"^  ([a-z_0-9]+):", block, re.M)
    assert len(ids) >= 20, ids
    offline = set(re.findall(r"^  ([a-z_0-9]+):\n(?:    .*\n)*?    digital: false", block, re.M))   # 传统渠道只作参考，不出单渠道方案（业主 2026-12-15）
    assert {"sponsorship", "cold_outreach"} <= offline, offline
    assert set(ids) - offline <= set(HANDBOOK), f"rubric 渠道没有手册：{sorted(set(ids) - offline - set(HANDBOOK))}"
    for cid, name in HANDBOOK.items():
        fm = gp.front_matter(REFS / f"{name}.md")
        basis = fm.get(f"basis_{cid}") or fm.get("basis") or []
        assert len(basis) == 15 and set(basis) <= {"课程", "部分课程", "没有课"}, (cid, basis)
        assert DRAFT_PREFIX.get(cid), f"{cid} 没登记草稿前缀"
    assert set(DRAFT_PREFIX) <= set(HANDBOOK), sorted(set(DRAFT_PREFIX) - set(HANDBOOK))
    assert HANDBOOK["gbp"] == "local" and HANDBOOK["seo"] == "seo" and HANDBOOK["xiaohongshu"] == "other"
    assert not "lia_x.md".startswith(tuple(DRAFT_PREFIX["linkedin"]))
    print(f"selftest ok: plan_check（{len(HANDBOOK)} 个渠道，{len(set(HANDBOOK.values()))} 本手册）")


def main(a):
    if "--selftest" in a:
        selftest()
        return 0
    if not a or a[0].startswith("-"):
        sys.exit(__doc__)
    root = Path(a[a.index("--root") + 1]) if "--root" in a else REPO
    agency = a[a.index("--agency") + 1] if "--agency" in a else None
    biz = a[0]
    if "--all" in a:
        bad, status = index(root, biz, agency)
        for b in bad:
            print("  - " + b)
        print(f"_index.md 已重写，status: {status}")
        print("RESULT " + ("FAIL" if bad else "PASS"))
        return 1 if bad else 0
    cid = a[1]
    bad, notes, info = check(root, biz, cid, agency)
    for n in notes:
        print("  · " + n)
    for b in bad:
        print("  - " + b)
    if info:
        print(f"引语 {info['quotes']} 条；依据不足 {info['weak_n']} 节（上限 {WEAK_MAX}）" +
              ("：应设 approved_weak，weak_reason: evidence" if info["weak"] else ""))
    if not bad:
        print(f"已出 plans/export/{cid}." + " / .".join(f"{l}.html" for l in info["bodies"]))
    print("RESULT " + ("FAIL" if bad else "PASS"))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
