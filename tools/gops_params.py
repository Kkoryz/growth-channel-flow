"""growth_ops shared readers: profile keys, fact table, name regex, paired-version tags.

profile.md layout is fixed by .claude/skills/growth-chain/profile_template.md:
  - every table whose first header cell is `key` is a key table; rows become profile keys;
  - `值` column is the value; text inside backticks in the value are verbatim items (scripts read these);
  - `fact_status` column: confirmed / provisional / assumption (missing column = confirmed).
Downstream skills and scripts read profile by key name, never by section number or P id.

CLI:
  python tools/gops_params.py keys <biz>      print all keys as JSON
  python tools/gops_params.py check <biz>     list missing required keys (exit 1 if any) + warnings;
                                              also checks the optional market-rule keys (markets.primary etc., see market_rules())
  python tools/gops_params.py hash <biz>      value hash (facts section values + fact_status, red-line section text,
                                              plus the market-rule keys and chain.mode only when the profile has them);
                                              write it as `h=<hash>` on the profile's changes[] line when bumping version
  python tools/gops_params.py --selftest
"""
import csv
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# keys every profile must have (see profile_template.md)
REQUIRED = [
    "brand", "what", "customer", "services", "pricing_rule", "lead_magnet", "lead_magnet_ask",
    "allowed_third_party_proof", "never_say_facts", "contact_channels", "spokesperson",
    "markets.countries", "markets.reference", "markets.segments", "markets.decision_maker",
    "channels.order_source", "roles.approver", "roles.driver",
    "search_seeds.brand", "search_seeds.category", "search_seeds.customer",
    "copy.price_phrases", "copy.banned_names", "copy.fact_keywords", "copy.report_title",
]
FACT_STATUS = {"confirmed", "provisional", "assumption"}
# optional market-rule keys (owner 2026-12-13: research market set by business type). No markets.primary = legacy:
# skills keep reading markets.countries / markets.reference unchanged, and the value hash stays as before.
MARKET_RULE_KEYS = ["markets.primary", "markets.supplementary", "markets.supplementary_scope", "markets.primary_only"]
WHITELIST = ("emotions", "decision_process", "question_wording")  # what supplementary-market evidence may support
PRIMARY_ONLY = ("pricing", "terms_regulation", "search_volume", "competitors_listings", "channels")  # never borrowed
# optional chain mode (Fable review 1213, section 5: proposal tier). No chain.mode = full chain, hash unchanged.
# `proposal` = 方案档: before the proposal run steps 0-7, 10, 13 (topic sheet), 14 (quick), 17; see CLAUDE.md section 1.
# `audit` = 审计档 (owner 2026-12-15): run steps 0, 1, 3, 4, 5, 10, 14 (quick), then growth-audit; see CLAUDE.md section 1.4.
CHAIN_MODE_KEY = "chain.mode"
CHAIN_MODES = ("full", "proposal", "audit")
MARKET_CODE = re.compile(r"^[A-Z]{2}(-[A-Z0-9]{1,3})?$")  # ISO 3166 country, optional province/state: CA, CA-ON, US
# fact table (01_facts.csv) statuses -- the one place check_weekly / check_landing / check_facts read them from
CITABLE = {"profile", "public", "conflict_profile_wins", "owner_confirmed"}  # cite freely
PROVISIONAL = {"profile_provisional"}  # cite only with * (owner must confirm before publish)
UNCONFIRMED = {"assumption", "empty"}  # weekly drafts: never; landing / GEO pages: only with * or on a parked line
DEAD = {"superseded"}                   # never cite
NEEDS_STAR = PROVISIONAL | UNCONFIRMED
FACTS_STATUSES = CITABLE | NEEDS_STAR | DEAD
# [F01] / [F01 F02] fact tags (a bare F01 in prose is not a fact citation); group 2 = a * right after the tag
FACT_REF = re.compile(r"\[(F\d+(?:[\s,，、]+F\d+)*)\](\*?)")

