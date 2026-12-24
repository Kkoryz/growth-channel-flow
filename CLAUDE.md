# growth_ops 链条总则

一条通用的"增长研究 → 内容生产"自动链。每一步是一个 skill（`.claude/skills/<skill>/SKILL.md`），业务事实全部从 `businesses/<biz>/profile.md` 读。来源方案：`D:/korey_seo/scratch_offload/hotel_dm_plan_1209/overview/RHH_综合方案_v5_auto_1209.md`（下称 v5）。

## 1. 链条顺序（第 0 步入口 + 19 步）

下表是唯一的链条定义，`tools/chain_status.py` 和 `growth-chain` 都读它。改顺序只改这里，不要改两处标记行。

- 状态文件：相对 `businesses/<biz>/workflows/`。该步的 status 只看这个文件的 front matter。产出是 CSV 的步骤，用同名 `.meta.md` 旁注文件放 front matter（CSV 本身保持纯表格）。
- 目录：状态文件所在的 `workflows/` 子目录。目录名是历史编号，和序号不对应（如第 3 步在 `12_geo/`、第 17 步在 `19_proposal/`），一律不改名：改了目录，各步 front matter 里 inputs 记的路径就对不上，全链 stale。
- 上游：序号，逗号分隔。所有步骤还隐含依赖 `profile.md`。
- 序号等于执行顺序（2026-12-13 重排，旧号对照见本节末"序号重排对照表"）。

<!-- chain:start -->
| 序 | skill | 状态文件 | 目录 | 上游 | 硬停 | 自动通过条件 |
|---|---|---|---|---|---|---|
| 0 | growth-intake | 00_intake/intake.md | 00_intake/ | 4 | - | 每个画像归一个象限，intake.py 检查通过；intake.md front matter 带 business_model（第 1 步建档时写进 profile）。上游写 4：第 4 步跑完后第 0 步显示 stale，按 N08 用买家原话回填画像；第 4 步没跑过时第 0 步照常先跑 |
| 1 | growth-chain | _setup/setup.md | _setup/ | - | - | 目录和四个台账齐全 |
| 2 | growth-goal | 00_goal/goal_okr.md | 00_goal/ | 1 | - | objective 只有一个，dropped 不为空；KR 数值标临时值（`kr_status`），不点名具体渠道 |
| 3 | growth-factsheet | 12_geo/01_facts.meta.md | 12_geo/ | 1 | - | profile 事实全部在表，且和公开页不冲突（冲突以 profile 为准并记 decisions） |
| 4 | growth-voc | 01_voc/voc_report.md | 01_voc/ | 2 | login | 台账 ≥200 条、≥4 类来源、两次编码 kappa ≥0.8；目标市场（设了 `markets.primary` 时 = 主市场；没设 = `markets.countries`）原话 ≥60 条且 ≥30%、≥2 类来源（不够设 approved_weak，weak_reason: evidence） |
| 5 | growth-competitors | 01_voc/borrowable_practices.md | 01_voc/ | 4 | - | 3–5 个竞品，每个 ≥5 个有来源的字段 |
| 6 | growth-positioning | 02_positioning/positioning_statement_v2.md | 02_positioning/ | 4,5 | - | 困扰 ≥3 个独立来源；RAGE ≥14；朗读自评全过 |
| 7 | growth-messaging | 03_messaging/messaging_sot.md | 03_messaging/ | 4,6 | - | 支柱对上困扰；主标题 ≥40/50；没有价格红线问题 |
| 8 | growth-nsm | 04_model/nsm.md | 04_model/ | 2,7 | - | 八问全过，不是收入 |
| 9 | growth-retention | 16_retention/retention_definitions.md | 16_retention/ | 4,8 | - | 激活（形成习惯，不是首单）、流失定义可直接计算；休眠客户有触达规则（只出草稿） |
| 10 | growth-feasibility | 05_channels/feasibility_report.md | 05_channels/ | 0,4,5,7,8,9 | login | feasibility_score.py check 和 build_report.py 通过；每个分数有依据；本季测试、下季候选的渠道标证据把握；增长表前三名独立复评一致；品牌渠道按买家每周在不在、进不进得去另评，不打分；SEO、AI 搜索两行标"待第 13、14 步复核"（2026-12-13 由原第 18 步挪来，并吸收原第 10 步 growth-channels） |
| 11 | growth-model | 04_model/growth_model.md | 04_model/ | 8,9,10 | - | 有产品市场契合证据：两次独立测算杠杆前两位一致；没有证据：契合检查每条有来源、要补的证据写全，不出模型；goal 的 KR 已按证据基线回写（`kr_writeback`） |
| 12 | growth-brand-mind | 06_brand_mind/pov_90d.md | 06_brand_mind/ | 4,6,7,10 | - | CHIPS 全过；触发句都有证据 |
| 13 | growth-seo | 11_seo/seo_topic_sheet.meta.md | 11_seo/ | 4,5,7,10,11 | money | BOFU 选题 ≥15；SEO 是第 10 步本季测试时 BOFU 简报 ≥15，否则成交页简报齐全；付费请求只发一次 |
| 14 | growth-geo | 12_geo/baseline/day0.md | 12_geo/baseline/ | 3,4,13 | login | 5 题样本在 ≥2 个平台跑通；quick（默认）每题每平台问 1 次、至少 1 次 ok 的格子 ≥10；deep 问 5 次取平均、≥3 次 ok 的格子 ≥10 |
| 15 | growth-landing | 13_landing/landing_spec.md | 13_landing/ | 3,5,7,12,14 | publish | band kappa ≥0.8；样张报告每项有证据 |
| 16 | growth-channel-ops | 05_channels/plans/_index.md | 05_channels/plans/ | 0,3,4,5,6,7,10,11,12,13,14,15 | - | 本季测试的渠道各一份单渠道方案（内部版 + 客户版 + 摘要五行），plan_check.py 通过；用第 13、14 步数据复核 SEO、AI 搜索两行，冲突写 decisions 和 owner_queue；每节带课程出处（2026-12-13 进链条） |
| 17 | growth-proposal | 19_proposal/proposal.md | 19_proposal/ | 2,3,4,5,10,13,14 | publish | build_proposal.py 通过（有客户确认过的诊断纪要 `19_proposal/diagnosis.md`，快速模式可未确认但封面写"草稿，待确认"；九节齐、第 1、6 节只取诊断纪要；没有定位改写、北极星、杠杆；每个数在诊断纪要、第 10 步 csv、审计或 profile 里找得到；第 4 节和第 10 步 csv 逐个对上；第 0、1、3、4、5、10、14 步跑过且不 stale，第 2、13 步跑了不 stale）；没有编造；假设都已标出 |
| 18 | growth-weekly | _weekly/week_latest.md | _weekly/ | 7,12,13,15,16 | publish,login,record | 每条草稿过价格和不编造检查（执行阶段：第 17 步之后、签约后跑） |
| 19 | growth-goal | 00_goal/review_latest.md | 00_goal/ | 18 | - | 复盘写完并给出下季目标 |
<!-- chain:end -->

