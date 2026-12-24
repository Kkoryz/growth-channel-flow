"""把第 10 步的渠道可行性报告导出成给客户的 HTML（A4 分页；要 PDF 用 growth-proposal 的 tools/cdp_pdf.mjs 打印，见 design_spec.md 第 6 节）。2026-12-13 由原第 18 步挪来。

用法（在 growth_ops 根目录）：
  python .claude/skills/growth-feasibility/tools/build_report.py <biz> [--agency <biz>]
  python .claude/skills/growth-feasibility/tools/build_report.py --selftest   （只测评分表比对，零调用）

读 workflows/05_channels/feasibility_report.md（内部版，带课程出处），去掉 front matter、"## 给业主的说明"整节、
〔依据：…〕 和"依据："开头的行（课程出处只写在这两处），用 growth-proposal 的
Paged.js 模板（report_template.html）和 md_mini 转成 workflows/05_channels/export/feasibility_report.zh.html。
导出前三道检查，不过就不导出：
  1. wording()：正文没有内部说法（反引号、文件路径、decisions、rubric、untested、Claude、第 N 步、korey），
     没有内部口气（推断、猜测、例子比率；统一写"估计，第一个月数据出来后替换"，评审 4.8），
     也没有课程说法（课程、第 N 课、CXL、课程目录名等，见 md_mini.COURSE）：客户版不讲方法来源（业主 2026-12-11）。
     第 16 步 growth-channel-ops 的客户版可以 import 这个函数复用。
  2. 所有 {.score} 评分表（增长、品牌两张）合起来和 channel_feasibility.csv 逐行一致，按 csv 每行的 role 比：
     增长（2026-12-23 起）：渠道 / 相关度 / 竞争能力 / 潜在触达 / 总分（三项之和，满分 30）/ 结论 / 资源匹配（参考，不计入总分）；
     资源格以资源分开头，csv resource_gap 不空的要写"资源不够"（业主规则 2026-12-21）；
     品牌（2026-12-24 起，品牌另评、不打分）：渠道 / 买家每周在 / 进得去 / 结论；
     本季测试、下季候选里证据把握低的（csv confidence=低），结论格要写"把握低"（评审 3.2）。
     旧版 csv（带 gate 列：2026-12-23 的三项 /30 版，和更早没有 resource_gap 列的四项 /40 版）只打印一行提示，
     品牌渠道也按增长的列比对（旧版两张表同一套打分），四项 /40 版按旧列顺序（资源在总分前），不判失败。
  3. 增长表数字渠道排名第一、第二的总分差小于 1.5 时，正文要有"两者接近"，写清取前者的理由（评审 3.3；
     阈值是 Claude 规则（待找课），刻度改成 1–10、满分 30 后没有重新校准）。旧版 csv 两张表都按过门槛的第一、第二名查。
"""
import csv
import datetime
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
PROP = ROOT / ".claude/skills/growth-proposal"
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / ".claude/skills/growth-weekly/tools"))
sys.path.insert(0, str(PROP / "tools"))
import gops_params as gp  # noqa: E402
import md_mini  # noqa: E402
import render_brand  # noqa: E402

INTERNAL = re.compile(r"`|\.csv|\.md\b|\.yaml|decisions|rubric|untested|Claude|第 ?\d+ ?步|korey|推断|猜测|例子比率", re.I)
CLOSE = 1.5   # 第一、第二名分差小于它就写"两者接近"（评审 3.3；阈值是 Claude 规则（待找课）；满分从 40 改 30 后不变，没有重新校准）
OLD_NOTE = "旧版（打分前过门槛、品牌和增长同一套打分）的表，重跑第 10 步时换成 2026-12-24 新版"


def client_body(md):
    """去掉 front matter 和"## 给业主的说明"整节。"""
    md = re.sub(r"\A---\n.*?\n---\n", "", md, flags=re.S)
    md = re.sub(r"\n## 给业主的说明.*?(?=\n## |\Z)", "\n", md, flags=re.S)
    return md_mini.strip_cites(md)


def wording(body):
    """客户版措辞：内部说法、内部口气、课程说法。"""
    bad = [f"内部说法或口气：{l.strip()[:60]}" for l in body.splitlines() if INTERNAL.search(l)]
    return bad + [f"课程说法（改写成我们自己的理由，或放进〔依据：…〕）：{l}" for l in md_mini.course_lines(body)]


