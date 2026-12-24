"""从 4 个 skill 的步骤表生成"新行业选渠道 7 大步"README：每个小步骤做什么、引哪门课哪一讲。
另出一份课程原文合集（只给业主自己看，不进仓库）。
用法：python tools/make_channel_flow_readme.py <README 输出路径> <原文合集输出路径>"""
import re, sys, os, glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CXL = 'D:/korey_seo/scratch_offload/cxl_1209/courses'
SK = os.path.join(ROOT, '.claude', 'skills')
SKILLS = {'growth-intake': 'growth-intake/SKILL.md', 'growth-hangouts': 'growth-hangouts/SKILL.md',
          'growth-feasibility': 'growth-feasibility/SKILL.md', 'growth-channel-ops': 'growth-channel-ops/SKILL.md'}
BIG = [
    ('1 客户是谁、要办什么事', 'growth-intake', ['N00', 'N00b', 'N01'], '行业名', '`intake/<行业>.md`：2–5 类买家、细分属性、变体表、每类 1–2 个完整画像、全行业 1 个主攻（先痛初筛、再 RAGE 排序）'),
    ('2 客户在哪、听谁的', 'growth-hangouts', ['H1', 'H2', 'H3', 'H4', 'H5', 'H6', 'H7'], '第 1 步的画像', '`hangouts/<行业>/`：问题包、两模型假设表、原话证据表、10–20 处去处地图'),
    ('3 列全渠道、看同行', 'growth-feasibility', ['F01', 'F02', 'F03'], '去处地图 + 渠道清单 rubric', '候选渠道清单（含新兴渠道、相似品牌、线性 / 循环）'),
    ('4 打分排序', 'growth-feasibility', ['F04', 'F04a', 'F05', 'F05a', 'F06', 'F07', 'F07a'], '候选渠道', '`channel_feasibility.csv`：增长渠道三项 /30 排名、资源参考和"资源不够"；品牌渠道买家在不在、进不进得去和主场'),
    ('5 测之前算账', 'growth-feasibility', ['F09'], '入围渠道', '一页账：最高可接受获客成本、含工时获客成本、每月测试预算'),
    ('6 少测几个、定期限和合格线', 'growth-channel-ops', ['C04', 'C11', 'C12', 'C13'], '本季测试渠道', '测试卡：目标和假设、预算（标估计）、成功标准、每月获客成本目标、停线'),
    ('7 长短搭配、互相带', 'growth-feasibility', ['F08', 'F08a', 'F12'], '排名和测试卡', '组合检查、循环设计、季度复盘规则'),
]

def rows(path):
    out = {}
    for line in open(os.path.join(SK, path), encoding='utf-8'):
        m = re.match(r'\|\s*([A-Z]\d+[a-z]?)\s*\|(.*)\|\s*$', line.rstrip('\n'))
        if not m: continue
        cells = [c.strip() for c in m.group(2).split(' | ')]
        out[m.group(1)] = (cells[0], cells[-1] if len(cells) > 1 else '')
    return out

def title(what):
    m = re.search(r'\*\*(.+?)\*\*', what)
    t = m.group(1) if m else what[:40]
    return t.replace('|', '/')

def brief(what):
    s = re.sub(r'\*\*(.+?)\*\*[:：]?', '', what, count=1)
    s = re.sub(r'<br>', ' ', s); s = re.sub(r'`', '', s)
    s = re.sub(r'\s+', ' ', s).strip(' ：:')
    return (s[:150] + '…') if len(s) > 150 else s

REF = re.compile(r'([a-z0-9][a-z0-9-]{3,})/(\d{2})\b')
def refs(text):
    seen = []
    for slug, n in REF.findall(text):
        if os.path.isdir(os.path.join(CXL, slug)) and (slug, n) not in seen: seen.append((slug, n))
    return seen

def lesson_file(slug, n):
    fs = sorted(glob.glob(os.path.join(CXL, slug, n + '_*.transcript.txt'))) or sorted(glob.glob(os.path.join(CXL, slug, n + '_*.page.txt')))
    return fs[0].replace('\\', '/') if fs else None

