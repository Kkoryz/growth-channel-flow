# 新行业选渠道 7 大步（growth skills）

输入只给一个行业名（如"酒店管理""服装外贸""机械外贸""建筑商"），按 7 大步走完，得到：买家画像 → 买家在哪 → 候选渠道 → 打分排名 → 算账 → 测试卡 → 渠道组合。

主线课是 CXL《Growth Strategy》第 23–30 讲（"Identify Your Growth Channel"一节），主线没讲的再用别的课补；课程没讲的步骤标"Claude 规则（待找课）"。

## 目录

| 目录 | 是什么 |
|---|---|
| `.claude/skills/growth-intake/` | 第 1 步：行业 → 买家类型、变体、画像 |
| `.claude/skills/growth-hangouts/` | 第 2 步：画像 → 买家去处地图（两模型假设 + 全网原话印证） |
| `.claude/skills/growth-feasibility/` | 第 3、4、5、7 步：候选渠道、门槛、打分、算账、组合 |
| `.claude/skills/growth-channel-ops/` | 第 6 步：单渠道方案和测试卡 |
| `.claude/skills/growth-chain/` | 链条总调度；行业输入模式下建最小档 `businesses/<行业>/` |
| `tools/step_check.py`、`tools/quote_check.py` | 检查每个步骤都有课程原话或写明"课程没讲"，并逐字核对引语 |
| `examples/` | 酒店管理试跑产出（第 1–5 步：intake、hangouts、businesses/ind-hotel-management）、另外 3 个行业的第 1 步、效果页 demo_hotel_1223.html |

## 怎么跑

1. 第 1 步：在 Claude Code 里说"用 growth-intake 跑行业输入模式：<行业名>"，产出 `intake/<slug>.md`，跑 `python .claude/skills/growth-intake/tools/intake.py intake/<slug>.md` 检查。
2. 第 2 步：说"用 growth-hangouts 跑 <slug>"，产出 `hangouts/<slug>/`，跑 `python .claude/skills/growth-hangouts/tools/hangouts.py hangouts/<slug>` 检查。
3. 第 3–5、7 步：先用 growth-chain 建最小档 `businesses/ind-<slug>/`，再用 growth-feasibility 跑，`python .claude/skills/growth-feasibility/tools/feasibility_score.py check <biz> --write` 出排名。
4. 第 6 步：签约、定了本季测试渠道之后用 growth-channel-ops 出单渠道方案和测试卡。
5. 改完任何 SKILL.md：`python tools/step_check.py .claude/skills/<skill>` 必须通过。

## 定好的规则（业主 2026-12-23）

- 排名只看三项：相关度、竞争能力、潜在触达，各 1.0–10.0 分，满分 30；资源（预算、人手、技能）单列参考，不计分、不降档，资源分低于 5.0 只标"资源不够"。
- 门槛里只因没预算、没人手、没技能判"等待"的渠道，照常打分，只标"资源不够"。
- 行业输入模式默认经营阶段："已有少量客户、还没有稳定获客渠道"。
- 测试卡写预算，标"估计"，写依据和把握度；客户版不写金额，写"开测前一起定"。
- 第 1 步每类买家按"要办的事 + 触发时刻"拆变体，只按痛的频率和强度挑 1–3 个写成完整画像。
- 变体的频繁、强烈各打 1.0–10.0 分（锚点见 growth-intake N00b，2026-12-24 起替换高/中/低）；另列"人群大小（参考）"：约多少、能不能点名找到 50 个、在变多还是变少，只标不降档。
- 第 1、2 步由 Claude 和 Codex astra 两个模型各做一遍再合并；模型答案只当假设，全网找到原话才算印证。

## 7 大步，每步拆成小步骤

### 第 1 步：客户是谁、要办什么事

- skill：`growth-intake`
- 输入：行业名
- 输出：`intake/<行业>.md`：2–5 类买家、细分属性、变体表、每类 1–3 个完整画像