def problems(body, card):
    """措辞检查；所有 {.score} 表合起来要和 channel_feasibility.csv 逐行一致（三项、总分、结论开头、把握低、资源参考列）；分差小要写"两者接近"。"""
    bad = wording(body)
    lines = body.splitlines()
    got = {}
    for i, l in enumerate(lines):
        if l.strip() != "{.score}":
            continue
        for row in lines[i + 3:]:
            if not row.startswith("|"):
                break
            c = [x.strip().strip("*").strip() for x in row.strip().strip("|").split("|")]  # 和 build_proposal 同一口径：* 待确认徽标不算值
            got[c[0]] = c
    if not got:
        return bad + ["没有 {.score} 评分表"]
    with open(card, encoding="utf-8-sig", newline="") as f:
        want = list(csv.DictReader(f))
    new = bool(want) and "fit" in want[0]           # 2026-12-24 版：品牌另评
    old = bool(want) and "resource_gap" not in want[0]   # 四项 /40 版
    if not new:
        print(f"  提示：{OLD_NOTE}")
    bad += [f"评分表缺渠道：{r['channel']}" for r in want if r["channel"] not in got]
    bad += [f"评分表多出：{k}" for k in got if k not in {r["channel"] for r in want}]
    for r in want:
        c = got.get(r["channel"])
        if not c:
            continue
        if new and r["role"] == "brand":   # 品牌另评：渠道 / 买家每周在 / 进得去 / 结论
            exp, verdict, res = [r["fit"], r["access"]], c[3:4], None
        elif old:   # 旧版：渠道 / 三项 / 资源 / 总分 / 结论
            exp, verdict, res = [r[k] or "—" for k in ("relevance", "compete", "reach", "resources", "total")], c[6:7], None
        else:     # 新版：渠道 / 三项 / 总分 / 结论 / 资源（参考）
            exp, verdict, res = [r[k] or "—" for k in ("relevance", "compete", "reach", "total")], c[5:6], c[6:7]
        n = len(exp) + 1
        if c[1:n] != exp or not verdict or not verdict[0].startswith(r["verdict"]):
            bad.append(f"评分表 {c[0]}：{c[1:n + 1]}，csv 是 {exp + [r['verdict']]}")
        elif res is not None and (not res or re.match(r"[\d.]*", res[0]).group() != (r["resources"] or "")
                                  or (not r["resources"] and not res[0].startswith("—"))):
            bad.append(f"评分表 {c[0]}：资源参考列要以 {r['resources'] or '—'} 开头（放在结论后面）")
        elif res and r["resource_gap"] and "资源不够" not in res[0]:
            bad.append(f"评分表 {c[0]}：资源分低，资源格要写\"资源不够\"和缺什么（{r['resource_gap']}）")
        elif r.get("confidence") == "低" and r["verdict"] in ("本季测试", "下季候选") and "把握低" not in verdict[0]:
            bad.append(f"评分表 {c[0]}：证据把握低，结论格要写\"把握低\"")
    for role in ("growth",) if new else ("growth", "brand"):
        top = sorted((r for r in want if r.get("role") == role and (r.get("verdict") != "传统渠道参考" if new else r.get("gate") == "pass")),
                     key=lambda r: int(r["rank"] or 999))[:2]
        if len(top) == 2 and round(float(top[0]["total"]) - float(top[1]["total"]), 1) < CLOSE and "两者接近" not in body:
            bad.append(f"{top[0]['channel']} 和 {top[1]['channel']} 分差小于 {CLOSE}，正文要写\"两者接近，取……是因为……\"")
    return bad


def main(biz, agency=None):
    d = ROOT / "businesses" / biz / "workflows" / "05_channels"
    body = client_body((d / "feasibility_report.md").read_text(encoding="utf-8"))
    bad = problems(body, d / "channel_feasibility.csv")
    for p in bad:
        print("  - " + p)
    if bad:
        print("RESULT FAIL：不导出")
        return 1
    prof = gp.profile(biz)
    # 占位品牌（fact_status 不是 confirmed）不印客户名（业主 2026-12-13，同 build_proposal #49）
    brand = "" if prof.status("brand") not in ("", "confirmed") else render_brand.values(prof)["brand"]
    lines = body.splitlines()
    title = re.sub(r"^#\s+", "", next((l for l in lines if l.startswith("# ")), f"{brand} 渠道可行性"))
    vals = {"lang": "zh-CN", "title": title, "client": brand,
            "agency": render_brand.values(gp.profile(agency))["brand"] if agency and "--agency-brand" in sys.argv else "",  # 业主 2026-12-13：暂不印代理名
            "date": datetime.date.today().isoformat(), "kicker": "数字营销渠道可行性研究", "draft": "草稿，待确认",
            "prepared_label": "编制", "date_label": "日期",
            "body": md_mini.convert("\n".join(l for l in lines if not l.startswith("# ")), "待确认")}
    t = md_mini.fill_report(PROP / "report_template.html", vals)  # 不带 --agency 时封面不出空的"编制"
    out = d / "export" / "feasibility_report.zh.html"
    out.parent.mkdir(exist_ok=True)
    out.write_text(t, encoding="utf-8", newline="\n")
    print(f"已出 {out.relative_to(ROOT)}\nRESULT PASS")
    return 0


