---
name: growth-chain
description: growth_ops 总编排。按 CLAUDE.md 链条表的顺序读每一步状态文件的 front matter，status 不是 approved 或 approved_weak 的就运行那一步的 skill；上游改了就把下游标 stale 并只重跑受影响的步骤。也负责给新业务搭骨架（第 1 步）。触发话术："跑链条"、"growth chain"、"继续 <biz> 的链条"、"新建业务 <biz>"、"哪些步骤 stale"。
---

# growth-chain（总编排，v5 A0 / D 节）

## 做什么

1. **第 1 步 init**：给 `businesses/<biz>/` 搭骨架并写第 1 步状态文件。
2. **编排**：从第 2 步起按顺序检查每一步，该跑的就调用对应 skill，直到链条走完或只剩硬停。

不做任何营销判断；那是各步 skill 的事。

## 输入

- `CLAUDE.md` 第 1 节的链条表（唯一的顺序定义）。
- `businesses/<biz>/profile.md`（必须已存在；没有就按 `profile_template.md` 的 8 节和必填键，让 Claude 从业主给的资料起草一份；事实不全就写假设版，`fact_status` 标 assumption）。下游 skill 和脚本只按键名读（`tools/gops_params.py`），不按节号、P 编号读。
- 各步状态文件的 front matter。
- `python tools/chain_status.py <biz>` 的输出。

## 步骤 → 课程引用

| # | 做法 | 课程引用 |
|---|---|---|
| 1 | init：建 `workflows/`、`raw/`、`ledger/` 和四个台账文件（表头见下）；运行 `python tools/gops_params.py check <biz>`，缺必填键就补（缺事实写 assumption），不缺才往下；先跑过第 0 步（`workflows/00_intake/intake.md` 已在）的，把 intake front matter 的 `business_model` 写进 profile 事实节 P03b，并把第 0 步的 runs.log、decisions、citations 行补进刚建的台账；写 `workflows/_setup/setup.md`，front matter 的 outputs 列出建好的路径；目录、台账齐全且 check 通过就 `status: approved`。**建档后立刻在 owner_queue 最上面写"业主五问"**（类型 confirm，各附 Claude 推荐和不答时怎么办）：①价格能不能对外写、怎么写 ②谁出面（姓名、职务能不能公开）③每月大概多少客户或项目 ④有没有广告预算 ⑤主业务线是哪条；profile 里已有答案的那问不列。不挡流程，业主回了按 4.4 升 profile 版本。**建档时按业务类型写研究市场四键**（`markets.primary`、`markets.supplementary`、`markets.supplementary_scope`、`markets.primary_only`，写法见 `profile_template.md` 第 3 节）：按第 0 步画像判断，本地服务（服务半径内上门或到店，如养老院、装修、诊所）写 primary = 所在国家加省或州（如 `CA-ON`），supplementary = `US`（主市场本身是美国的写 `无`），scope 写三类；面向北美的业务写 primary = `US` `CA`，supplementary = `无`；其他全国业务写 primary = 服务国家，supplementary = `无`；primary_only 一般不写（默认五类）。fact_status 写 assumption，值里带"（假设，待业主一句话确认）"。已建档、没写这几行的业务照旧（各 skill 读 countries、reference），以后加这几行按 CLAUDE.md 4.4 升版 | `map-measure-and-prepare-workflows-ai/05 "Every workflow starts with a trigger."`（页面）——每步都以一个明确触发开始；第 0 步结果建档时补写课程没讲：growth-intake N07（建档前没有 profile 和台账）；业主五问课程没讲：Claude 规则（待找课），12-13 Fable 评审发现弱通过和满篇待确认都卡在这几件业主事实上、到第 17 步才问太晚，找课关键词：client onboarding questionnaire; discovery questions agency；研究市场四键课程没讲：业主原话（2026-12-13，按业务类型设研究市场） |
| 2 | 运行 `python tools/chain_status.py <biz>`，得到每一步的 status | `map-measure-and-prepare-workflows-ai/03 "Output every step of the process for iteration and troubleshooting"`（页面） |
| 3 | 从序号最小的开始：status 是 `未跑`、`draft`、`stale`、`blocked`（blocked 只在阻塞原因已解除时）就运行那一步的 skill；`approved`、`approved_weak` 跳过。**能并行的同时跑**：链条表"上游"列全部 approved / approved_weak 的步骤可以各开一个子 agent 同时跑（例：第 3 步和第 2、4、5 步；第 11 步和第 12 步；第 16 步各渠道之间，全部写完再跑一次 `growth-channel-ops/tools/plan_check.py <biz> --all` 生成 `plans/_index.md`）；同一网站的 ego 采集仍守各 skill 的节奏，Google、Reddit 同时最多一个 space | `explore-agentic-approach-cro/06 "A skill describes a repeatable process."`（页面）；并行：业主 2026-12-13 要求能多线程的多线程，课程没讲：Claude 规则（待找课），找课关键词：parallel workstreams; dependency graph |
| 4 | profile 升版时先看 front matter `changes[]` 最后一行的范围（CLAUDE.md 4.4 范围表）：chain_status 只把表里的步骤显示 stale，`format` 范围不让任何步骤 stale。某一步跑完后重新运行第 2 步；它的下游会因 run_id 变化显示 stale。把这些下游的 front matter 改成 `status: stale` 并加一行 `stale_reason: 上游 <序> 新 run_id`，然后按顺序只重跑它们 | `map-measure-and-prepare-workflows-ai/02 "QA checkpoints to protect the final output before launch"`（页面，只支撑"出交付前要过检查"）；上游一变、下游不跟着更新就会过时（stale 的道理）：`using-claude-code-build-better-marketing-systems/01 "if you just do that once and then you start to publish stuff, things change"`；stale 判定（比 run_id）和范围表课程没讲：CLAUDE.md 4.4（stale 规则和范围表） |
| 5 | skill 未建（chain_status 备注"skill 未建"）：跳过该步和依赖它的下游，在 decisions.md 记一行，继续跑能跑的 | 课程没讲：tools/chain_status.py 的"skill 未建"备注（本仓库工具）和 CLAUDE.md 第 2 节"只停那一个动作" |
| 6 | 硬停（owner_gate 非 none）：只停那个动作，不挡下游；把事项写进 owner_queue | 人工关卡留在明处：`map-measure-and-prepare-workflows-ai/02 "The work becomes faster, but the checkpoints stay visible."`（页面）；发出去之前必须有人批准（publish 硬停的道理）：`free-webinar-ai-native-marketer-what-weve-learned-so-far/01 "nothing gets shipped without approval"`、同课 `"where to insert the human at each step"`；四种硬停和"只停那个动作"课程没讲：CLAUDE.md 第 2 节四种硬停（v5 D 节） |
| 6b | 阶段：第 0–17 步是研究和方案阶段，链条走到第 17 步就停；第 18、19 步是执行阶段，签约后才跑（第 18 步上游含第 16 步）。弱通过的步骤看 chain_status 备注的原因：`owner_facts` 等业主五问回了再重跑，`evidence` 换来源补采，`quality` 按该步重试规则重做 | 课程没讲：Claude 规则（待找课），2026-12-13 链条梳理（Fable 评审 1.1、3.7），找课关键词：engagement phases; onboarding vs execution |
| 7 | 结束时再运行一次 chain_status，把结果贴进本次汇报 | 课程没讲：tools/chain_status.py 输出（本仓库工具） |