| 小步 | 做什么 | 课程依据（课程目录/讲号） |
|---|---|---|
| N00 行业输入模式（只有行业名、没有客户资料时） | ① 把行业拆成 2–5 类买家（谁付钱、买什么、B 还是 C、先拿线索还是在线成交），每类一个画像；② 每个画像先由 LLM 推演 N01 各项；③ 每类买家找一两条公开来源（行业媒体、论坛提问、协会或展会页、招聘页）做轻量核对，证明有这类买家、他们这样说，依据写网址；卖方博客、平台指南也可以用，但… | growth-strategy/24、sales-copywriting-product-messaging/04；部分课程没讲（Claude 规则，待找课） |
| N00b 变体表（每类买家再拆，2026-12-23 业主定） | 每类买家按下面五小步拆变体，写进 ## 变体，挑出的才写成 N01 完整画像。① **从困扰出发、按属性找最痛的人**：拿这类买家的一个主要困扰，逐个过定位课的 12 个细分属性（行业或职业、公司规模和结构、营收、地点、年龄或人生阶段、收入、教育、兴趣、价值观、专业程度、健康、家庭状况），每个属性问… | unique-positioning-agencies/14、unique-positioning-agencies/15、unique-positioning-agencies/16、unique-positioning-agencies/18、build-mental-availability-brands-and-zero-click-behaviour/07、buyer-research-and-cro-tactics-work-ai-search/01；部分课程没讲（Claude 规则，待找课） |
| N01 列画像 | 这个类目卖给谁，列一个或多个画像；用户相似但目标、痛点、角色不同的分开列。每个画像按 models.yaml 的 persona_fields 逐项填（卖给个人的职位角色、公司概况写"不适用"；不卖实物的产品和品牌偏好写"不适用"），每项写依据：业主资料、网站、客服或销售的说法、公开页面；没有依据的… | growth-strategy/24、growth-strategy/12、unique-positioning-agencies/05、landing-page-optimization/05、growth-strategy/11、unique-positioning-agencies/07；部分课程没讲（Claude 规则，待找课） |

### 第 2 步：客户在哪、听谁的

- skill：`growth-hangouts`
- 输入：第 1 步的画像
- 输出：`hangouts/<行业>/`：问题包、两模型假设表、原话证据表、10–20 处去处地图

| 小步 | 做什么 | 课程依据（课程目录/讲号） |
|---|---|---|
| H1 问题包 | 每个画像套 11 题，写进 questions.md，每题写搜法（全网怎么找）和 LLM 问法（只问最近一次具体经历）。Q1 从哪第一次听说这类东西；Q2 遇到问题先去哪找办法；Q3 搜了什么词、看了哪些站；Q4 常用哪些平台、多久去一次、在上面做什么；Q5 关注哪些人或博主；Q6 在哪些社群或论坛… | growth-strategy/24、growth-strategy/11、build-optimized-b2b-content-funnels-ai/06 |
| H2 LLM 出假设（两个模型各答一遍） | 把画像整节（含触发和四个情境）当提示词，让模型以这个人的身份答 Q1–Q9、Q11，每题只讲最近一次具体经历，说出具体去处名字（版块、群、网站、节目、人、活动）。Claude（本会话或子 agent）答一遍，Codex astra（codex exec -m gpt-6-astra，提示词写文件）答… | capture-demand-identifying-content-gaps-ai/01、buyer-research-and-cro-tactics-work-ai-search/01、growth-strategy/11、using-ai-audience-research-and-social-listening/01 |
| H3 列全去处 | 把 H2 的去处、画像的去处种子、按触发时刻搜到的地方合并去重，得 10–20 处，每处标类型（社群、内容、活动、搜索、人；"人"指中介和守门人，如经纪、会计、协会、播客主）。不到 10 处就用 Q11 的搜法再搜一轮；超过 20 处只留和画像、触发最相关的 20 处，其余写在地图下面"其他线索" | b2b-gtm-strategy-get-10m-arr/03；部分课程没讲（Claude 规则，待找课） |
| H4 全网取证 | 每个去处、每个画像至少搜一次，读原文，把相关原话逐字抄进 evidence.csv，写网址、说话人（买家本人 = 原话里看得出他自己在经营或买这类东西，如"我的店""我们旅馆"；看不出身份的记"不明"；卖方、媒体照记）、证据类型（做过 = 说自己在那里做过某事；习惯 = 说自己常去；观点 = 只说"… | using-ai-audience-research-and-social-listening/01、sales-copywriting-product-messaging/02 |
| H5 印证 | llm_hypotheses.csv 每行对 evidence.csv：印证 = 这一处有同一画像（或同一买家类型）买家本人的"做过 / 习惯"原话；部分印证 = 有人（买家观点、不明身份、卖方、媒体都行）**明说这类买家在这里或用这里**（如"很多旅馆业主在这个群里问"）；只是这个网站上有相关文章… | —；部分课程没讲（Claude 规则，待找课） |
| H6 去处地图定稿 | hangout_map.md 一张表，每处一行：类型、对哪个画像（写画像编号）、和哪个触发有关、主要认知阶段、证据档（取这一处在 H5 里最强的一档；模型没说、搜出来的去处直接按证据定档）、证据号（仅LLM 的写"搜过：<搜索词>"或"没搜"）、规模（成员数、帖子数、订阅数等公开数字，看不到写"看不… | b2b-gtm-strategy-get-10m-arr/03 |
| H7 交接 | 跑 python .claude/skills/growth-hangouts/tools/hangouts.py <目录> 通过。第 10 步 F01 读 hangout_map.md，把每处对到 rubric 的渠道行，对不上的写"其他去处"；第 0 步按 N08 回填：去处种子换成地图里印证过… | plan-validate-and-scale-your-ppc-campaigns/08 |

