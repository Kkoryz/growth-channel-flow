"""列出 growth_ops 链条每一步的状态。用法：python tools/chain_status.py <biz>   自检：--selftest

stale 只按每步 inputs[] 里真正记了的输入算：
- 上游状态文件：inputs 里的 run_id 和上游现在的不一样 → stale；
- profile.md：所有步骤隐含依赖。版本不一样时看 profile front matter 的 changes[]（"<版本> <范围>[,<范围>]"）：
  中间每个版本的范围都在 CLAUDE.md 4.4 的范围表里，就只让表里列出的步骤 stale；
  缺记录、范围是 all 或不认识 → 全部 stale（老规则）；
- 业务根目录下其他带 version 的文件（如 owner_decisions.md）：只有 inputs 里记了它的步骤才比版本。
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from gops_params import front_matter, parse_changes, profile as load_profile  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent


def _table(marker, head=False):
    text = (ROOT / "CLAUDE.md").read_text(encoding="utf-8")
    block = text.split(f"<!-- {marker}:start -->")[1].split(f"<!-- {marker}:end -->")[0]
    rows = [[c.strip() for c in l.strip().strip("|").split("|")] for l in block.splitlines() if l.startswith("|")]
    return (rows[0], rows[2:]) if head else rows[2:]


def chain():
    """每行 -> [序, skill, 状态文件, 上游, 硬停]。按表头取列，表里加列（如"目录"）不影响。"""
    head, rows = _table("chain", head=True)
    idx = [head.index(k) for k in ("序", "skill", "状态文件", "上游", "硬停")]
    return [[r[i] for i in idx] for r in rows if r and r[0].isdigit()]


def scopes(n_steps):
    """范围 → 受影响的步骤序号集合。表格第 2 列写 "10-"（10 到末尾）、"3,15,16"、"-"（无）。"""
    out = {}
    for r in _table("scope"):
        name, spec = r[0].strip("`"), r[1]
        steps = set()
        for part in ([] if spec == "-" else spec.split(",")):
            lo, dash, hi = part.strip().partition("-")
            steps |= set(range(int(lo), (int(hi) if hi else n_steps) + 1)) if dash else {int(lo)}
        out[name] = steps
    return out


def vnum(v):
    m = re.search(r"\d+", str(v))
    return int(m.group()) if m else None


def profile_stale(step, recorded, current, changes, scope_map):
    """recorded/current 是版本号字符串；返回 None（不 stale）或原因。"""
    if recorded == current:
        return None
    lo, hi = vnum(recorded), vnum(current)
    if lo is None or hi is None or lo > hi:
        return "profile"
    by_ver = {v: rngs for v, rngs, _ in parse_changes(changes)}
    hit = []
    for v in range(lo + 1, hi + 1):
        rngs = by_ver.get(v)
        if not rngs or any(x not in scope_map for x in rngs):
            return "profile"
        hit += [x for x in rngs if int(step) in scope_map[x]]
    return ("profile:" + "/".join(dict.fromkeys(hit))) if hit else None


def ref(item):
    """inputs 的一行 -> (路径, run_id 或版本)。# 后是注释；@ 后只取到第一个空白或括号为止，
    "path@run_id（depth light）" 这类括注不算进 run_id（skill_issues aloha #35）。"""
    rel, _, tag = str(item).split("#")[0].strip().partition("@")
    return rel.strip(), re.split(r"[\s（(]", tag.strip(), maxsplit=1)[0]


def root_file_stale(base, inputs):
    """inputs 里记的业务根目录文件（不含 /、不是 profile.md）版本变了的列表。"""
    out = []
    for item in inputs:
        rel, tag = ref(item)
        if "/" in rel or rel == "profile.md" or not tag:
            continue
        p = base / rel
        ver = front_matter(p).get("version") if p.exists() else None
        if ver and ver != tag:
            out.append(rel)
    return out