表格下面按执行顺序说明：1.1 研究和方案阶段 → 1.2 链条收尾 → 1.3 执行阶段 → 1.4 可选模式 → 1.5 拿到新类目怎么开始。各步的自动通过条件只看上表。

### 1.1 研究和方案阶段（第 0–17 步）

第 0–17 步是研究和方案阶段，链条走到第 17 步就停。

- **第 0 步 `growth-intake`**：入口，按课程四象限给画像归类，结果写进 profile 的 `business_model`；做法见 1.5。
- **第 1 步 `growth-chain`**：建档，搭目录和四个台账；建档后立刻列"业主五问"，见 1.5。
- **第 2 步 `growth-goal`**：一个目标和 OKR，KR 先标临时值，由第 11 步回写。
- **第 3 步 `growth-factsheet`**：公开事实表，和 profile 对照。
- **第 4 步 `growth-voc`**：买家原话台账和编码；做完后回第 0 步回填画像，见 1.5。
- **第 5 步 `growth-competitors`**：3–5 个竞品和可借鉴做法。
- **第 6 步 `growth-positioning`**：定位声明。
- **第 7 步 `growth-messaging`**：对外信息和支柱。
- **第 8 步 `growth-nsm`**：北极星和指标树。
- **第 9 步 `growth-retention`**：激活、流失等留存定义。
- **第 10 步 `growth-feasibility`**：数字营销渠道可行性研究（给客户研究的一部分；2026-12-13 由原第 18 步挪到这里，并吸收原第 10 步 growth-channels，免得第 11、13 步按假设渠道表做完再由方案打补丁）。
  - 方法按 CXL Growth Strategy 第 24–30 课和各渠道专门课：40 个候选渠道（Facebook 群和主页分开评，含小红书、微信；2026-12-14 补到 34 个，2026-12-15 补全传统渠道到 40 个，部分只在对应象限下评；传统渠道 `digital: false` 照常打分，结论"传统渠道参考"，不进推荐，业主 2026-12-15）先分品牌、增长两类（课程第 26 讲）；增长渠道打分：相关度、竞争能力、潜在触达三项各 1–10 分（一位小数），总分满分 30、按它排名；资源匹配照打、单列参考，不计入总分，资源低的只标"资源不够：缺什么"、不降档（业主规则 2026-12-21）；入围后按第 5 步算账，成本太高或受众太小才剔除（课程第 27、29 讲，2026-12-24 去掉打分前的门槛）。品牌渠道另评：买家每周在不在、进不进得去，选一个主场。
  - 增长和品牌渠道分开排：增长渠道用测试卡测 1–3 个月，品牌渠道另写衡量方案，看认知、互动、品牌搜索。
  - 结论分本季测试 / 下季候选 / 待测清单 / 不做，不假定任何渠道已定（profile 渠道表是假设）。
  - 第 13、14 步此时还没跑，SEO、AI 搜索两行先用免费信号打分，标"待第 13、14 步复核"。
  - 评哪些渠道按第 0 步写进 profile 的 `business_model` 定，见 1.5。