### 第 3 步：列全渠道、看同行

- skill：`growth-feasibility`
- 输入：去处地图 + 渠道清单 rubric
- 输出：候选渠道清单（含新兴渠道、相似品牌、线性 / 循环）

| 小步 | 做什么 | 课程依据（课程目录/讲号） |
|---|---|---|
| F01 先列全候选，不排序 | rubric 的渠道都列上（共 40 个）：30 个通用渠道（含小红书、微信两个中文渠道，按市场过门槛；含 2026-12-15 补的赞助、商会和线下人脉、电话陌拜和上门拜访三个传统渠道，不限象限），加上 profile business_model（课程四象限代码）命中的象限专属渠道（rubric… | growth-strategy/24、b2b-gtm-strategy-get-10m-arr/03 |
| F02 研究五个方面 | 取证：受众的动机和痛点、用户研究（VoC 原话里提到的平台；以买家实际在哪发言为准，不靠问"你平时看什么"，自述常往好里说）、相似品牌和新渠道（规模、受众、价位、购买路径四项相近的品牌，不限同行业，不等于竞品：LLM 先按四项列 5–8 个、网页核对四项大致对得上；再搜它们怎么长大的公开案例、创始人… | growth-strategy/24、borrowed-attention-winning-pipeline-zero-click-environment/01 |
| F03 标属性，不计分 | role（growth 增长 / brand 品牌）、term（短、中、长期）、maturity（新兴 / 成熟），按 rubric 照填；另在依据里写**线性还是循环**：默认线性，写得出"谁的什么行动触发新用户进来"才写循环，循环再按四类标（产品带 / 非产品带 × 用户带 / 公司带），细节在… | growth-strategy/24、growth-strategy/25、growth-strategy/26 |

### 第 4 步：打分排序

- skill：`growth-feasibility`
- 输入：候选渠道
- 输出：`channel_feasibility.csv`：门槛、三项 /30 排名、资源参考和"资源不够"