## 台账表头（init 时写）

- `ledger/decisions.md`：标题 + 说明行 `日期 | run_id | skill | 决定 | 理由`
- `ledger/owner_queue.md`：标题 + 说明行 `日期 | run_id | skill | 类型(money/publish/record/login/confirm) | 事项 | Claude 推荐 | 不答时怎么办`
- `ledger/runs.log`：制表符分隔表头 `run_id skill biz status ego_space pages_ok pages_failed note`
- `ledger/citations.csv`：`run_id,skill,step_id,slug,lesson_no,quote,source_type,inferred`
- 可选 `ledger/skill_issues.md`（测试新业务时记 skill 本身的问题，不是业务结论）：`序号 | skill | 步骤 | 问题 | 本次怎么绕 | 建议改法 | 优先级`

## 品牌名写法和改名（#16 #31）

- 产出正文写品牌名时用 `{{brand}}`、口号用 `{{slogan}}` 占位；只有对外交付件（第 13 步 SEO 简报、第 15 步落地页、第 18 步周草稿）渲染成实名：`python tools/render_brand.py <biz> <in> <out>`。raw 和台账里的历史名字不改。
- 只改品牌名或口号（`brand`、`copy.slogan`）：profile 升版写 `changes: - vN brand`，旧名追加进 `copy.banned_names`。按 CLAUDE.md 4.4 只让第 3、13、15、17、18 步 stale：第 3 步只重出带名字的行和名字查重（growth-factsheet"名字查重"子模式），第 13、15、17、18 步重新渲染交付件，第 2、4–12 步不重跑。
- 改名后运行 `python tools/render_brand.py <biz> --scan`：列出 workflows 下写死新名、旧名的文件（跳过 raw、ledger）；旧名只在交付件里改，研究产出里的旧名属于当时记录，保留。
- 定名前（业主给了候选名、还没定）先跑名字查重，结论进 owner_queue。业主没给公司名（`brand` 写 `无` 或"占位名"）走 profile 模板的"无公司模式"：不查重，所有拿品牌名、公司名去搜的动作都跳过（第 3、14 步写法见各自 skill），等业主给了实名再按"改名"补跑。