- **第 11 步 `growth-model`**：增长模型和杠杆；按证据基线回写 goal 的 KR。
- **第 12 步 `growth-brand-mind`**：品牌心智（90 天 POV 主线）。排在第 7 步之后、第 15 步之前，和 v5 一致。
- **第 13 步 `growth-seo`**：关键词研究和 BOFU 选题。
- **第 14 步 `growth-geo`**：AI 搜索可见度基线。
- **第 15 步 `growth-landing`**：引流品落地页文案和体检。
- **第 16 步 `growth-channel-ops`（单渠道方案）**：对第 10 步本季测试的渠道各出一份（内部版带课程出处、客户版 HTML、摘要五行；签约后才跑，客户方案不再读它，业主 2026-12-15）。测试卡和前 90 天做法都在这里。先用第 13、14 步数据复核 SEO、AI 搜索两行。
- **第 17 步 `growth-proposal`**：方案流程（2026-12-15 按课程改，业主同日定）：客户看了审计想聊 → 诊断准备（一页审计摘要 + 问题单）→ 业主打诊断电话 → 诊断纪要 `19_proposal/diagnosis.md`（客户原话，客户确认）→ 按客户自己说的需求出方案（HTML 幻灯片，一页一个点）。九节：我们听到的 → 选我们的三个理由 → 我们怎么做 → 渠道 → 前 30 天 / 后 60 天 → 目标和预期 → 范围和合作方式 → 投资 → 下一步。不改客户定位、不替客户定目标数字、不教客户怎么经营；第 6–9、11、12 步的定位、信息、北极星、留存、模型、品牌心智不进方案。不依赖每周变的第 18 步和季度复盘第 19 步。

### 1.2 链条收尾：去 AI 腔（`growth-humanize`）

第 17 步方案出完、发给客户之前，用 `growth-humanize` 把各步对外交付件的源 md 统一过一遍去 AI 腔，`tools/humanize_guard.py` 比对数字、事实编号等一个不差后用原脚本重出。链条收尾，不进链条表，不换任何步骤的 run_id（业主 2026-12-13）。

审计档的 `growth-audit`（免费综合报告，见 1.4）和 `growth-humanize` 一样：不进链条表、不占序号、不改任何步骤的序号，状态文件 `workflows/20_audit/audit_report.md` 由它自己维护，`chain_status.py` 不读。

### 1.3 执行阶段（第 18、19 步和两个执行层 skill）

第 18、19 步是执行阶段，在第 17 步方案之后、签约后跑。