def main(readme, bundle):
    T = {k: rows(v) for k, v in SKILLS.items()}
    md = ['# 新行业选渠道 7 大步（growth skills）', '',
          '输入只给一个行业名（如"酒店管理""服装外贸""机械外贸""建筑商"），按 7 大步走完，得到：买家画像 → 买家在哪 → 候选渠道 → 打分排名 → 算账 → 测试卡 → 渠道组合。',
          '', '主线课是 CXL《Growth Strategy》第 23–30 讲（"Identify Your Growth Channel"一节），主线没讲的再用别的课补；课程没讲的步骤标"Claude 规则（待找课）"。',
          '', '## 目录', '', '| 目录 | 是什么 |', '|---|---|',
          '| `.claude/skills/growth-intake/` | 第 1 步：行业 → 买家类型、变体、画像 |',
          '| `.claude/skills/growth-hangouts/` | 第 2 步：画像 → 买家去处地图（两模型假设 + 全网原话印证） |',
          '| `.claude/skills/growth-feasibility/` | 第 3、4、5、7 步：候选渠道、分品牌和增长、打分、算账、组合 |',
          '| `.claude/skills/growth-channel-ops/` | 第 6 步：单渠道方案和测试卡 |',
          '| `.claude/skills/growth-chain/` | 链条总调度；行业输入模式下建最小档 `businesses/<行业>/` |',
          '| `tools/step_check.py`、`tools/quote_check.py` | 检查每个步骤都有课程原话或写明"课程没讲"，并逐字核对引语 |',
          '| `examples/` | 酒店管理试跑产出（第 1–5 步：intake、hangouts、businesses/ind-hotel-management）、另外 3 个行业的第 1 步、第 1 步报告 step1_hotel_bcg_1224.pdf |', '',
          '## 怎么跑', '',
          '1. 第 1 步：在 Claude Code 里说"用 growth-intake 跑行业输入模式：<行业名>"，产出 `intake/<slug>.md`，跑 `python .claude/skills/growth-intake/tools/intake.py intake/<slug>.md` 检查。',
          '2. 第 2 步：说"用 growth-hangouts 跑 <slug>"，产出 `hangouts/<slug>/`，跑 `python .claude/skills/growth-hangouts/tools/hangouts.py hangouts/<slug>` 检查。',
          '3. 第 3–5、7 步：先用 growth-chain 建最小档 `businesses/ind-<slug>/`，再用 growth-feasibility 跑，`python .claude/skills/growth-feasibility/tools/feasibility_score.py check <biz> --write` 出排名。',
          '4. 第 6 步：签约、定了本季测试渠道之后用 growth-channel-ops 出单渠道方案和测试卡。',
          '5. 改完任何 SKILL.md：`python tools/step_check.py .claude/skills/<skill>` 必须通过。', '',
          '## 定好的规则（业主 2026-12-23，2026-12-24 按课程改）', '',
          '- 渠道先分品牌、增长两类（课程第 26 讲）。增长渠道排名只看三项：相关度、竞争能力、潜在触达，各 1.0–10.0 分，满分 30；资源（预算、人手、技能）单列参考，不计分、不降档，资源分低于 5.0 只标"资源不够"。品牌渠道不打分，看买家每周在不在、进不进得去，选一个主场。',
          '- 打分前不设门槛；入围后算账，获客成本太高或受众太小才剔除（课程第 27、29 讲）。',
          '- 行业输入模式默认经营阶段："已有少量客户、还没有稳定获客渠道"。',
          '- 测试卡写预算，标"估计"，写依据和把握度；客户版不写金额，写"开测前一起定"。',
          '- 第 1 步每类买家按"要办的事 + 触发时刻"拆变体；先按痛（频繁、强烈）挑 2–3 个候选，再按 RAGE（营收、可触达、增长、喜欢）排序，每类选 1–2 个写成画像，全行业定 1 个主攻（定位课第 14–18 讲）。',
          '- 第 1、2 步由 Claude 和 Codex astra 两个模型各做一遍再合并；模型答案只当假设，全网找到原话才算印证。', '',
          '## 7 大步，每步拆成小步骤', '']
    allrefs = []
    for big, sk, ids, inp, outp in BIG:
        md += [f'### 第 {big}', '', f'- skill：`{sk}`', f'- 输入：{inp}', f'- 输出：{outp}', '',
               '| 小步 | 做什么 | 课程依据（课程目录/讲号） |', '|---|---|---|']
        for i in ids:
            what, cite = T[sk].get(i, ('（没找到）', ''))
            rs = refs(cite)
            allrefs += [(big, i, r) for r in rs]
            gap = '；部分课程没讲（Claude 规则，待找课）' if '课程没讲' in cite or '待找课' in cite else ''
            cs = '、'.join(f'{s}/{n}' for s, n in rs) or '—'
            md.append(f'| {i} {title(what)} | {brief(what)} | {cs}{gap} |')
        md.append('')
    # 课程索引
    idx = {}
    for big, i, (s, n) in allrefs: idx.setdefault((s, n), []).append(f'{big.split()[0]}·{i}')
    md += ['## 用到的课程（按课、讲排）', '', '原文在本机 `D:/korey_seo/scratch_offload/cxl_1209/courses/<课程目录>/<讲号>_*.transcript.txt`（视频逐字稿）或 `.page.txt`（只有页面）。课程原文是 CXL 付费内容，不放进本仓库；有 CXL 账号的可以点下表链接看原课。', '',
           '| 课程目录 | 讲 | 这一讲（CXL 页面，要 CXL 账号） | 用在哪些小步 |', '|---|---|---|---|']
    for (s, n) in sorted(idx):
        pg = sorted(glob.glob(os.path.join(CXL, s, n + '_*.page.txt')))
        head = open(pg[0], encoding='utf-8', errors='replace').read().split('\n')[:2] if pg else ['', '']
        url = head[1].split('?')[0].strip() if len(head) > 1 and head[1].startswith('http') else ''
        tl = head[0].strip().replace('|', '/')
        md.append(f'| {s} | {n} | {f"[{tl}]({url})" if url else tl} | {"、".join(sorted(set(idx[(s, n)])))} |')
    open(readme, 'w', encoding='utf-8').write('\n'.join(md) + '\n')
    # 原文合集（本机自看）
    b = ['# 选渠道 7 大步引用的 CXL 课程原文（本机自看，不外传）', '']
    for (s, n) in sorted(idx):
        f = lesson_file(s, n)
        if not f: continue
        b += [f'## {s} / {n}', f'用在：{"、".join(sorted(set(idx[(s, n)])))}', f'文件：{f}', '', open(f, encoding='utf-8', errors='replace').read().strip(), '']
    open(bundle, 'w', encoding='utf-8').write('\n'.join(b))
    print('小步', sum(len(x[2]) for x in BIG), '引用讲次', len(idx), '课程', len({s for s, _ in idx}), '合集字数', sum(len(x) for x in b))

main(sys.argv[1], sys.argv[2])
