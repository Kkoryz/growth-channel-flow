"""growth-intake：画像 → 课程四象限 → 渠道取向（确定性部分）。

四象限来自 CXL plan-validate-and-scale-your-ppc-campaigns 第 06–11 课：
BL = B2B Lead Gen，BE = B2B Ecom，CL = B2C Lead Gen，CE = B2C Ecom。

用法（在 growth_ops 根目录）：
  python .claude/skills/growth-intake/tools/intake.py <intake.md> [--write]
  python .claude/skills/growth-intake/tools/intake.py selftest

intake.md 要有：
  - front matter `business_model: BL`（多个画像写多个，按画像顺序去重，例 `BL CL`）；
    可选 `buyer_language: 中文`（中文 / 中英开头才加 models.yaml 的 chinese 节）。
  - "## 画像" 下每个画像一个 "### 画像 N：名字"，下面一张表 | 项 | 内容 | 依据 |：
    models.yaml persona_fields 每项一行，另加两行判定问题（questions.who.ask、questions.conversion.ask），
    who 的内容以"企业"或"个人"开头，conversion 的内容以"线索"或"在线成交"开头。依据不能空。
  - 一对标记 <!-- channels:start --> / <!-- channels:end -->：--write 生成中间的渠道取向表。
检查（不过退出码 1；created 早于 2026-12-23 的旧文件缺新加 7 项只提示）：画像项齐全、依据不空、替代方案含"自己做""什么都不做"、两问答案合法；行业推演模式要有 ## 变体 表（触发、频繁、强烈、人群大小、选为画像五列，选为画像"是"的行数 = 画像数；created 在 2026-12-24 及以后的，频繁、强烈要是 1.0–10.0 一位小数）；business_model 等于各画像象限；渠道取向表和生成的一致。
"""
import re
import sys
import tempfile
from pathlib import Path

import yaml

SKILL = Path(__file__).resolve().parents[1]
RUBRIC = SKILL.parent / "growth-feasibility" / "rubric.yaml"
M = yaml.safe_load(open(SKILL / "models.yaml", encoding="utf-8"))
START, END = "<!-- channels:start -->", "<!-- channels:end -->"
SOURCES = ("行业推演", "资料拼", "买家原话回填", "客服销售访谈")   # 画像材料来源：行业推演 = N00 只给行业名，其余见 N08
MUST_ALT = ("自己做", "什么都不做")   # 替代方案至少含这两类（N01，unique-positioning-agencies/07 页面）
QUAD = {("企业", "线索"): "BL", ("企业", "在线成交"): "BE", ("个人", "线索"): "CL", ("个人", "在线成交"): "CE"}


def personas(text):
    sec = re.search(r"^## 画像\s*$(.*?)(?=^## |\Z)", text, re.M | re.S)
    out = []
    for m in re.finditer(r"^### (.+?)\s*$(.*?)(?=^### |\Z)", sec.group(1) if sec else "", re.M | re.S):
        rows = {}
        for l in m.group(2).splitlines():
            c = [x.strip() for x in l.strip().strip("|").split("|")]
            if l.startswith("|") and len(c) == 3 and c[0] != "项" and not set(c[0]) <= set("-: "):
                rows[c[0]] = {"内容": c[1], "依据": c[2]}
        out.append((m.group(1), rows))
    return out


NEW_FIELDS = ("要办的事", "需求层受众", "认知阶段", "谁拍板", "替代方案", "转化分量", "去处种子")   # 2026-12-23 加的项
NEW_FROM = "2026-12-23"   # 之前建的 intake.md 缺新项只提示、不判失败（向后兼容，重跑时补）
VAR_COLS = ("触发", "频繁", "强烈", "选为画像")   # N00b 变体表必须有的列
SCORE_FROM = "2026-12-24"   # 之后：频繁、强烈是 1.0–10.0 一位小数，要有"人群大小"列（之前的文件只提示）
SCORE = re.compile(r"^(10\.0|[1-9]\.\d)\b")


def variants(text):
    """## 变体 下第一张表：返回 (列名, 行列表)；没有这一节返回 None。"""
    sec = re.search(r"^## 变体\s*$(.*?)(?=^## |\Z)", text, re.M | re.S)
    if not sec:
        return None
    m = re.search(r"((?:^\|.*\n?)+)", sec.group(1), re.M)   # 只取第一张连续的表
    rows = [[x.strip() for x in l.strip().strip("|").split("|")] for l in (m.group(1).splitlines() if m else [])]
    rows = [r for r in rows if not set("".join(r)) <= set("-: ")]
    return (rows[0], rows[1:]) if rows else ([], [])


def fm(text, key):
    m = re.search(rf"^{key}:\s*(.+)$", text, re.M)
    return m.group(1).split("#")[0].strip() if m else ""


def quadrant(rows):
    who = rows.get(M["questions"]["who"]["ask"], {}).get("内容", "")
    conv = rows.get(M["questions"]["conversion"]["ask"], {}).get("内容", "")
    w = next((k for k in ("企业", "个人") if who.startswith(k)), None)
    c = next((k for k in ("在线成交", "线索") if conv.startswith(k)), None)
    return QUAD.get((w, c))