| 小步 | 做什么 | 课程依据（课程目录/讲号） |
|---|---|---|
| F04 先过门槛 | rubric 每个渠道的 gate 写"什么情况下做、什么情况下不做"，gate_basis 标依据强弱（课程 / 部分课程 / Claude 规则（待找课）），条件原文和出处在 references/channel_conditions.md；按 Claude 规则过门槛的渠道，在内部依据里写"课… | growth-strategy/29、growth-strategy/27、b2b-gtm-strategy-get-10m-arr/07、plan-validate-and-scale-your-ppc-campaigns/16 |
| F04a 采证开关 | （运行参数 fetch，默认 on，写进报告 front matter）：门槛判 wait 或 fail 是因为缺事实时，先看缺的是哪类： ① 公开能查到的（买家在不在这个平台、近 30 天发帖数、版主或负责人、网站能否打开和被收录、目录站有没有这个服务栏目、播客和协会名单）：按 rubric 该渠… | —；部分课程没讲（Claude 规则，待找课） |
| F05 三项打分 + 资源单列 | ，四项各打 1.0–10.0 分（最多一位小数，业主 2026-12-11 定）；总分只加相关度、竞争能力、潜在触达三项，满分 30，按三项总分排名；资源匹配照打、写依据，放在总分后面当参考列，不计入总分、不降档（业主规则 2026-12-21）： - 相关度：证据越多分越高。证据有四类：客户原话里… | growth-strategy/27、plan-validate-and-scale-your-ppc-campaigns/03、validate-scale-your-linkedin-ads/08、b2b-demand-generation-fix-your-b2b-playbook/03、growth-strategy/48、cro-and-experimentation/04、growth-strategy/26、growth-strategy/28、growth-strategy/29；部分课程没讲（Claude 规则，待找课） |
| F05a SEO、AI 搜索两行先用免费信号 | 第 13、14 步排在本步后面，第一轮还没有搜索量和 AI 基线。SEO 看 Google 结果页前 10 名是谁（大站、官方文档、同行小站）、自动补全和同行排没排上；AI 搜索用免登录的 AI 搜索页问 3–5 个买家问题、每题 1 次，看点不点名服务商、引用了哪些站（ego 写法见 refere… | bottom-funnel-seo-strategies-win-tough-niches/04；部分课程没讲（Claude 规则，待找课） |
| F06 每个分都写依据，开头标种类 | 相关度用到 growth-hangouts 去处地图的，"印证"算一条直接证据（依据写 采证： + 证据号和网址），只有"部分印证"的相关度最高 6.0，"仅LLM"不算证据（课程没讲：Claude 规则（待找课），找课关键词：evidence strength channel relevance … | growth-strategy/27；部分课程没讲（Claude 规则，待找课） |
| F07 排名和结论 | feasibility_score.py check <biz> --write，按规则算，不手改；total 是相关度、竞争能力、潜在触达三项之和（满分 30），排名只按三项总分（同分看相关度），资源匹配不参与排序、不改结论档，资源不够的只在报告资源格标出： - 不做：门槛 fail； - 待测清… | growth-strategy/27、growth-strategy/29、growth-strategy/26、b2b-gtm-strategy-get-10m-arr/07、cro-agency-masterclass/17；部分课程没讲（Claude 规则，待找课） |
| F07a 前三名独立复评 | 增长、品牌两张表各取过门槛（pass）的前三名（只算数字渠道；"传统渠道参考"不推荐，不复评，业主 2026-12-15），另开一个子任务（Sonnet），只给它依据（这几行每格 *_evidence 原文、本文"打分量表"、rubric 该渠道的 signals），不给分数和排名，按量表重打计分的… | cro-and-experimentation/04、growth-strategy/48；部分课程没讲（Claude 规则，待找课） |

### 第 5 步：测之前算账

- skill：`growth-feasibility`
- 输入：入围渠道
- 输出：一页账：最高可接受获客成本、含工时获客成本、每月测试预算

| 小步 | 做什么 | 课程依据（课程目录/讲号） |
|---|---|---|
| F09 假设率表和粗算 | 先建 04_model/assumed_rates.csv（列 rate_id, 名称, 低, 中, 高, 来源, 定值步骤；中档值，来源写依据，定值步骤写 11；第 11 步只改值并按新值重算粗算行）。本季测试和下季候选的渠道各算一行账（一页表，开测前拿去和业主讨论，不是精确预测）：① 最高可接受… | growth-strategy/29、growth-strategy/28；部分课程没讲（Claude 规则，待找课） |

### 第 6 步：少测几个、定期限和合格线

- skill：`growth-channel-ops`
- 输入：本季测试渠道
- 输出：测试卡：目标和假设、预算（标估计）、成功标准、每月获客成本目标、停线