- **第 18 步 `growth-weekly`**：每周循环（LinkedIn、Facebook 群、小网站内容、视频脚本）。
- **第 19 步 `growth-goal`**：季度复盘，用 `growth-goal` 的复盘模式。
- **`growth-daily-social`**：每天的 Facebook 群和 LinkedIn 执行（扫描、挑题、回帖草稿、填进输入框不发送）。它是第 18 步的每日执行，不单列进链条表。
- **`growth-content-pipeline`**：视频和社媒选题（执行层，不在链条表里）。
  - 选题分两条线并行：搜索型（YouTube 长视频，取第 13 步 SEO 词和第 14 步 AI 问题）和爆款型（短视频和社媒），GEO、SEO、社媒内容同时做。
  - 爆款型线：多平台爆款研究（korey-topics）→ 爆款和转化分开看 → 按套路聚合 → 结合画像和买家原话综合选题 → 每题出制作包（内部版带出处，团队版只写方法和为什么）。
  - 版本（业主 2026-12-17）：搜索型题和对上 YouTube 长视频爆款的题先出 YouTube 横屏长视频，再拆 2–3 条竖屏版；对上竖屏爆款的题（含抖音爆款的海外翻拍）只出竖屏版；竖屏版一份成片同步发 Shorts、Reels、Facebook Reels、TikTok。每一版各找同版式的主对标，逐句对照写。
  - 第 18 步的视频脚本从它的选题池取题。
- **`growth-video-script`**：口播脚本写法（执行层，不在链条表里；业主 2026-12-15）。content-pipeline 的 C5 写稿、第 18 步 W06 视频脚本都按它写，`tools/script_check.py` 机械检查加出稿前审计（独立子 agent 按 Tuan Le 五步 18 条打勾）；长版、短版分开写。

### 1.4 可选模式

**方案档（可选；默认完整模式）**：profile 第 6 节写 `chain.mode` 为 `proposal` 时开（不写或写 `full` 就是完整模式）。用在客户看了审计想聊、还没签约的时候（业主 2026-12-15 拆成审计流程和方案流程，设计稿 `scratch_offload/two_flows_1215/`）。

- 出方案前只跑第 0、1、3、4、5、10 步和第 14 步 quick（审计档已跑过的直接用，不重跑）；第 13 步选题表可选（付费，按 money 硬停报价）。
- 然后 P1 诊断准备（`growth-proposal` 出 `19_proposal/call_prep.md`）→ 业主打诊断电话 → 诊断纪要 `19_proposal/diagnosis.md`（客户原话，请客户确认）→ 第 2 步 goal 从诊断纪要取目标（客户没给数不写数，inputs 记 diagnosis.md）→ 第 17 步出方案。
- 第 6–9、11、12、15、16 步签约后、客户要了才做（定位、信息、北极星、留存、模型、品牌心智、落地页、单渠道方案），不进方案。
- 签约后把 `chain.mode` 改回 `full`（升版，范围 `chain_mode`），按 growth-chain"方案档"补跑。

**审计档（可选）**：profile 第 6 节写 `chain.mode` 为 `audit` 时开，用在客户还没聊过、业主想先送一份免费综合报告招商的时候（业主 2026-12-15）。

- 只跑第 0、1、3、4、5 步、第 10 步、第 14 步 quick，然后跑 `growth-audit`；第 2、6–9、11–13、15–17 步不跑（跑法见 growth-chain"审计档"）。
- 报告只看公开信息：指出客户已经在做的线上渠道哪里做得不对、哪些有效要保留，再列可以做的数字渠道；不改客户定位、不定目标数字、不报价、不排 90 天计划；传统渠道打分但不推荐，单列"传统渠道参考"。
- 报告和送出话术只到草稿（publish 硬停），业主发。客户想聊再把 `chain.mode` 改成 `proposal`（升版，范围 `chain_mode`）走方案档：审计已跑的步骤直接用，先做诊断准备和诊断电话，再出方案。

**快速模式（第 17 步）**：通话后客户还没确认诊断纪要、业主要先带一版草稿去讲时用；也要有 `diagnosis.md`，封面写"草稿，待确认"（写法见 `growth-proposal`）。

**无公司模式**：业主没给真实公司名时走这个模式，判断和做法见 `growth-chain/profile_template.md`"无公司模式"（业主 2026-12-13）。

### 1.5 拿到新类目怎么开始