## ego 脚本的防护墙判定

- 各 skill `ego/*.mjs` 的防护墙、登录墙正则只在 `tools/ego_block.mjs` 一处（脚本按自己的位置相对 import，所以必须用 `await import("file:///…")` 加载，不能把脚本整段粘进 `-e`）；误判或平台改版只改这一份。公开页的防护墙词只在短页（正文 <2000 字）的标题和正文前 600 字里算；业主已登录的会话（daily-social、baseline_login）用 `SESSION_BLOCK`，宁可错停。

## 方案档（可选，profile `chain.mode: proposal`）

默认是完整模式，下面只在 profile 第 6 节写了 `chain.mode` 为 `proposal` 时用（`gops_params.chain_mode(<biz>)` 返回 `proposal`）。总则见 CLAUDE.md 1.4"方案档"。用在客户看了审计想聊、还没签约的时候。课程没讲：业主 2026-12-15 拆成审计流程和方案流程（设计稿 `scratch_offload/two_flows_1215/fill_A5_A6_P.md` 方案流程 P1–P7，每步出处在 growth-proposal 步骤表）。

| 序 | 方案档出方案前怎么跑 | 签约后补什么 |
|---|---|---|
| 0、1 | 照常（审计档跑过的直接用） | - |
| 3、4、5 | 照常（审计档跑过的直接用，不重跑） | - |
| 10 | 照常（审计档跑过的直接用）；诊断通话里客户说了人手、预算、已有账号，会改资源匹配分的，按 growth-proposal P3.1 交第 10 步复核（资源不计入总分，只改资源参考列和"资源不够"提示，不改排名） | 第 7、8、9 步补跑后核对（见下） |
| 14 | quick：每题每平台问 1 次（审计档跑过的直接用） | 要判前后变化时用 deep |
| 13 | 可选：要给客户看选题表时跑（付费，按 money 硬停先报价）；不跑也能出方案 | SEO 是本季测试时补问题页简报 |
| P1 | growth-proposal 诊断准备：出 `19_proposal/call_prep.md`（`build_proposal.py <biz> --prep` 过）；业主打诊断电话；通话后整理 `19_proposal/diagnosis.md`，会后邮件草稿请客户确认（业主发） | - |
| 2 | 诊断纪要写好之后跑：objective 和 KR 只取诊断纪要里客户的原话，客户没给数的 KR 目标写"待客户确认"、不写数；inputs 记 `workflows/19_proposal/diagnosis.md`（`build_proposal.py` 在方案档下查） | 第 11 步跑完按证据回写 KR |
| 17 | 诊断纪要 `confirmed_by_client: true` 后出方案（九节，见 growth-proposal"方案页序"）；客户还没确认时只能出快速模式草稿 | 方案已发，不重出；要给客户更新版时再出 |
| 6–9、11、12、15、16 | 不跑：定位、信息、北极星、留存、模型、品牌心智、落地页、单渠道方案不进方案 | 签约后客户要了才做，按完整版跑 |

- 编排：上面步骤表第 3 步"从序号最小的开始"在方案档下只看第 0、1、3、4、5、10、14 步（第 13 步可选），它们都过了就停下来做 P1（诊断准备是 growth-proposal 的模式，不占序号）；诊断纪要写好再跑第 2 步，客户确认后跑第 17 步。第 6–9、11、12、15、16 步未跑不算缺，也不挡第 17 步。
- 签约后：profile 把 `chain.mode` 改成 `full`（升版，范围 `chain_mode`，不让任何步骤 stale），然后按上表右列补。第 7、8、9 步补跑后第 10 步会显示 stale：只核对第 10 步引用的那几句（信息支柱、输入指标口径、激活定义、转介绍起点）会不会改结论，不改就零调用把第 10 步 inputs 补上新 run_id（第 10 步 run_id 不换，记 decisions），改了才重跑第 10 步。第 17 步之后显示 stale 不用管（方案已发）。
- 2026-12-15 之前按旧方案档跑出的第 8、9 步轻量版（`depth: light`）照旧留着，签约后当 draft 重跑成完整版。