def channel_block(quads, chinese):
    names = {k: c["name"] for k, c in yaml.safe_load(open(RUBRIC, encoding="utf-8"))["channels"].items()}
    verify = M.get("verify") or {}
    out = []
    for q in quads:
        spec, ch = M["quadrants"][q], (M.get("channels") or {}).get(q) or {}
        focus, skip = dict(ch.get("focus") or {}), dict(ch.get("skip") or {})
        if chinese and M.get("chinese"):
            focus.update(M["chinese"].get("focus") or {})
        out += [f"### {q}：{spec['name']}（课程案例：{spec['case']}）", "",
                "| 取向 | 渠道 | 课程理由 | 怎么验证 |", "|---|---|---|---|"]
        out += [f"| 重点评 | {names[k]} | {v} | {verify.get(k, '—')} |" for k, v in focus.items()]
        out += [f"| 不做 | {names[k]} | {v} | — |" for k, v in skip.items()]
        out += ["", "其余渠道课程没有给这个象限的取向，第 10 步照常评。", ""]
    return "\n".join(out).rstrip()


def check(path, write=False):
    p = Path(path)
    text = p.read_text(encoding="utf-8")
    bad, quads = [], []
    legacy = fm(text, "created")[:10] < NEW_FROM
    ps = personas(text)
    if not ps:
        bad.append("## 画像 下没有 ### 画像")
    need = list(M["persona_fields"]) + [M["questions"]["who"]["ask"], M["questions"]["conversion"]["ask"]]
    for name, rows in ps:
        for f in need:
            if legacy and f in NEW_FIELDS and f not in rows:
                print(f"  提示：{name} 缺 {f}（{NEW_FROM} 前建的文件，重跑时补）")
            elif f not in rows:
                bad.append(f"{name}：缺 {f}")
            elif rows[f]["依据"] in ("", "—", "-"):
                bad.append(f"{name}：{f} 依据是空的")
        alt = rows.get("替代方案", {}).get("内容", "")
        if "替代方案" in rows and not all(k in alt for k in MUST_ALT):
            bad.append(f"{name}：替代方案要含 {'、'.join(MUST_ALT)}")
        q = quadrant(rows)
        if not q:
            bad.append(f"{name}：两问的内容要以 企业/个人、线索/在线成交 开头")
        elif q not in quads:
            quads.append(q)
    if fm(text, "persona_source") not in SOURCES:
        bad.append(f"persona_source 要是 {' / '.join(SOURCES)} 之一（SKILL.md N08）")
    if fm(text, "persona_source") == "行业推演":
        v = variants(text)
        if v is None:
            bad.append("行业推演模式要有 ## 变体 表（SKILL.md N00b）")
        else:
            head, vr = v
            miss = [c for c in VAR_COLS if not any(c in h for h in head)]
            if miss or not vr:
                bad.append(f"## 变体 表缺列 {'、'.join(miss)} 或没有行")
            else:
                k = next(i for i, h in enumerate(head) if "选为画像" in h)
                n = sum(1 for r in vr if len(r) > k and r[k].startswith("是"))
                if n != len(ps):
                    bad.append(f"## 变体 里选为画像的有 {n} 行，画像有 {len(ps)} 个，要相等")
                t_col = next((i for i, h in enumerate(head) if "买家类型" in h), None)
                if not legacy and t_col is not None:
                    per = {}
                    for r in vr:
                        if len(r) > max(k, t_col):
                            per.setdefault(r[t_col][:1] or r[t_col], []).append(r[k].startswith("是"))
                    for typ, xs in per.items():
                        if not 1 <= sum(xs) <= 3:
                            bad.append(f"## 变体 买家类型 {typ} 选为画像的有 {sum(xs)} 行，要 1–3 行")
                cols = [next((i for i, h in enumerate(head) if c in h), None) for c in ("频繁", "强烈", "人群大小")]
                old = fm(text, "created")[:10] < SCORE_FROM
                msgs = []
                if cols[2] is None:
                    msgs.append('## 变体 缺"人群大小"列（SKILL.md N00b ③）')
                for r in vr:
                    for i, c in zip(cols[:2], ("频繁", "强烈")):
                        if i is not None and len(r) > i and not SCORE.match(r[i]):
                            msgs.append(f"## 变体 {r[1][:12] if len(r) > 1 else ''} 的{c}要写 1.0–10.0 一位小数，现在是 {r[i][:10]}")
                    if cols[2] is not None and len(r) > cols[2] and not r[cols[2]].strip():
                        msgs.append(f"## 变体 {r[1][:12] if len(r) > 1 else ''} 的人群大小没写")
                for x in msgs[:6]:
                    if old:
                        print(f"  提示：{x}（{SCORE_FROM} 前建的文件，重跑时补）")
                    else:
                        bad.append(x)
        if not legacy and not re.search(r"^## 细分属性\s*$", text, re.M):
            bad.append("行业推演模式要有 ## 细分属性（12 个属性的文字列表，SKILL.md N00b ①）")
    dec = re.findall(r"\b(BL|BE|CL|CE)\b", fm(text, "business_model"))
    if not bad and dec != quads:
        bad.append(f"business_model 写的是 {' '.join(dec) or '空'}，画像算出来是 {' '.join(quads)}")
    if bad:
        return bad, quads
    block = f"{START}\n{channel_block(quads, fm(text, 'buyer_language').startswith(('中文', '中英')))}\n{END}"
    cur = re.search(re.escape(START) + r".*?" + re.escape(END), text, re.S)
    if not cur:
        return [f"缺 {START} … {END} 标记"], quads
    if write:
        p.write_text(text.replace(cur.group(0), block), encoding="utf-8", newline="")
    elif cur.group(0).replace("\r\n", "\n") != block:
        return ["渠道取向表和 models.yaml 生成的不一致：加 --write 重新生成"], quads
    return [], quads