- 拿到新类目时，第 0 步先用 `growth-intake`。
- 第 1 步建档后立刻在 owner_queue 顶部列"业主五问"（价格能不能公开、谁出面、每月大概多少客户或项目、有没有广告预算、主业务线是哪条），不挡流程，业主回了就能消掉大部分弱通过和待确认。
- 第 0 步按课程四象限（CXL PPC 课第 06–11 课：B2B 获取线索、B2B 电商、B2C 获取线索、B2C 电商，每个画像归一个象限）判断，并只按课程明确说过的给出渠道取向。
- 第 4 步买家原话做完后回到 `growth-intake` 的 N08 用台账回填画像（业主 2026-12-11："先数据拼吧"，访谈以后有客户再补），再进第 10 步。
- 结果写进 profile 的 `business_model`，第 10 步按它决定评哪些渠道（购物广告、电商平台、达人、B2B 平台、展会只在对应象限下评）。

### 1.6 新行业选渠道 7 大步（主线课 growth-strategy 第 23–30 讲）

业主 2026-12-23 定：输入只给行业名（如服装外贸、酒店管理、机械外贸、建筑商）也能跑；每大步以同一门课 growth-strategy 第 23–30 讲（"Identify Your Growth Channel"一节，第 23 讲页面："how to identify, validate and prioritize potential growth channels"）为主线，主线课没讲的才用别的课补，在各步出处里写明。第 1、2 大步直接吃行业名；从第 3 大步起先用 growth-chain 建一个最小档 `businesses/<行业 slug>/`，做法见 growth-feasibility"输入"一节的行业输入模式。

| 大步 | 主线课 | 在哪做 | 输入 → 输出 |
|---|---|---|---|
| 1 客户是谁、要办什么事 | 第 24 讲（先弄清受众和要办的事、认知阶段）；拆变体补 unique-positioning-agencies 第 14–18 讲、触发补 build-mental-availability… 第 7 讲 | growth-intake N00、N00b、N01 | 行业名 → `intake/<slug>.md`：2–5 类买家、`## 细分属性`、`## 变体`（Claude 和 Codex astra 各列一遍再合并）、变体先按痛初筛候选、再按 RAGE（营收、可触达、增长、喜欢）排序，每类 1–2 个完整画像，全行业标 1 个主攻 |
| 2 客户在哪、听谁的 | 第 24 讲（问从哪听说、去哪找办法、看什么）、第 11 讲（只问过去）；AI 扮画像和多模型补 AI 研究类课 | growth-hangouts H1–H7（不进链条表） | 画像 → `hangouts/<slug>/`：问题包、两模型假设表、原话证据表、10–20 处去处地图（印证 / 部分印证 / 仅LLM） |
| 3 列全渠道、看同行 | 第 24 讲（列全、相似品牌、新兴渠道）、第 25 讲（循环四步、按产品带不带和谁带来分类）、第 26 讲（品牌和增长分开） | growth-feasibility F01–F03 | 去处地图 + rubric → 候选清单（含新兴渠道、相似品牌的可借想法、线性 / 循环） |
| 4 打分排序 | 第 26 讲（品牌、增长分开评）、第 27 讲（四因子），本项目增长渠道三项计分、资源单列（业主规则 2026-12-21） | growth-feasibility F04–F07a | 候选 → `channel_feasibility.csv`：增长渠道三项 /30、资源参考和"资源不够"；品牌渠道 fit、access 和主场 |
| 5 测之前算账 | 第 28 讲（估获客成本、工时折成钱）、第 29 讲（入围后再算，成本太高或受众太小才排除） | growth-feasibility F09 | 入围渠道 → 一页账：最高可接受获客成本、含工时获客成本、救的办法 |
| 6 少测几个、定期限和合格线 | 第 27 讲（每季测一两个）、第 28 讲（测试计划、各方面都试到、每月获客成本目标、没达标先退一步大改再测、同测两个时第 6 周集中到一个（课程例子）、预算开测前讲好） | growth-channel-ops C04、C11–C13（第 16 步） | 本季测试渠道 → 测试卡（预算抄第 5 大步那行账，标估计） |
| 7 长短搭配、互相带 | 第 27 讲（最终 3–4 个、其中一两个在测；现有都有效就不必一进一出；每次只加一两个新赌注；渠道不是孤立的）、第 29 讲（长短都要）、第 25 讲（付费循环四条件、叠加）、第 30 讲（转介绍适不适用） | growth-feasibility F08、F08a、F12 | 组合检查和循环设计 |