# outward-copy red lines shared by check_weekly / check_landing / brand_check (and build_proposal via check_weekly).
# Boundaries are (?<!\w)/(?!\w), not \b: "#1" starts with a non-word char, so \b#1\b never matched.
# "#1:" (a numbered series, "Ask Before You Sign, #1: ...") is not a superlative.
CURRENCY = re.compile(r"US\$|[$€£¥]\s?\d|\b(?:USD|CAD|EUR|GBP|AUD)\b|\b(?:\d[\d,.]*|hundred|thousand|million)\s?(?:dollars?|bucks)\b", re.I)
PCT = re.compile(r"\d+(?:\.\d+)?\s?(?:%|percent\b|per cent\b)", re.I)
MONEY = re.compile(CURRENCY.pattern + "|" + PCT.pattern, re.I)
BANNED_CORE = [r"best", r"#1(?!\s*:)", r"number one", r"the only", r"leading", r"guarantee[ds]?", r"never again", r"boost",
               r"24/7", r"round the clock", r"limited time", r"spots? left", r"hurry", r"trusted by", r"years of experience"]


def bounded(alts):
    """Regex alternatives -> one pattern string matched as whole words, safe for alternatives that start or end with # / % etc."""
    return r"(?<!\w)(?:" + "|".join(alts) + r")(?!\w)"


def fact_refs(text):
    """Fact ids cited as [Fxx] tags (multi-id tags like [F01 F02] included), in order."""
    return [f for m in FACT_REF.finditer(text) for f in re.findall(r"F\d+", m.group(1))]


def _uncomment(s):
    """Cut a ' #' comment, but only outside double quotes ('slug/01 "we are #1"' keeps its quote).
    Single quotes are not tracked: apostrophes (owner's) are far more common than single-quoted values."""
    q = None
    for i, ch in enumerate(s):
        if q:
            q = None if ch == q else q
        elif ch in "\"“":
            q = "”" if ch == "“" else ch
        elif ch == "#" and i and s[i - 1] in " \t":
            return s[:i].strip()
    return s.strip()


def front_matter(path):
    """Minimal YAML front matter: key: value, key: [a, b], key: followed by '- item' lines."""
    lines = Path(path).read_text(encoding="utf-8").splitlines()
    if not lines or lines[0].strip() != "---":
        return {}
    fm, key = {}, None
    for line in lines[1:]:
        if line.strip() == "---":
            break
        item = re.match(r"\s+-\s+(.*)", line)
        if item and key:
            fm.setdefault(key, []).append(_uncomment(item.group(1)))
            continue
        kv = re.match(r"(\w+):\s*(.*)", line)
        if kv:
            key, val = kv.group(1), _uncomment(kv.group(2))
            if val.startswith("["):
                val = [v.strip().strip("'\"") for v in val.strip("[]").split(",") if v.strip()]
            fm[key] = val if val != "" else []
    return fm


def profile_path(biz_or_path):
    p = Path(biz_or_path)
    if p.suffix == ".md" and p.exists():
        return p
    return ROOT / "businesses" / str(biz_or_path) / "profile.md"