def selftest():
    def persona(n, who, conv):
        rows = "\n".join(f"| {f} | {'自己做；什么都不做' if f == '替代方案' else 'x'} | 判断：x |" for f in M["persona_fields"])
        rows += f"\n| {M['questions']['who']['ask']} | {who} | 判断：x |\n| {M['questions']['conversion']['ask']} | {conv} | 判断：x |"
        return f"### 画像 {n}：p{n}\n\n| 项 | 内容 | 依据 |\n|---|---|---|\n{rows}\n"
    doc = (f"---\nbusiness_model: BL CL\npersona_source: 资料拼\nbuyer_language: 英文\n---\n\n## 画像\n\n{persona(1, '企业：x', '线索：x')}\n"
           f"{persona(2, '个人：x', '线索：x')}\n{persona(3, '企业：y', '线索：y')}\n## 渠道取向\n\n{START}\n{END}\n")
    with tempfile.TemporaryDirectory() as td:
        f = Path(td) / "i.md"
        f.write_text(doc, encoding="utf-8")
        assert check(f, write=True)[0] == [], check(f)
        t = f.read_text(encoding="utf-8")
        assert "### BL：" in t and "### CL：" in t and "### BE" not in t and check(f)[0] == [], t
        f.write_text(doc.replace("business_model: BL CL", "business_model: BL"), encoding="utf-8")
        assert "画像算出来是 BL CL" in check(f)[0][0]
        f.write_text(doc.replace("| 个人：x |", "| 消费者 |"), encoding="utf-8")
        assert "两问" in check(f)[0][0]
        f.write_text(doc.replace("| 自己做；什么都不做 |", "| 找同行 |", 1), encoding="utf-8")
        assert "替代方案要含" in check(f)[0][0]
        f.write_text(doc.replace("persona_source: 资料拼", "persona_source: 行业推演"), encoding="utf-8")
        assert "## 变体" in check(f)[0][0]
        vt = ("## 变体\n\n| 买家类型 | 变体 | 触发（一句） | 频繁 | 强烈 | 人群大小（参考） | 选为画像 |\n|---|---|---|---|---|---|---|\n"
              + "".join(f"| t | v{i} | x | 6.5 | 8.0 | 约 300 家 | {s} |\n" for i, s in enumerate(["是", "是", "是", "否：频繁低"])))
        f.write_text(doc.replace("persona_source: 资料拼", "persona_source: 行业推演").replace("\n## 画像\n", "\n" + vt + "\n## 画像\n", 1), encoding="utf-8")
        assert check(f, write=True)[0] == [], check(f)
        f.write_text(doc.replace("persona_source: 资料拼", "persona_source: 行业推演").replace("\n## 画像\n", "\n" + vt.replace("否：频繁低", "是") + "\n## 画像\n", 1), encoding="utf-8")
        assert "要相等" in check(f)[0][0]
        f.write_text(doc.replace("persona_source: 资料拼", "created: 2026-12-24\npersona_source: 行业推演").replace("\n## 画像\n", "\n" + vt.replace("| 8.0 |", "| 高 |", 1) + "\n## 画像\n", 1), encoding="utf-8")
        assert any("1.0–10.0" in x for x in check(f, write=True)[0]), check(f)
        f.write_text(doc.replace("persona_source: 资料拼", "created: 2026-12-24\npersona_source: 行业推演").replace("\n## 画像\n", "\n" + vt.replace(" 人群大小（参考） |", " 规模 |") + "\n## 画像\n", 1), encoding="utf-8")
        assert any("人群大小" in x for x in check(f, write=True)[0]), check(f)
    print("selftest ok")


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a:
        sys.exit(__doc__)
    if a[0] == "selftest":
        selftest()
        sys.exit(0)
    bad, quads = check(a[0], "--write" in a)
    print(f"象限：{' '.join(quads)}")
    for b in bad:
        print("  - " + b)
    print("RESULT " + ("FAIL" if bad else "PASS"))
    sys.exit(1 if bad else 0)