| 小步 | 做什么 | 课程依据（课程目录/讲号） |
|---|---|---|
| C04 第 2 节 目标和假设 | 增长渠道写测试卡前半：**目标**（为什么测这个渠道）、**假设**（四段式："因为（已有证据）→ 我们在这个渠道试什么 → 预期谁的什么行为变化 → 用什么衡量"）、**测试时长**（1–3 个月，含启动、学习和购买周期；第几个月看什么按期限列，"第 2、3 个月"只是课程举例）。成交周期比测试期… | growth-strategy/28、strategic-research-experimentation/10；部分课程没讲（Claude 规则，待找课） |
| C11 第 9 节 投入 | 我们和业主各自每周几小时；**预算和资源**：预算栏必填。每月测试预算直接抄第 10 步 F09 那行账（广告费 + 工时成本，同一个数），标"估计"，写依据（对手或行业数据、平台公开价、工时 × 时薪）和把握度高 / 中 / 低，测完用真实花费替换；金额、依据、把握度写在"## 给业主的说明"的"… | growth-strategy/29、plan-validate-and-scale-your-ppc-campaigns/16、growth-strategy/28；部分课程没讲（Claude 规则，待找课） |
| C12 第 10 节 衡量和过线 | 增长渠道写 **成功标准**（开测前写死，主指标一个、次要一两个，按阶段分）、**每月获客成本目标**（期限几个月就列几个月，每月一个含工时获客成本目标；成交周期比测试期长时改成每月单条合格线索成本目标；最后一个月接近最高可接受获客成本且在下降的算"再测一轮"，不算失败）、**阶段基准**（每月主指… | strategic-analytics-framework-ga4/03、growth-strategy/28、growth-strategy/29、fix-abm-measurement-funnel-attribution-and-outcome-modeling/02、b2b-experimentation-overlooked-growth-lever/01、cro-agency-masterclass/11、growth-strategy/26、borrowed-attention-winning-pipeline-zero-click-environment/01、brand-strategy/04、align-sales-marketing-and-leadership-b2b/02；部分课程没讲（Claude 规则，待找课） |
| C13 第 11 节 停线和结果处理 | **结果怎么处理** 写成表：高于、达标、低于各做什么（加码 / 再测一轮 / 换打法 / 停）。达到事先写好的成功标准 = 转成常规渠道（不再算测试），再排下一个测试；从小额测试进入正式投入前，同一结果复验一次；先导指标明显不行就停。同测两个渠道时，第 6 周（课程例子）看哪个潜力大，集中到那一个… | growth-strategy/28、experimentation-led-gtm/03、advanced-experimentation-masterclass/05、b2b-experimentation-overlooked-growth-lever/01、growth-strategy/29、brand-strategy/04、growth-strategy/26 |

### 第 7 步：长短搭配、互相带

- skill：`growth-feasibility`
- 输入：排名和测试卡
- 输出：组合检查、循环设计、季度复盘规则

| 小步 | 做什么 | 课程依据（课程目录/讲号） |
|---|---|---|
| F08 组合检查 | （不改结论，写进报告）： - 获客渠道最终 3–4 个； - 一进一出； - 长期和短期都要有，不定比例；刚起步、还在验证的偏短期测试，有稳定增长后再加长期； - 新兴和成熟搭配（比风险、成本、竞争、数据量四项），不全押新兴；分销类渠道（电商平台、批发）当一个大渠道配资源； - 先有线性渠道拿到动力… | growth-strategy/27、growth-strategy/29、growth-strategy/24；部分课程没讲（Claude 规则，待找课） |
| F08a 循环设计 | （原第 10 步 C12，写 05_channels/loops.md，第 11 步画模型时读）：开头引用 growth-hangouts 的 hangout_map.md（有就引用，不重写；没有才按 F01 三个桶写一张，每处记规模和免登录能不能看到）；每个循环按四步写（新用户看到产出 → 体验 … | growth-strategy/25、growth-strategy/24、growth-strategy/30、growth-strategy/27 |
| F12 复盘规则 | 每季度按"加码 / 疲软 / 白费时间 / 新想法"四个桶复盘；下季候选在复盘时决定进不进。季度复盘由第 19 步做；原第 10 步 C13 的"加码 / 维持 / 停 / 换"是同一组桶的叫法，写进报告最后一节和 loops.md 末节 | b2b-gtm-strategy-get-10m-arr/07、growth-strategy/27 |

## 用到的课程（按课、讲排）

原文在本机 `D:/korey_seo/scratch_offload/cxl_1209/courses/<课程目录>/<讲号>_*.transcript.txt`（视频逐字稿）或 `.page.txt`（只有页面）。课程原文是 CXL 付费内容，不放进本仓库；有 CXL 账号的可以点下表链接看原课。