### 2026-12-13 序号重排对照表

业主 2026-12-13 同意把序号改成等于执行顺序：单渠道方案和客户方案挪到每周循环、季度复盘之前。0–15 不变，只互换下面四个号；状态文件路径、目录名、skill 名都不变，所以已有产出的 inputs 不受影响，不会因此 stale。

| 旧号 | 新号 | skill | 状态文件（不变） |
|---|---|---|---|
| 18 | 16 | growth-channel-ops（单渠道方案） | 05_channels/plans/_index.md |
| 19 | 17 | growth-proposal（客户方案） | 19_proposal/proposal.md |
| 16 | 18 | growth-weekly（每周循环） | _weekly/week_latest.md |
| 17 | 19 | growth-goal（季度复盘模式） | 00_goal/review_latest.md |

- 2026-12-13 重排之前写下的台账（`runs.log`、`decisions.md`、`owner_queue.md`、`skill_issues` 等）、stage 记录、各步产出正文里的"第 16–19 步"都是旧号，按上表读，不回改。判断新旧看 run_id 或日期：本次重排之后的记录才用新号。
- 更早一层：2026-12-13 凌晨链条梳理（Fable 评审 1.1）之前的记录里，"第 10 步"是 growth-channels（已退役，并入现在的第 10 步 growth-feasibility），"第 18 步"是 growth-feasibility（现在的第 10 步）；16、17、19 的意思和上表旧号相同。skill 文件里写"原第 18 步""原第 10 步"的，都指这一层旧号。
- 旧客户方案的"数字对账"表上游列写 18 的，指单渠道方案，`build_proposal.py` 按 16 读。

## 2. 四种硬停

只有这四种动作要停下等业主，`owner_gate` 只取这些值：

| owner_gate | 触发 | 处理 |
|---|---|---|
| money | 任何付费接口、预算、报价 | 收齐、合并成一次批量请求、先报价写进 `ledger/owner_queue.md`；单次总价 ≤ profile `money.auto_approve_usd`（业主长期规则，两业务都是 USD 2）可直接执行并记账，超过或 profile 没有该键就不自己发，等业主同意。额度只从 profile 读，Claude 不能自己填或调高 |
| publish | 发布、发送（帖子、回帖、邮件、上线页面、发出报告） | 只做到草稿；ego lite 填进输入框也不按发送 |
| record | 录视频、录音 | 只写脚本 |
| login | 需要登录、注册、开账号、验证码 | 跳过该来源，写 owner_queue，只用免登录能读到的部分 |

- 只停那一个动作，同一步的其余部分和链条后面的步骤照跑。
- 其余一切判断 Claude 自己定，写进 `ledger/decisions.md`，不等业主。
- 缺事实不停：写假设版，标"（假设，待业主一句话确认）"，登记进 front matter 的 `assumptions[]`。
- 进 owner_queue 之前先过滤（业主 2026-12-13："这种判断你不能判断吗……这些都不是问题"）：能从证据、官网、行业常规推断的（比如客户主要是哪类、行业通行做法能不能写），Claude 自己判断，写 decisions，产出里按合理推断写，不进 owner_queue。owner_queue 只放只有业主知道、而且会改结论的事实（价格、出面人、真实案例和数字、预算、能不能承诺某个服务）和四种硬停。

## 3. 红线从 profile 读