def selftest():
    """评分表新列顺序（三项 / 总分 / 结论 / 资源参考）、资源不够、旧版 csv 只提示。"""
    import tempfile
    cols = ["channel", "role", "gate", "relevance", "compete", "reach", "resources", "resource_gap", "total", "rank", "verdict", "confidence"]
    rows = [["A", "growth", "pass", "9", "9", "9", "2.0", "缺人手：没人出镜", "27.0", "1", "本季测试", "高"],
            ["B", "growth", "pass", "5", "5", "5", "9.0", "", "15.0", "2", "下季候选", "高"],
            ["C", "growth", "fail", "", "", "", "", "", "", "", "不做", ""]]
    head = "{.score}\n| 渠道 | 相关度 | 竞争能力 | 潜在触达 | 总分（满分 30） | 结论 | 资源匹配（参考） |\n|---|---|---|---|---|---|---|\n"
    ok = head + "| A | 9 | 9 | 9 | 27.0 | 本季测试 | 2.0 资源不够：缺人手 |\n| B | 5 | 5 | 5 | 15.0 | 下季候选 | 9.0 |\n| C | — | — | — | — | 不做 | — |\n"
    with tempfile.TemporaryDirectory() as t:
        card = Path(t) / "c.csv"
        def write(cs, rs):
            with open(card, "w", encoding="utf-8", newline="") as f:
                csv.writer(f).writerows([cs] + rs)
        write(cols, rows)
        assert problems(ok, card) == [], problems(ok, card)
        assert any("资源不够" in x for x in problems(ok.replace("2.0 资源不够：缺人手", "2.0"), card))
        assert any("资源参考列" in x for x in problems(ok.replace("| 9.0 |", "| 10 |"), card))
        assert problems(ok.replace("| 27.0 | 本季测试 | 2.0 资源不够：缺人手 |", "| 2.0 | 27.0 | 本季测试 |"), card)
        # 旧版（没有 resource_gap，总分四项 /40，资源在总分前）：只提示，按旧列比对
        i = cols.index("resource_gap")
        old = [r[:i] + r[i + 1:] for r in rows]
        old[0][7], old[1][7] = "29.0", "24.0"
        write(cols[:i] + cols[i + 1:], old)
        old_md = head + "| A | 9 | 9 | 9 | 2.0 | 29.0 | 本季测试 |\n| B | 5 | 5 | 5 | 9.0 | 24.0 | 下季候选 |\n| C | — | — | — | — | — | 不做 |\n"
        assert problems(old_md, card) == [], problems(old_md, card)
        # 2026-12-24 版：品牌另评（买家每周在 / 进得去 / 结论），增长照三项；增长第一、第二名分差小要写"两者接近"
        cols3 = ["channel", "role", "relevance", "compete", "reach", "resources", "resource_gap", "fit", "access", "total", "rank", "verdict", "confidence"]
        write(cols3, [["A", "growth", "9", "9", "9", "2.0", "缺人手：没人出镜", "", "", "27.0", "1", "本季测试", "高"],
                      ["B", "growth", "5", "5", "5", "9.0", "", "", "", "15.0", "2", "不做", "高"],
                      ["P", "brand", "", "", "", "", "", "是", "是", "", "1", "本季测试", "低"],
                      ["Q", "brand", "", "", "", "", "", "否", "不清楚", "", "", "不做", "高"]])
        new_md = (head + "| A | 9 | 9 | 9 | 27.0 | 本季测试 | 2.0 资源不够：缺人手 |\n| B | 5 | 5 | 5 | 15.0 | 不做 | 9.0 |\n\n"
                  "{.score}\n| 渠道 | 买家每周在 | 进得去 | 结论 |\n|---|---|---|---|\n| P | 是 | 是 | 本季测试（把握低） |\n| Q | 否 | 不清楚 | 不做 |\n")
        assert problems(new_md, card) == [], problems(new_md, card)
        assert any("把握低" in x for x in problems(new_md.replace("本季测试（把握低）", "本季测试"), card))
        assert problems(new_md.replace("| Q | 否 |", "| Q | 是 |"), card)
        write(cols3, [["A", "growth", "9", "9", "9", "9.0", "", "", "", "27.0", "1", "本季测试", "高"],
                      ["B", "growth", "9", "9", "8.5", "9.0", "", "", "", "26.5", "2", "本季测试", "高"]])
        two = head + "| A | 9 | 9 | 9 | 27.0 | 本季测试 | 9.0 |\n| B | 9 | 9 | 8.5 | 26.5 | 本季测试 | 9.0 |\n"
        assert any("两者接近" in x for x in problems(two, card)) and not problems(two + "\n两者接近，取 A 是因为……\n", card)
    print("selftest ok: build_report")


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["--selftest"]:
        sys.exit(selftest())
    if not a or a[0].startswith("-"):
        sys.exit(__doc__)
    sys.exit(main(a[0], a[a.index("--agency") + 1] if "--agency" in a else None))