def main(biz=None, root=None):
    global ROOT
    ROOT = root or ROOT
    biz = biz or (sys.argv[1] if len(sys.argv) > 1 else "rhh")
    base = ROOT / "businesses" / biz
    pfm = front_matter(base / "profile.md")
    profile_ver = pfm.get("version", "?")
    changes = pfm.get("changes", []) if isinstance(pfm.get("changes"), list) else []
    steps = chain()
    scope_map = scopes(len(steps))
    files = {r[0]: "workflows/" + r[2] for r in steps}
    run_ids = {}
    for n, rel in files.items():
        p = base / rel
        run_ids[n] = front_matter(p).get("run_id") if p.exists() else None

    print(f"biz={biz}  profile={profile_ver}")
    for w in load_profile(base / "profile.md").warnings():
        print("警告：" + w)
    print(f"{'序':>2}  {'skill':<20} {'status':<14} {'run_id':<34} 备注")
    for n, skill, rel, ups, gate in steps:
        p = base / "workflows" / rel
        note = []
        if not (ROOT / ".claude/skills" / skill / "SKILL.md").exists():
            note.append("skill 未建")
        if not p.exists():
            status, rid = "未跑", "-"
        else:
            fm = front_matter(p)
            status, rid = fm.get("status", "?"), fm.get("run_id", "?")
            inputs = fm.get("inputs", []) if isinstance(fm.get("inputs"), list) else []
            rec = next((ref(i)[1] for i in inputs if ref(i)[0] == "profile.md" and ref(i)[1]), None)
            # 第 0 步（intake）在建档前跑，本来没有 profile 可记：缺记录不算 stale
            why = (None if int(n) == 0 else "profile") if rec is None else profile_stale(n, rec, profile_ver, changes, scope_map)
            stale = [why] if why else []
            for u in ([] if ups == "-" else ups.split(",")):
                # 记了上游这一轮的任何产出（状态文件或同一轮的 csv、主题表）都算记过；run_id 带 skill 名，不会撞
                if run_ids.get(u) and not any(ref(i)[1] == run_ids[u] for i in inputs):
                    stale.append(u)
            stale += root_file_stale(base, inputs)
            if stale and status not in ("blocked",):
                status = "stale"
                note.append("上游变了: " + ",".join(stale))
            if status == "approved_weak":
                why_w = {"owner_facts": "卡在业主事实", "evidence": "公开证据不够", "quality": "质量不够"}
                note.append("弱通过: " + why_w.get(str(fm.get("weak_reason")), "原因没写（weak_reason）"))
            if fm.get("owner_gate") not in (None, "none", []):
                note.append(f"硬停: {fm['owner_gate']}")
        print(f"{n:>2}  {skill:<20} {status:<14} {rid:<34} {'；'.join(note)}")


def selftest():
    import contextlib
    import io
    import shutil
    import tempfile
    tmp = tempfile.TemporaryDirectory()  # selftest 结束即删
    d = Path(tmp.name)
    shutil.copy(Path(__file__).resolve().parent.parent / "CLAUDE.md", d / "CLAUDE.md")
    b = d / "businesses/t"

    def w(rel, *lines):
        (b / rel).parent.mkdir(parents=True, exist_ok=True)
        (b / rel).write_text("\n".join(["---", *lines, "---", ""]), encoding="utf-8")

    def run():
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            main("t", d)
        return {l.split()[0]: l for l in buf.getvalue().splitlines() if l[:2].strip().isdigit()}

    w("profile.md", "version: v3", "changes:", "  - v2 format", "  - v3 channels")
    w("owner_decisions.md", "version: v2")
    w("workflows/_setup/setup.md", "run_id: r1", "status: approved", "inputs:", "  - profile.md@v1")
    w("workflows/00_goal/goal_okr.md", "run_id: r2", "status: approved", "inputs:", "  - profile.md@v1",
      "  - workflows/_setup/setup.md@r1", "  - owner_decisions.md@v1")
    w("workflows/05_channels/feasibility_report.md", "run_id: r10", "status: approved", "inputs:", "  - profile.md@v1")
    lines = run()
    assert "approved" in lines["1"], lines["1"]                       # v1→v3 只改 format、channels，第 1 步不受影响
    assert "stale" in lines["2"] and "owner_decisions.md" in lines["2"], lines["2"]
    assert "stale" in lines["10"] and "profile:channels" in lines["10"], lines["10"]
    w("profile.md", "version: v3", "changes:", "  - v3 channels")       # v2 没记录 → 全部 stale
    assert "stale" in run()["1"]
    w("profile.md", "version: v3", "changes:", "  - v2 moved h=aaaaaaaa", "  - v3 copy h=bbbbbbbb")
    lines = run()
    assert "stale" in lines["2"] and "approved" in lines["10"], (lines["2"], lines["10"])
    # inputs 行 @run_id 后面带括注不算 stale（skill_issues aloha #35）
    w("profile.md", "version: v1")
    w("workflows/00_goal/goal_okr.md", "run_id: r2", "status: approved", "inputs:", "  - profile.md@v1（depth light）",
      "  - workflows/_setup/setup.md@r1 (方案档)")
    assert "approved" in run()["2"], run()["2"]
    w("workflows/00_goal/goal_okr.md", "run_id: r2", "status: approved", "inputs:", "  - profile.md@v1",
      "  - workflows/_setup/setup.md@r1x（depth light）")
    assert "stale" in run()["2"], run()["2"]
    print("selftest ok: chain_status")


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        selftest()
    elif len(sys.argv) < 2 or sys.argv[1].startswith("-"):
        print(__doc__)
        sys.exit(0 if len(sys.argv) > 1 and sys.argv[1] in ("-h", "--help") else 2)
    else:
        main()