- 每个 skill 开始时先读 `businesses/<biz>/profile.md` 的"红线"一节，整节照用。skill 里不写死任何业务的事实或红线。
- profile 与公开页冲突时以 profile 为准，冲突写进 decisions.md。
- 通用红线（所有业务都适用，profile 可以加严，不能放宽）：
  1. 不编规模、年限、客户数、案例、成果；假设没确认前不进对外的事实性陈述。
  2. 价格、费用只写 profile 允许的说法。
  3. 浏览器只用 ego lite，只读公开页面：不登录、不注册、不加群、不点 Join、不私信、不发帖、不点赞；不绕验证码和防护墙，碰到就跳过换来源。Reddit 只读。
  4. 业主已登录的平台会话（LinkedIn、Facebook，以及 ego 默认资料里登着的 Reddit、Instagram 等所有平台；业主 2026-12-13 扩大）：在登录状态下读公开页面也算，不点赞、不评论、不关注、不收藏；只读、放慢、单 space 每天读取设保守上限（默认 50 个页面，推断，写进 decisions），见到限制或警告立刻停。登录平台的 probe（探路）模式只在输入框打一个短词再清空，不按 Enter、不发送。例外（业主 2026-12-15）：AI 搜索基线（第 14 步、审计）默认用 ego 里业主登着的 ChatGPT、Perplexity、Claude、Gemini 提问，只用各家临时对话或无痕模式（不进业主历史、不参考业主记忆）；找不到临时或无痕模式的平台不问、写 owner_queue；每个平台一个 space 并行。
  5. 课程原文不整段复制；引语 ≤15 个英文词；只有页面的课标"（页面）"；课程没讲的写"课程没讲：<做法来源>"（业主原话、profile、本文件第 N 节、第 N 步产出、某工具或开源项目）；没有任何来源的，先按 Claude 自己定的规则做，写"课程没讲：Claude 规则（待找课）"并附 2–3 个找课关键词，不能把它说成有课程依据（业主 2026-12-12："课程没有的先按你的规则做并且标出来我们后续去找课"）。`python tools/step_check.py --gaps` 列出全部待找课的步骤。每个 skill 的步骤表都要过 `python tools/step_check.py`：每一步要么课程引语逐字核对通过，要么写明"课程没讲"和做法来源；内部文件的引语用 `python tools/quote_check.py` 核对。
  6. 课程出处只进内部文件（产出原文、测试卡、运营方案、台账）；给客户看的交付件（客户方案、导出的报告 HTML）不出现课程、课程名、讲师名，理由用我们自己的话写。导出脚本检查（`md_mini.COURSE`）。
  7. 不装软件、不读密钥文件、不 push。raw 只存文字（D 盘空间紧），不存截图和 HTML 全文。

## 4. 交接规范

### 4.1 目录

```
growth_ops/
  CLAUDE.md                          本文件
  tools/chain_status.py              列出每一步状态
  tools/page_index.py                各步已采页面的共用索引（采之前先 lookup，见各采集步）
  .claude/skills/<skill>/SKILL.md    通用 skill
  .claude/skills/<skill>/ego/        该 skill 的 ego lite 脚本（只读取数、只填草稿）
  businesses/<biz>/profile.md        业务事实、红线、渠道、市场、语言
  businesses/<biz>/workflows/<NN_stage>/   产出
  businesses/<biz>/raw/<skill>/<run_id>/   ego 抓下来的原始文字（只读，不改）
  businesses/<biz>/ledger/           decisions.md、owner_queue.md、runs.log、citations.csv
```

### 4.2 front matter

每个状态文件开头：

```
---
skill: growth-goal
version: 1
run_id: 20261210-0930-growth-goal
created: 2026-12-10
status: approved          # draft | approved | approved_weak | blocked | stale
inputs:                    # 相对 businesses/<biz>/，写 路径@run_id（profile 写 @版本）
  - profile.md@v1
  - workflows/_setup/setup.md@20261210-0900-growth-chain
outputs:
  - workflows/00_goal/goal_okr.md
unknowns: []
assumptions:               # 每项都带"（假设，待业主一句话确认）"
  - ...
owner_gate: none           # none | money | publish | record | login
citations:                 # slug/NN "开头几个英文词"
  - growth-strategy/04 "It comes down to five things."
---
```

- `run_id` 格式 `YYYYMMDD-HHMM-<skill>`，每次运行换新。
- `status`：自动通过设 `approved`；没过按该步规定重试，最多两次；两次后仍不过设 `approved_weak`，在 decisions.md 记原因，并在 front matter 写 `weak_reason`（`owner_facts` 卡在只有业主知道的事、`evidence` 公开证据不够、`quality` 质量不够；chain_status 分开显示），链条继续；只有该步完全没法产出时才设 `blocked`。
- 有硬停时 `owner_gate` 写对应值，status 照常按自动通过条件判。
- growth-goal 专用：`kr_status: provisional | calibrated | provisional_no_model`（第 2 步写 provisional；第 11 步按证据基线回写后改 calibrated，没出模型时 provisional_no_model），`kr_writeback: <第 11 步 run_id>`。第 11 步回写 goal 的 KR **不换 goal 的 run_id**：这是 4.4 stale 规则的唯一例外，免得一次回写把第 3–10 步全判 stale。