def _cells(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


class Profile:
    def __init__(self, path):
        self.path = Path(path)
        text = self.path.read_text(encoding="utf-8")
        self.fm = front_matter(self.path)
        self.keys, self.tables, self.sections = {}, [], {}
        section, header = "", None
        lines = text.split("\n---\n", 1)[-1].splitlines() if text.startswith("---") else text.splitlines()
        for i, line in enumerate(lines):
            if line.startswith("## "):
                section, header = re.sub(r"^##\s+(\d+\.\s*)?", "", line).split("（")[0].strip(), None
                self.sections[section] = ""
                continue
            if section:
                self.sections[section] += line + "\n"
            if not line.startswith("|"):
                header = None
                continue
            cells = _cells(line)
            if header is None:
                nxt = lines[i + 1] if i + 1 < len(lines) else ""
                if re.match(r"^\|[\s:|-]+\|?\s*$", nxt):
                    header = cells
                    self.tables.append({"section": section, "header": cells, "rows": []})
                continue
            if re.match(r"^[\s:-]+$", "".join(cells)):
                continue
            row = dict(zip(header, cells))
            self.tables[-1]["rows"].append(row)
            if header[0] == "key" and row.get("key"):
                k = row["key"].strip("` ")
                val = row.get("值", "")
                self.keys[k] = {
                    "id": row.get("id", ""), "label": row.get("事实") or row.get("项", ""), "value": val,
                    "status": (row.get("fact_status") or "confirmed").strip("` ") or "confirmed",
                    "items": re.findall(r"`([^`]+)`", val), "section": section,
                }

    def get(self, key, default=""):
        return self.keys.get(key, {}).get("value", default)

    def items(self, key):
        return list(self.keys.get(key, {}).get("items", []))

    def status(self, key):
        return self.keys.get(key, {}).get("status", "")

    def table(self, section):
        """First non-key table in a section (e.g. the channel order table)."""
        return next((t["rows"] for t in self.tables if t["section"] == section and t["header"][0] != "key"), [])

    def value_hash(self):
        """Hash of what format-only changes must not touch: facts-section key/value/status + red-line section text.
        Keys added elsewhere (copy.*, search_seeds.*) are not included. The market-rule keys (MARKET_RULE_KEYS) are
        added only when the profile has at least one of them, so profiles without them keep their old hash."""
        facts = sorted((k, v["value"], v["status"]) for k, v in self.keys.items() if v["section"].startswith("事实"))
        red = next((t for n, t in self.sections.items() if n.startswith("红线")), "")
        red = "\n".join(l.strip() for l in red.splitlines() if l.strip())
        mk = sorted((k, v["value"]) for k, v in self.keys.items() if k in MARKET_RULE_KEYS)
        payload = [facts, red] + ([mk] if mk else [])
        if CHAIN_MODE_KEY in self.keys:  # same rule as the market keys: only when present
            payload.append([CHAIN_MODE_KEY, self.get(CHAIN_MODE_KEY)])
        return hashlib.sha1(json.dumps(payload, ensure_ascii=False).encode("utf-8")).hexdigest()[:8]

    def market_problems(self):
        """(errors, warnings) for the optional market-rule keys; checked only when markets.primary is set."""
        errs, warns = [], []
        have = [k for k in MARKET_RULE_KEYS if k in self.keys]
        prim = self.items("markets.primary")
        if not prim:
            if have:
                errs.append(f"写了 {' '.join(have)} 但没写 markets.primary（反引号代码）：没有主市场时这些键不生效")
            return errs, warns
        sup_raw = self.items("markets.supplementary")
        for k, codes in (("markets.primary", prim), ("markets.supplementary", sup_raw)):
            for c in codes:
                if not MARKET_CODE.match(c) and not (k == "markets.supplementary" and c == "无"):
                    errs.append(f"{k} 的 `{c}` 不是市场代码（写 `CA`、`CA-ON`、`US` 这样的 ISO 代码）")
        sup = [c for c in sup_raw if c != "无"]
        overlap = {c.split("-")[0] for c in prim} & {c.split("-")[0] for c in sup}
        if overlap:
            errs.append(f"markets.supplementary 和 markets.primary 的国家重叠：{' '.join(sorted(overlap))}")
        scope = self.items("markets.supplementary_scope")
        only = self.items("markets.primary_only")
        for c in scope:
            if c in PRIMARY_ONLY:
                errs.append(f"markets.supplementary_scope 写了 `{c}`：{'、'.join(PRIMARY_ONLY)} 这五类不能借")
            elif c not in WHITELIST:
                errs.append(f"markets.supplementary_scope 的 `{c}` 不在词表（{' '.join(WHITELIST)}）")
        for c in only:
            if c not in WHITELIST + PRIMARY_ONLY:
                errs.append(f"markets.primary_only 的 `{c}` 不在词表（{' '.join(WHITELIST + PRIMARY_ONLY)}）")
        if only:
            lack = [c for c in PRIMARY_ONLY if c not in only]
            if lack:
                errs.append(f"markets.primary_only 少写了 {' '.join(lack)}：只能加严，不能少写默认五类")
        both = sorted(set(scope) & set(only))
        if both:
            errs.append(f"markets.supplementary_scope 和 markets.primary_only 重叠：{' '.join(both)}")
        if scope and not sup:
            warns.append("写了 markets.supplementary_scope 但没有补充市场（markets.supplementary 没写或写 `无`）：scope 不生效")
        if sup and "markets.supplementary_scope" not in self.keys:
            warns.append(f"写了 markets.supplementary 但没写 markets.supplementary_scope：默认三类（{' '.join(WHITELIST)}）")
        ref = self.get("markets.reference").strip()
        if ref and "见 markets.primary" not in ref:
            warns.append("提示：设了 markets.primary 以后各 skill 不再读 markets.reference，可改成'见 markets.primary'，免得两处说法打架")
        return errs, warns

    def mode_problems(self):
        """errors for the optional chain.mode key: when written it must hold exactly one of CHAIN_MODES in backticks."""
        if CHAIN_MODE_KEY not in self.keys:
            return []
        it = self.items(CHAIN_MODE_KEY)
        if len(it) != 1 or it[0] not in CHAIN_MODES:
            return [f"{CHAIN_MODE_KEY} 要在反引号里写一个值：{' / '.join(f'`{m}`' for m in CHAIN_MODES)}（不写这个键 = full）"]
        return []

    def warnings(self):
        out = list(self.market_problems()[1])
        for k in ("copy.fact_keywords", "copy.price_phrases"):
            if k in self.keys and not self.items(k):
                out.append(f"{k} 为空（{self.get(k) or '无'}）：对应检查会跳过，确认真没有再留空")
        rec = [c for c in parse_changes(self.fm.get("changes")) if c[2]]
        if rec and rec[-1][0] == _vnum(self.fm.get("version")) and rec[-1][2] != self.value_hash():
            out.append(f"事实、红线、市场规则键或 chain.mode 的值改了（hash {self.value_hash()} ≠ changes 记的 {rec[-1][2]}），要升版并写范围")
        for prev, cur in zip(rec, rec[1:]):
            if cur[1] == ["format"] and prev[2] != cur[2]:
                out.append(f"v{cur[0]} 记 format，但事实或红线的值和 v{prev[0]} 不同；改成实际范围（搬家用 moved）")
        return out

    def missing(self):
        miss = [k for k in REQUIRED if k not in self.keys]
        bad = [f"{k}: fact_status={v['status']}" for k, v in self.keys.items() if v["status"] not in FACT_STATUS]
        return miss, bad


def _vnum(v):
    m = re.search(r"\d+", str(v or ""))
    return int(m.group()) if m else None


def parse_changes(changes):
    """front matter changes[] lines "v7 copy,brand h=1a2b3c4d" -> [(7, ["copy", "brand"], "1a2b3c4d" or None)]."""
    out = []
    for c in changes if isinstance(changes, list) else []:
        toks = str(c).split()
        if not toks:
            continue
        h = next((t[2:] for t in toks[1:] if t.startswith("h=")), None)
        scopes = [x.strip() for t in toks[1:] if not t.startswith("h=") for x in t.split(",") if x.strip()]
        out.append((_vnum(toks[0]), scopes, h))
    return out


def profile(biz_or_path):
    return Profile(profile_path(biz_or_path))


def market_rules(biz_or_path):
    """Research-market rules for skills and checks. No markets.primary -> {"mode": "legacy"}: skills keep reading
    markets.countries / markets.reference unchanged. Otherwise "explicit" with defaults filled in:
    supplementary none, scope = WHITELIST when there is a supplementary market, primary_only = PRIMARY_ONLY,
    search_country = country part of the first primary code, lower case (`CA-ON` -> "ca")."""
    p = profile(biz_or_path)
    prim = p.items("markets.primary")
    if not prim:
        return {"mode": "legacy"}
    sup = [x for x in p.items("markets.supplementary") if x != "无"]
    scope = p.items("markets.supplementary_scope") or (list(WHITELIST) if sup else [])
    only = p.items("markets.primary_only") or list(PRIMARY_ONLY)
    return {"mode": "explicit", "primary": prim, "supplementary": sup, "scope": scope if sup else [],
            "primary_only": only, "search_country": prim[0].split("-")[0].lower()}


def chain_mode(biz_or_path):
    """'proposal' (方案档), 'audit' (审计档) or 'full' (default, also when chain.mode is missing or invalid)."""
    it = profile(biz_or_path).items(CHAIN_MODE_KEY)
    return it[0] if len(it) == 1 and it[0] in CHAIN_MODES else "full"


def check_defaults(biz_or_path):
    """Defaults for the deterministic check scripts, all read from profile copy.* keys."""
    p = profile(biz_or_path)
    pairs = {}
    for it in p.items("copy.pending_pairs"):  # `name: A B`
        name, _, vs = it.partition(":")
        if vs.split():
            pairs[name.strip()] = vs.split()
    return {
        "brand": p.items("brand") or [p.get("brand")],
        "price_phrases": p.items("copy.price_phrases"),
        "allow": p.items("copy.allow"),
        "banned_names": p.items("copy.banned_names"),
        "fact_keywords": p.items("copy.fact_keywords"),
        "banned_claims": p.items("copy.banned_claims"),
        "closer": (p.items("copy.closer") or [""])[0],
        "report_title": (p.items("copy.report_title") or [""])[0],
        "pending_pairs": pairs,
        "service_words": p.items("search_seeds.service_words"),
        "scale_units": p.items("copy.scale_units"),
        "auto_approve_usd": float(p.items("money.auto_approve_usd")[0]) if p.items("money.auto_approve_usd") else None,
    }


def facts(path):
    """01_facts.csv is append-only: a later row with the same id overrides earlier ones (status change = new row).
    Returns {id: last row}. Statuses: FACTS_STATUSES (profile / public / conflict_profile_wins / owner_confirmed /
    profile_provisional / assumption / empty / superseded). A row whose cell count differs from the header
    (usually an unquoted comma) or whose status is not one of these raises ValueError with the line numbers."""
    with open(path, encoding="utf-8-sig", newline="") as f:
        rows = list(csv.reader(f))
    head, out, bad = rows[0], {}, []
    for n, cells in enumerate(rows[1:], 2):
        if not cells:
            continue
        r = dict(zip(head, cells))
        if len(cells) != len(head):
            bad.append(f"第 {n} 行 {r.get('id', '')} 有 {len(cells)} 列，表头 {len(head)} 列（值里的逗号要加引号）")
        elif r.get("status") not in FACTS_STATUSES:
            bad.append(f"第 {n} 行 {r.get('id', '')} status={r.get('status')!r} 不在 {sorted(FACTS_STATUSES)}")
        else:
            out[r["id"]] = r
    if bad:
        raise ValueError(f"{path}：" + "；".join(bad))
    return out


def facts_or_fail(path):
    """facts() for the check scripts: a broken fact table prints the problem + RESULT FAIL and exits 1."""
    try:
        return facts(path)
    except ValueError as e:
        print(f"事实表坏了：{e}")
        print("RESULT FAIL")
        sys.exit(1)


def word_re(names):
    """Names -> regex with word boundaries ("Dawnmark" does not hit "Dawnmarked"). Empty list -> None."""
    names = [n for n in names if n]
    if not names:
        return None
    return re.compile("|".join(r"(?<![\w'’])" + re.escape(n) + r"(?![\w'’])" for n in names), re.I)


def prefix_re(words):
    """Keyword prefixes -> regex anchored at a word start only ("Canad" hits "Canada", "case stud" hits "case studies")."""
    words = [w for w in words if w]
    if not words:
        return None
    return re.compile("|".join(r"(?<!\w)" + re.escape(w) for w in words), re.I)


def pair_problems(text, pairs):
    """Owner-pending two versions: pairs = {"name": ["FREE", "99"]}; tag format fixed as 【版本 X】.
    Returns (problems, notes): unequal counts are problems; an unregistered version tag is a problem
    (usually the owner chose one and the other version was not deleted)."""
    tags = re.findall(r"【版本 ([^】，,\s]+)", text)
    known = {t for v in (pairs or {}).values() for t in v}
    probs, notes = [], []
    for t in sorted(set(tags) - known):
        probs.append(f"版本标签【版本 {t}】没在 profile copy.pending_pairs 登记（已选定的话删掉另一版和标签）")
    for name, vs in (pairs or {}).items():
        counts = [tags.count(v) for v in vs]
        if any(counts):
            notes.append(f"待业主选 {name}：" + "、".join(f"【版本 {v}】×{c}" for v, c in zip(vs, counts)))
            if len(set(counts)) > 1:
                probs.append(f"{name} 两版不成对：" + "、".join(f"{v}={c}" for v, c in zip(vs, counts)))
    return probs, notes


def selftest():
    import tempfile
    tmp = tempfile.TemporaryDirectory()  # removed when selftest returns
    d = Path(tmp.name)
    (d / "profile.md").write_text(
        "---\nbiz: t\nversion: v2\nchanges:\n  - v2 format\n---\n# t\n\n## 1. 事实\n\n"
        "| key | id | 事实 | 值 | fact_status |\n|---|---|---|---|---|\n"
        "| brand | P01 | 品牌 | `Acme` | confirmed |\n| what | P02 | 是什么 | x | provisional |\n\n"
        "## 5. 渠道\n\n| key | 值 |\n|---|---|\n| channels.order_source | owner |\n\n"
        "| 顺序 | 渠道 | type | 说明 |\n|---|---|---|---|\n| 1 | LinkedIn | community | a |\n\n"
        "## 8. 对外写法\n\n| key | 值 |\n|---|---|\n| copy.price_phrases | `from 10% of revenue` `no set rate` |\n"
        "| copy.pending_pairs | `lead_magnet_price: FREE 99` |\n", encoding="utf-8")
    p = profile(d / "profile.md")
    assert p.fm["changes"] == ["v2 format"], p.fm
    assert p.items("brand") == ["Acme"] and p.status("what") == "provisional"
    assert p.get("channels.order_source") == "owner" and p.table("渠道")[0]["渠道"] == "LinkedIn"
    c = check_defaults(d / "profile.md")
    assert c["price_phrases"] == ["from 10% of revenue", "no set rate"]
    assert c["pending_pairs"] == {"lead_magnet_price": ["FREE", "99"]}
    assert "lead_magnet" in p.missing()[0]
    (d / "f.csv").write_text("id,status,value\nF01,profile,x\nF02,profile,y\nF02,superseded,y\n", encoding="utf-8")
    f = facts(d / "f.csv")
    assert f["F01"]["status"] == "profile" and f["F02"]["status"] == "superseded"
    # H3: unquoted comma shifts cells (dm_agency F22) / unknown status -> error with line numbers
    (d / "f.csv").write_text("id,value,status\nF01,x,profile\nF02,a, b,profile\nF03,y,high\n", encoding="utf-8")
    try:
        facts(d / "f.csv")
        raise AssertionError("bad fact rows passed")
    except ValueError as e:
        assert "第 3 行 F02 有 4 列" in str(e) and "第 4 行 F03 status='high'" in str(e), e
    assert fact_refs("中文：x [F01 F02] y [F103]* z fb_replies F2 [观点]") == ["F01", "F02", "F103"]
    # H1: red-line regexes
    banned = re.compile(bounded(BANNED_CORE), re.I)
    for s in ("We are the #1 agency", "ranked #1.", "the best fit", "guaranteed results"):
        assert banned.search(s), s
    assert not banned.search("bestow #10 bestseller") and not banned.search("Ask Before You Sign, #1: what")
    for s in ("We charge 10 percent", "EUR 50", "€50", "£40", "five hundred dollars", "US$5", "8%", "$ 9", "3 per cent"):
        assert MONEY.search(s), s
    assert not MONEY.search("8 in every 10 owners")
    assert _uncomment('x "we are #1" # note') == 'x "we are #1"'
    assert _uncomment("approved  # draft | approved") == "approved"
    r = word_re(["Dawnmark", "TBD Digital"])
    assert r.search("we are Dawnmark now") and not r.search("Dawnmarked") and word_re([]) is None
    r = prefix_re(["Canad", "case stud", "$"])
    assert r.search("in Canada") and r.search("Case studies") and r.search("costs $5") and not r.search("arcane")
    probs, notes = pair_problems("【版本 FREE】a【版本 99】b【版本 FREE】c", {"lead_magnet_price": ["FREE", "99"]})
    assert len(probs) == 1 and len(notes) == 1
    probs, notes = pair_problems("【版本 FREE】a", {})
    assert len(probs) == 1
    assert parse_changes(["v6 format", "v7 copy,brand h=abc"]) == [(6, ["format"], None), (7, ["copy", "brand"], "abc")]
    h0 = p.value_hash()
    t = (d / "profile.md").read_text(encoding="utf-8")
    (d / "profile.md").write_text(t.replace("`Acme`", "`Acme2`"), encoding="utf-8")
    assert profile(d / "profile.md").value_hash() != h0
    (d / "profile.md").write_text(t.replace("version: v2\nchanges:\n  - v2 format",
                                            f"version: v3\nchanges:\n  - v2 format h={h0}\n  - v3 format h=ffffffff"),
                                  encoding="utf-8")
    w = profile(d / "profile.md").warnings()
    assert any("要升版" in x for x in w) and any("v3 记 format" in x for x in w), w
    for biz in ("rhh", "dm_agency"):
        miss, bad = profile(biz).missing()
        assert not miss and not bad, (biz, miss, bad)
    # market-rule keys: (1) none -> legacy, hash formula unchanged
    for biz in ("rhh", "dm_agency"):
        bp = profile(biz)
        if not any(k in bp.keys for k in MARKET_RULE_KEYS):
            assert market_rules(biz) == {"mode": "legacy"}, biz
            old = [sorted((k, v["value"], v["status"]) for k, v in bp.keys.items() if v["section"].startswith("事实")),
                   "\n".join(l.strip() for l in next((t for n, t in bp.sections.items() if n.startswith("红线")), "")
                             .splitlines() if l.strip())]
            assert bp.value_hash() == hashlib.sha1(json.dumps(old, ensure_ascii=False).encode("utf-8")).hexdigest()[:8]
    mkt = ("\n## 3. 市场\n\n| key | 值 | fact_status |\n|---|---|---|\n"
           "| markets.reference | 见 markets.primary | confirmed |\n")
    (d / "profile.md").write_text(t + mkt, encoding="utf-8")
    h_legacy = profile(d / "profile.md").value_hash()
    # (2) explicit: CA-ON + US + three classes
    (d / "profile.md").write_text(t + mkt + "| markets.primary | `CA-ON`（本地） | assumption |\n"
                                  "| markets.supplementary | `US` | assumption |\n"
                                  "| markets.supplementary_scope | `emotions` `decision_process` `question_wording` | assumption |\n",
                                  encoding="utf-8")
    m = market_rules(d / "profile.md")
    assert m["mode"] == "explicit" and m["search_country"] == "ca" and m["scope"] == list(WHITELIST), m
    assert m["primary_only"] == list(PRIMARY_ONLY) and m["supplementary"] == ["US"], m
    pe = profile(d / "profile.md")
    assert pe.market_problems() == ([], []), pe.market_problems()
    assert pe.value_hash() != h_legacy
    # (3) scope borrows pricing, primary_only drops channels, supplementary overlaps primary -> three errors
    (d / "profile.md").write_text(t + mkt + "| markets.primary | `CA-ON` | assumption |\n"
                                  "| markets.supplementary | `CA` | assumption |\n"
                                  "| markets.supplementary_scope | `emotions` `pricing` | assumption |\n"
                                  "| markets.primary_only | `pricing` `terms_regulation` `search_volume` `competitors_listings` | assumption |\n",
                                  encoding="utf-8")
    errs = profile(d / "profile.md").market_problems()[0]
    assert any("重叠：CA" in e for e in errs) and any("不能借" in e for e in errs) and any("只能加严" in e for e in errs), errs
    (d / "profile.md").write_text(t + mkt + "| markets.supplementary | `US` | assumption |\n", encoding="utf-8")
    assert market_rules(d / "profile.md") == {"mode": "legacy"}
    assert any("没写 markets.primary" in e for e in profile(d / "profile.md").market_problems()[0])
    # chain.mode: absent -> hash unchanged and full; present -> hash changes; bad value -> error
    (d / "profile.md").write_text(t, encoding="utf-8")
    h0 = profile(d / "profile.md").value_hash()
    assert chain_mode(d / "profile.md") == "full" and profile(d / "profile.md").mode_problems() == []
    role = "\n## 6. 角色\n\n| key | 值 |\n|---|---|\n| roles.approver | 业主 |\n"
    (d / "profile.md").write_text(t + role, encoding="utf-8")
    assert profile(d / "profile.md").value_hash() == h0          # other keys outside facts: hash unchanged
    (d / "profile.md").write_text(t + role + "| chain.mode | `proposal`（方案档） |\n", encoding="utf-8")
    pm = profile(d / "profile.md")
    assert chain_mode(d / "profile.md") == "proposal" and pm.mode_problems() == [] and pm.value_hash() != h0
    (d / "profile.md").write_text(t + role + "| chain.mode | `audit`（审计档） |\n", encoding="utf-8")
    assert chain_mode(d / "profile.md") == "audit" and profile(d / "profile.md").mode_problems() == []
    (d / "profile.md").write_text(t + role + "| chain.mode | `full` |\n", encoding="utf-8")
    assert profile(d / "profile.md").value_hash() not in (h0, pm.value_hash())
    (d / "profile.md").write_text(t + role + "| chain.mode | `lite` |\n", encoding="utf-8")
    assert chain_mode(d / "profile.md") == "full" and profile(d / "profile.md").mode_problems()
    print("selftest ok: gops_params")


def main():
    if "--selftest" in sys.argv:
        return selftest()
    if len(sys.argv) < 3 or sys.argv[1] not in ("keys", "check", "hash"):
        print(__doc__)
        return 2
    p = profile(sys.argv[2])
    if sys.argv[1] == "keys":
        print(json.dumps(p.keys, ensure_ascii=False, indent=1))
        return 0
    if sys.argv[1] == "hash":
        print(p.value_hash())
        return 0
    miss, bad = p.missing()
    merr = p.market_problems()[0] + p.mode_problems()
    for w in p.warnings():
        print("警告：" + w)
    for e in merr:
        print("错误：" + e)
    print(f"{p.path}: 缺必填键 {len(miss)} {' '.join(miss)}；fact_status 非法 {len(bad)} {'；'.join(bad)}"
          + (f"；市场规则键或 chain.mode 错误 {len(merr)}" if merr else ""))
    return 1 if miss or bad or merr else 0


if __name__ == "__main__":
    sys.exit(main())