| 课程目录 | 讲 | 这一讲（CXL 页面，要 CXL 账号） | 用在哪些小步 |
|---|---|---|---|
| advanced-experimentation-masterclass | 05 | [Documentation and Communication](https://app.cxl.com/overview/documentation-and-communication/learn) | 6·C13 |
| align-sales-marketing-and-leadership-b2b | 02 | [Why alignment matters](https://app.cxl.com/session/why-alignment-matters/learn) | 6·C12 |
| b2b-demand-generation-fix-your-b2b-playbook | 03 | [Targeting Research on LinkedIn](https://app.cxl.com/overview/targeting-research-linkedin/learn) | 4·F05 |
| b2b-experimentation-overlooked-growth-lever | 01 | [B2B Experimentation - The overlooked growth lever](https://app.cxl.com/module/b2b-experimentation-overlooked-growth-lever/learn) | 6·C12、6·C13 |
| b2b-gtm-strategy-get-10m-arr | 03 | [Channel discovery with the ICP Hangout Hero](https://app.cxl.com/session/channel-discovery-icp-hangout-hero/learn) | 2·H3、2·H6、3·F01 |
| b2b-gtm-strategy-get-10m-arr | 07 | [Marketing portfolio review cycle](https://app.cxl.com/session/marketing-portfolio-review-cycle/learn) | 4·F04、4·F07、7·F12 |
| borrowed-attention-winning-pipeline-zero-click-environment | 01 | [Borrowed attention: Winning pipeline in a zero-click environment](https://app.cxl.com/module/borrowed-attention-winning-pipeline-zero-click-environment/learn) | 3·F02、6·C12 |
| bottom-funnel-seo-strategies-win-tough-niches | 04 | [How to win in your niche](https://app.cxl.com/overview/how-win-your-niche/learn) | 4·F05a |
| brand-strategy | 04 | [Creating a brand plan](https://app.cxl.com/overview/creating-brand-plan/learn) | 6·C12、6·C13 |
| build-mental-availability-brands-and-zero-click-behaviour | 07 | [Use triggers to end up in your ICP’s shortlist](https://app.cxl.com/overview/use-triggers-end-your-icps-shortlist/learn) | 1·N00b |
| build-optimized-b2b-content-funnels-ai | 06 | [Design thought leadership and AI-only audience insights](https://app.cxl.com/session/design-thought-leadership-and-ai-only-audience-insights/learn) | 2·H1 |
| buyer-research-and-cro-tactics-work-ai-search | 01 | [Buyer research and CRO tactics that work with AI search](https://app.cxl.com/module/buyer-research-and-cro-tactics-work-ai-search/learn) | 1·N00b、2·H2 |
| capture-demand-identifying-content-gaps-ai | 01 | [Capture demand by identifying content gaps with AI](https://app.cxl.com/module/capture-demand-identifying-content-gaps-ai/learn) | 2·H2 |
| cro-agency-masterclass | 11 | [Working with low volume clients](https://app.cxl.com/session/working-low-volume-clients/learn) | 6·C12 |
| cro-agency-masterclass | 17 | [Strategy, mission, and leadership](https://app.cxl.com/session/strategy-mission-and-leadership/learn) | 4·F07 |
| cro-and-experimentation | 04 | [Managing ideas](https://app.cxl.com/session/managing-ideas/learn) | 4·F05、4·F07a |
| experimentation-led-gtm | 03 | [Minimum Viable Sprint (MVS) Framework](https://app.cxl.com/session/minimum-viable-sprint-mvs-framework/learn) | 6·C13 |
| fix-abm-measurement-funnel-attribution-and-outcome-modeling | 02 | [Why ABM measurement breaks and what to fix first](https://app.cxl.com/session/why-abm-measurement-breaks-and-what-fix-first/learn) | 6·C12 |
| growth-strategy | 11 | [Get Real Customer Insights From Product-Market Fit Interviews](https://app.cxl.com/session/get-real-customer-insights-product-market-fit-interviews/learn) | 1·N01、2·H1、2·H2 |
| growth-strategy | 12 | [Finding Message-Market Fit](https://app.cxl.com/session/finding-message-market-fit/learn) | 1·N01 |
| growth-strategy | 24 | [Identifying potential channels](https://app.cxl.com/session/identifying-potential-channels/learn) | 1·N00、1·N01、2·H1、3·F01、3·F02、3·F03、7·F08、7·F08a |
| growth-strategy | 25 | [Types of acquisition loops](https://app.cxl.com/session/types-acquisition-loops/learn) | 3·F03、7·F08a |
| growth-strategy | 26 | [Brand vs growth channels](https://app.cxl.com/session/brand-vs-growth-channels/learn) | 3·F03、4·F05、4·F07、6·C12、6·C13 |
| growth-strategy | 27 | [Prioritizing growth channels](https://app.cxl.com/session/prioritizing-growth-channels/learn) | 4·F04、4·F05、4·F06、4·F07、7·F08、7·F08a、7·F12 |
| growth-strategy | 28 | [Testing framework for new channels](https://app.cxl.com/session/testing-framework-new-channels/learn) | 4·F05、5·F09、6·C04、6·C11、6·C12、6·C13 |
| growth-strategy | 29 | [Test before you invest: Use the LEAP Framework](https://app.cxl.com/session/test-you-invest-use-leap-framework/learn) | 4·F04、4·F05、4·F07、5·F09、6·C11、6·C12、6·C13、7·F08 |
| growth-strategy | 30 | [Diving deeper into referral](https://app.cxl.com/session/diving-deeper-referral/learn) | 7·F08a |
| growth-strategy | 48 | [Building up a growth process step-by-step](https://app.cxl.com/session/building-growth-process-step-step/learn) | 4·F05、4·F07a |
| landing-page-optimization | 05 | [Awareness Levels and Conversion Goals](https://app.cxl.com/overview/awareness-levels-and-conversion-goals/learn) | 1·N01 |
| plan-validate-and-scale-your-ppc-campaigns | 03 | [Questions to assess paid media feasibility](https://app.cxl.com/session/questions-assess-paid-media-feasibility/learn) | 4·F05 |
| plan-validate-and-scale-your-ppc-campaigns | 08 | [B2B Lead Gen Example](https://app.cxl.com/session/b2b-lead-gen-example/learn) | 2·H7 |
| plan-validate-and-scale-your-ppc-campaigns | 16 | [Don't play if you're not willing to lose](https://app.cxl.com/session/dont-play-if-youre-not-willing-lose/learn) | 4·F04、6·C11 |
| sales-copywriting-product-messaging | 02 | [Introduction to Message-Mining](https://app.cxl.com/overview/introduction-message-mining/learn) | 2·H4 |
| sales-copywriting-product-messaging | 04 | [Crafting Effective Unique Value Propositions](https://app.cxl.com/overview/crafting-effective-unique-value-propositions/learn) | 1·N00 |
| strategic-analytics-framework-ga4 | 03 | [Tips from other CXL instructors](https://app.cxl.com/overview/tips-other-cxl-instructors/learn) | 6·C12 |
| strategic-research-experimentation | 10 | [Generating Test Ideas from Research Data](https://app.cxl.com/overview/generating-test-ideas-research-data/learn) | 6·C04 |
| unique-positioning-agencies | 05 | [Exercise: What are your Jobs-to-be-Done?](https://app.cxl.com/session/exercise-what-are-your-jobs-be-done/learn) | 1·N01 |
| unique-positioning-agencies | 07 | [Exercise: Map your Alternatives](https://app.cxl.com/session/exercise-map-your-alternatives/learn) | 1·N01 |
| unique-positioning-agencies | 14 | [Why "Niching Down" Is a Trap](https://app.cxl.com/session/why-niching-down-trap/learn) | 1·N00b |
| unique-positioning-agencies | 15 | [The Segment Attributes Framework](https://app.cxl.com/session/segment-attributes-framework/learn) | 1·N00b |
| unique-positioning-agencies | 16 | [Exercise: Find your struggles](https://app.cxl.com/session/exercise-find-your-struggles/learn) | 1·N00b |
| unique-positioning-agencies | 18 | [Exercise: Find your RAGE](https://app.cxl.com/session/exercise-find-your-rage/learn) | 1·N00b |
| using-ai-audience-research-and-social-listening | 01 | [Using AI for audience research and social listening](https://app.cxl.com/module/using-ai-audience-research-and-social-listening/learn) | 2·H2、2·H4 |
| validate-scale-your-linkedin-ads | 08 | [Audience and Cost Management - Part](https://app.cxl.com/session/audience-and-cost-management-part-1/learn) | 4·F05 |

## 现状（2026-12-24）

- 7 大步都已写进 skill，8 个 skill 的引语检查、9 个脚本自测、酒店管理第 1–5 步试跑都通过；Fable 独立复核一轮，要改的 6 条已改。
- 服装外贸、机械外贸、建筑商只跑了第 1 步；第 6、7 步只改了说明，还没出过测试卡。
- 本仓库是 growth_ops 工作区 `feat/channel-flow-1223` 分支的快照，只含这套 skill 和示例，不含客户资料。
- 检查脚本 `tools/quote_check.py` 按本机课程路径 `D:/korey_seo/scratch_offload/` 核对引语，换机器要改 `ROOT`。