### 4.3 每次运行的固定动作

1. 读 profile 和上游状态文件，把它们的 `路径@run_id` 写进 `inputs[]`。
2. 产出写进 `workflows/<NN_stage>/`，按自动通过条件自检，结果写进 status。
3. `ledger/runs.log` 追加一行（制表符分隔）：`run_id  skill  biz  status  ego_space  pages_ok  pages_failed  note`。没用 ego 的 ego_space 写 `-`。
4. 本次用到的课程引用追加进 `ledger/citations.csv`；自己定的判断追加进 `ledger/decisions.md`；硬停和待确认事项追加进 `ledger/owner_queue.md`。

### 4.4 stale 规则

- 下游 `inputs[]` 里记的上游 run_id（或 profile 版本）和上游现在的不一样，下游就是 stale。
- 业主确认一条假设、或改了 profile，就把 profile 的 `version` 加一，并在 profile front matter 的 `changes[]` 追加一行 `<新版本> <范围> h=<值哈希>`（多个范围用逗号；哈希用 `python tools/gops_params.py hash <biz>` 算，覆盖事实节的值和 fact_status、红线节全文；写了研究市场规则四键 `markets.primary` 等时也算进去，写了 `chain.mode` 时也算进去，没写的 profile 哈希不变）。记 format 但哈希和上一版不同、或哈希和现在的 profile 对不上（改了值没升版），chain_status 和 `gops_params check` 都报警。范围在下表里的，只让表里的步骤 stale；没写 changes、范围是 `all` 或不在表里，下游全部变 stale。
- stale 只重跑受影响的步骤；没变的上游不重跑。`growth-chain` 负责标记和调度。

<!-- scope:start -->
| 范围 | 受影响的步骤 | 什么时候用 |
|---|---|---|
| all | 1- | 改了事实、红线、市场等会影响研究结论的内容（默认） |
| business_model | 10,16,17 | 第 0 步把象限写进 profile 的 `business_model`（只改这一项） |
| format | - | 只改结构、键名、排版，任何值都没变 |
| channels | 10- | 只改"渠道"一节（顺序、order_source、type） |
| brand | 3,13,15,17,18 | 只改品牌名或口号（产出正文用 `{{brand}}` 占位，改名只重出事实表和要渲染实名的交付件：SEO 简报、落地页、周草稿、客户方案，见 growth-chain"改名"） |
| copy | 13,15,17,18 | 只改"对外写法"一节（逐字价格短语、旧名、检查参数；SEO 简报的红线清单也读这一节） |
| markets | 3,4,5,6,7,10,12,13,14,15,16,17 | 只改"市场"一节的 4 个研究市场规则键（`markets.primary`、`markets.supplementary`、`markets.supplementary_scope`、`markets.primary_only`），事实和红线都没变；改 `countries`、`segments`、`decision_maker` 的照旧用 `all`。第一次加这几个键时，如果已有产出先按新规则零调用手改到符合（记 decisions），再升版记 `moved` |
| chain_mode | - | 只改 profile 的 `chain.mode`（审计档、方案档和完整模式切换），任何值都没变；切换本身不让任何步骤 stale，轻量版步骤（`depth: light`）由 growth-chain 按"方案档"补全 |
| moved | - | 把已经在脚本或 skill 里执行的规则、说法搬进 profile（产出当时已遵守）。红线节、事实节算"值"：值变了不能记 format，搬家记 moved，真改规则记 all 或对应范围 |
<!-- scope:end -->

### 4.5 ego lite 规则

- 先运行 `ego-browser skill` 并按它的规则用。一个 space 一次只跑一个任务；结束用 `task.finish({ keep: [] })`，不要 Stop-Process（杀客户端脚本仍在跑）。
- 失败只重试失败的页面；碰到验证码、登录墙、防护墙就记下跳过。
- 课程依据：`map-measure-and-prepare-workflows-ai/03 "Output every step of the process for iteration and troubleshooting"`（页面）；`explore-agentic-approach-cro/06 "A skill describes a repeatable process."`（页面）；`map-measure-and-prepare-workflows-ai/02 "QA checkpoints to protect the final output before launch"`（页面）。

## 5. 语言

文档、报告、台账用简体中文；面向英文市场的对外文案用英文（以 profile 的"语言"为准）。