## 审计档（可选，profile `chain.mode: audit`）

客户还没聊过、业主想先送一份免费综合报告招商时用（业主 2026-12-15）：profile 第 6 节写 `chain.mode` 为 `audit`（`gops_params.chain_mode(<biz>)` 返回 `audit`）。总则见 CLAUDE.md 1.4"审计档"，做法见 `growth-audit`。课程没讲：业主 2026-12-15 拆成审计流程和方案流程（设计稿 `scratch_offload/two_flows_1215/`，每步出处在 growth-audit 步骤表）。

| 序 | 审计档怎么跑 | 客户想聊、转方案档后补什么 |
|---|---|---|
| 0、1 | 照常 | - |
| 2 | 不跑（目标要客户自己在面谈里说，审计不替客户定） | 按方案档在诊断纪要之后跑 |
| 3 | 照常（公开事实表，审计 A2.0、A2.4 读它） | - |
| 4 | 照常，门槛不降；上游第 2 步没跑，问题清单从第 0 步画像拆（审计 A2.1） | - |
| 5 | 照常（审计 A2.2 读它；七层对照由 growth-audit 另做） | - |
| 6–9 | 不跑（审计不改客户定位，第 8、9 步不要） | 方案档也不跑，签约后客户要了才做 |
| 10 | 照常评（增长渠道三项打分，品牌渠道另评买家每周在、进得去，2026-12-24 起不设打分前门槛）；缺第 7、8、9 步输入时不写循环设计、衡量方案、线索交接（审计不排计划、不定目标），但增长表入围的渠道仍按 F09 用行业区间粗算一行（只进内部版，定本季测试还是剔除要用它）；相关度和品牌另评只用买家原话、竞品足迹和采证；传统渠道（rubric `digital: false`）照常评，结论写 `传统渠道参考` | 第 7、8、9 步跑完后按方案档核对 |
| 11–13 | 不跑（第 13 步付费，签约后才买数据；审计里 SEO 一行只用免费信号） | 第 13 步方案档可选；第 11、12 步签约后 |
| 14 | quick：每题每平台问 1 次，题目取第 4 步原话（没有第 13 步） | - |
| 15–17 | 不跑 | 第 17 步按方案档在诊断纪要确认后出；第 15、16 步签约后 |
| growth-audit | 上面几步都是 approved / approved_weak 后跑，出 `workflows/20_audit/audit_report.md`（不进链条表，不占序号，chain_status 不读它） | 方案流程复用它的发现和渠道评分 |

- 编排：步骤表第 3 步"从序号最小的开始"在审计档下只看第 0、1、3、4、5、10、14 步，其余步骤未跑不算缺；这几步都过了就跑 growth-audit。chain_status 照样把没跑的步骤显示"未跑"，审计档下不用管。
- 客户看完报告想聊：profile 把 `chain.mode` 改成 `proposal`（升版，范围 `chain_mode`，不让任何步骤 stale），然后按"方案档"做诊断准备和诊断电话，诊断纪要写好后跑第 2 步，客户确认后出方案；审计里第 3、4、5、10、14 步的产出直接用，不重跑。

## 产出

- `workflows/_setup/setup.md`（第 1 步状态文件）。
- 各步状态文件的 status / stale_reason 字段更新。
- runs.log 每运行一步一行（由该步 skill 写）；编排本身只在 init 时写一行。

## 自动通过条件

- 第 1 步：四个台账文件和 `workflows/`、`raw/` 目录都存在，profile.md 有 `version`。
- 编排：chain_status 里每一步都是 `approved`、`approved_weak`、`skill 未建` 或带硬停备注之一。

## 失败怎么办

- 某步 skill 报错：同一步最多重试两次；仍失败设 `blocked`，decisions 记原因，跳到不依赖它的下一步。
- chain_status 解析不了某个 front matter：把那个文件当作 `draft` 重跑。

## 边界

- 不改 profile 的事实（只有业主确认时才改，并把 version 加一、写 `changes[]` 范围；只改结构、键名用 `format`）。
- 不替业主处理硬停。
- 红线以 profile 为准，见 CLAUDE.md 第 3 节。
