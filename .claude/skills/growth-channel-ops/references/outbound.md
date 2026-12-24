---
handbook: outbound
channels: [abm, email, partners, referral, affiliate]
written: 2026-12-13
basis_abm: [课程, 课程, 课程, 课程, 部分课程, 课程, 部分课程, 课程, 部分课程, 部分课程, 部分课程, 部分课程, 部分课程, 课程, 没有课]
basis_email: [课程, 部分课程, 课程, 课程, 课程, 课程, 课程, 部分课程, 部分课程, 部分课程, 部分课程, 课程, 部分课程, 课程, 没有课]
basis_partners: [课程, 部分课程, 部分课程, 课程, 部分课程, 课程, 课程, 部分课程, 部分课程, 部分课程, 部分课程, 部分课程, 部分课程, 部分课程, 没有课]
basis_referral: [课程, 课程, 课程, 部分课程, 部分课程, 部分课程, 课程, 部分课程, 部分课程, 部分课程, 部分课程, 部分课程, 部分课程, 部分课程, 没有课]
basis_affiliate: [课程, 部分课程, 部分课程, 部分课程, 部分课程, 没有课, 部分课程, 没有课, 部分课程, 部分课程, 部分课程, 没有课, 没有课, 部分课程, 没有课]
---

# 触达与关系手册：定向开发 + 邮件订阅和通讯 + 合作伙伴 + 客户转介绍 + 联盟和佣金推荐（一本五章）

内部笔记，不给客户。A 章 = 定向开发（channel_id `abm`，一对一的销售邮件、外联邮件也算这里），B 章 = 邮件订阅和通讯（`email`，只算有许可的名单），C 章 = 合作伙伴（`partners`），D 章 = 客户转介绍（`referral`）。2026-12-14 补 E 章 = 联盟和佣金推荐（`affiliate`，按成交付佣金的第三方推荐，增长渠道）。短信和 WhatsApp 群发同属许可名单渠道，按 B 章做（第 10 步 rubric 把它们并进邮件那一行）。小节按 growth-channel-ops 的 15 节骨架排，标题后写依据强弱，front matter 的 `basis_<channel_id>` 按 1–15 节记同样的值。

起点是 `growth-feasibility/references/abm.md`、`social_owned.md` 第 7、8 节、`channel_conditions.md` 第 17、19、20 节，引语已回原文重核（2026-12-13）。来源要点：

- 定向开发的课（`abm-get-roi-6-weeks`、`fix-abm-measurement-funnel-attribution-and-outcome-modeling`、`use-ai-abm-list-building-and-outreach`、`build-all-bound-marketing-engine`）几乎全是 B2B 软件和服务公司的例子，讲的是"点名一小批账户、多渠道个性化推进"，不是群发冷邮件。冷邮件本身（域名预热、送达率）课里几乎没讲，下面标"待找课"。`use-ai-abm-list-building-and-outreach`、`build-all-bound-marketing-engine` 的多数课只有页面文字，引语标"（页面）"。
- 邮件的课是 `email-marketing-fundamentals`（Jessica Best，B2B 和通用）加 `klaviyo`（电商邮件平台官方学院，只有页面）。
- 合作的课是 `partner-customer-marketing`，例子几乎全是软件公司和家装行业；酒店、本地服务的合作课程里没有。
- 转介绍的课是 `growth-strategy/30`（Heights 前增长负责人，英国例子），Klaviyo 一份页面补充。
- 业主 LinkedIn 流程的 KB 卡片在 `D:/korey_seo/kb/cards/dm-linkedin`，来自网络研讨会和从业者分享（卡片标 speaker_claim），不是课程库，下面只写卡片名，不放引语。

**红线（四章都按这个写）**：外联、邮件、连接请求、给伙伴的消息都只写到草稿；发送、点发布由业主本人做（publish 硬停）。我们不私信、不加人、不点连接、不替业主登录邮件平台或 LinkedIn（login 硬停）。这是业主规则，优先于课程里讲的自动化和群发：KB 卡片 li-owner-drafts-only。付费工具、广告、邮件平台订阅都是 money 硬停，先报价写进 owner_queue。

**品牌渠道的字段**：邮件和合作伙伴在可行性量表里是品牌渠道，第 2、10、11 节用品牌版字段（**目标**、**衡量指标**、**基线**、**复查节点**、**结果怎么处理**、**预算和资源**、**怎么做**）；定向开发和转介绍是增长渠道，用增长版字段（**目标**、**假设**、**测试时长**、**成功标准**、**阶段基准**、**粗算**、**结果怎么处理**、**怎么测**）。品牌渠道和增长渠道指标不同：`growth-strategy/26 "Brand and growth have their own KPIs."`；品牌渠道要另外测：`growth-strategy/28 "they should be tested in a different way"`。

---

## A 章：定向开发（abm）

### 1. 结论和角色（课程）

- 开头照抄第 10 步该行：三个计分项、总分、结论、资源参考分（顺序同第 10 步报告）；角色 = 增长渠道。适用对象是公司里的一群人，不是个人冲动消费：`abm-get-roi-6-weeks/01 "Alliance marketing, sales and customer success teams around a set of shared target accounts."`。
- 门槛（任一不满足先不做）：买家是个人消费者（B2C）时 fail：`sales-marketing-leadership-and-25-revenue-gap/01 "it doesn't work in a b2c context"`；还没有产品市场匹配时 wait：`abm-roi-getting-started-and-seeing-results/01 "ABM is for companies that have found product market fit."`；没人专门负责时 wait：`abm-get-roi-6-weeks/01 "Second, is a lack of dedicated resources."`。
- 合同额：课程讲适合平均合同额约 5 万美元的业务（`sales-marketing-leadership-and-25-revenue-gap/01 "a fifty thousand dollar average contract value"`）；免费材料更细：`free/art_userled-is-abm-right/00 "Below $30k ACV, the cost-per-account of running ABM rarely pays back."`。合同额只影响打分，不当门槛，因为本渠道含业主一对一外联，不只是 ABM 项目（第 10 步 F08 的取舍）。
- 归类：一对一的销售邮件、外联邮件算增长渠道、归本章，不算 B 章：`growth-strategy/26 "more than, for example, sales emails"`。和 `linkedin`、`email` 共用名单、话术、追踪表时第 1 节写明，下季新增的工时按少算（课程没讲：第 10 步 F08 组合检查的共用规则）。
- 触达由业主本人发出，我们只写名单和草稿（课程没讲：profile 红线、业主 2026-12-07 草稿只进输入框）。

### 2. 目标和假设（课程）

- **目标**写"为什么测这个渠道"：`growth-strategy/28 "Why are you testing this channel?"`；看销售关心的结果，不是线索量：`abm-get-roi-6-weeks/03 "target account engagement, sourced pipeline, account relationship expansion, and ultimately closed one revenue"`。
- **假设**四段式："因为（已有证据）→ 我们对哪批账户试什么 → 预期谁的什么行为变化 → 用什么衡量"：`strategic-research-experimentation/10 "There are four main parts to every hypothesis."`。证据优先用第一方数据（老客户、询盘、活动名单、已输单）；第一个项目从已认识你的账户开始，不从陌生账户开始：`abm-get-roi-6-weeks/10 "there is an exponentially higher likelihood that they already know you exist"`、`abm-get-roi-6-weeks/02 "it's likely better to start with Pipeline or customers"`。没有第一方数据时，假设改写成"因为买家公开说过……（第 4 步原话编号）"，并在第 3 节写明走路线 B。
- **测试时长**：课程之间不一致：渠道测试课讲 1–3 个月（`growth-strategy/28 "Are you going to give it one, two, three months?"`），ABM 课讲规划 4–6 周加落地 3–5 个月（`abm-get-roi-6-weeks/09 "roughly a four to six week planning process"`、同课 `"three to five month implementation process"`）。选法：测试卡只测一个细分、3 批外联，时长 3 个月（含 2–3 周预热），第 2、3 个月两个节点；第 3 个月只看互动信号：`free/art_userled-is-abm-right/00 "Plan for engagement signals by Month 3 and full ROI by Month 9–12."`。完整回报要 9–12 个月，写进第 10 节"阶段基准"。这个取舍写进 decisions。

### 3. 受众和现状（课程）

- 先看成交数据再定画像：最近成交客户的行业、规模、联系人职位；理想画像（往前看）和最佳画像（往回看）重叠时信心最高：`fix-abm-measurement-funnel-attribution-and-outcome-modeling/07 "ICP tells you where to go, and BCP tells you what has already worked."`。想象的画像常和成交数据不一致（讲师的客户例子，68% 的主联系人是总监级）：`use-ai-abm-list-building-and-outreach/00 "68% of opportunities that closed and became customers"`。
- 内部取证：问销售、市场、客户成功"你当时怎么知道这个账户该联系了"：`abm-get-roi-6-weeks/03 "Talk to your salespeople, your marketing team, your customer success folks."`。
- 第一方数据盘点：客户库、询盘、活动名单、网站访客、已输单：`abm-get-roi-6-weeks/03 "Your existing lists and campaign data hold a ton of potential"`。写成表：来源、条数、能不能用（业主是否同意被联系）。
- 没有第一方数据时走路线 B（外部取证）：关键词里的高意向搜索人群、同行影响者的受众、LinkedIn 近期活跃的人：`build-all-bound-marketing-engine/06 "Filtering for active LinkedIn users to maximize your outreach shot"`（页面）。
- 同行在这个渠道怎么做：引第 5 步竞品表；大多数人每天都在收冷触达：`build-all-bound-marketing-engine/09 "Almost everyone on LinkedIn receives unsolicited outreach every day."`（页面）。
- 现状列：名单现有账户数、有第一方数据的账户数、已输单数、有专人跟进吗（后两项是业主事实，进 owner_queue）。

### 4. 选点（课程）

选点 = 账户名单（点名到具体公司和职位）。写成表：账户（原文公司名）、层级、触发、联系人职位、名单来源。每个账户要能追到第一方数据、公开名录或第 4、5 步产出；完整方案至少 5 个账户。

- 起点用第一方数据，不用买来的陌生名单：`abm-get-roi-6-weeks/03 "Your existing lists and campaign data hold a ton of potential"`；不用销售心愿单：`abm-get-roi-6-weeks/01 "The sales wish list is generally full of cool logos"`。
- 有成交数据（路线 A）：成交客户至少约 20 个才值得用 AI 找规律：`use-ai-abm-list-building-and-outreach/00 "you want to have at least 20 customers at a minimum"`；把画像信号转成筛选条件：`use-ai-abm-list-building-and-outreach/05 "Consolidate the remaining insights into 6–10 clear ICP signals."`（页面）；第一版相似名单拉 50–150 个：`use-ai-abm-list-building-and-outreach/08 "Pull 50–150 matching accounts."`（页面）。
- 没有成交数据（路线 B）：起步窄，一个职位加一个细分，再叠加最近 90 天发过帖的活跃度：`build-all-bound-marketing-engine/10 "posted on LinkedIn in last 90 days"`（页面）；名单 1,000–2,000 人：`build-all-bound-marketing-engine/10 "Adjust filters until the list reaches 1,000–2,000 prospects."`（页面）。
- 外联本身没有最小受众，一对一也可以：`abm-get-roi-6-weeks/06 "for an outbound program, there's no minimum viable audience"`；配广告预热才要最小受众（LinkedIn 至少 300 个匹配联系人：`abm-get-roi-6-weeks/06 "at least 300 matched contacts"`）。
- 分层：按分数分 T1、T2、T3，阈值按名单自己定：`use-ai-abm-list-building-and-outreach/11 "Define thresholds for T1, T2, T3 (e.g., top 15% = T1)."`（页面）。AI 输出要抽查：`use-ai-abm-list-building-and-outreach/00 "I definitely recommend validating."`；名单要让销售逐个验证：`abm-get-roi-6-weeks/01 "vetted and validated across marketing, sales, customer success, and finance"`。
- 第一次别陷进反复调名单：`abm-get-roi-6-weeks/01 "focus less on the specific target accounts and more on account progression"`。
- 名单只在公开页和平台内筛选和查看，不导出、不爬取（KB 卡片 li-icp-offer-lists 的业主规则注）；公开名录列名单即可（第 10 步 probe）。

### 5. 设置清单（部分课程）

每条写谁做、事实编号或"待业主给"；要业主登录的进 owner_queue（login）。

- 追踪表一张：账户、层级、触发、阶段、外联批次、发送数、接受率、回复率、备注：`build-all-bound-marketing-engine/00 "Track early outreach performance so you can decide what to keep, improve, or stop"`（页面）。
- 触发清单：先审已有系统（集成 → 自动化 → 联系人、公司、商机属性 → 过去的营销活动 → 看板），特别看自定义属性：`abm-get-roi-6-weeks/03 "pay special attention to custom properties."`。外部触发（招聘、融资、人事变动、技术栈变化）：`fix-abm-measurement-funnel-attribution-and-outcome-modeling/07 "The point is that triggers help you answer why now."`。
- 落点页要选能追踪的：`abm-get-roi-6-weeks/06 "you cannot standardly track on a third party website the engagement levels"`；落点页由第 15 步 `landing_spec.md` 给。
- 工具后买：先人工跑通：`abm-get-roi-6-weeks/09 "Prove the concept and then invest in the right tooling to scale it."`；数据补全工具按积分计费，先小批试：`use-ai-abm-list-building-and-outreach/00 "It's a credit based system."`。买不买、买哪个是 money 硬停，先报价。
- 邮件外联的合规设置（发件人身份、退订、物理地址）见 B 章第 5 节：`email-marketing-fundamentals/02 "you have to have a working opt out mechanism"`。
- 发件域预热、冷邮件送达率、每日发送上限：课程没讲：Claude 规则（待找课），找课关键词：cold email deliverability domain warm-up; outbound email sending limits per mailbox; B2B cold email setup。没学到之前，邮件外联先只出草稿，由业主从自己的正常邮箱一封封发，不批量。

### 6. 内容和信息（课程）

- 说对方的问题，不说自己：`find-right-topics-get-higher-outbound-reply-rates/01 "if you want to sell to me, don't tell me about you"`；开场的钩子是关键：`find-right-topics-get-higher-outbound-reply-rates/01 "a hook is a hook"`。
- 早期阶段不上产品信息，先建立问题和痛点：`abm-get-roi-6-weeks/06 "don't come in with product specific messaging at awareness or initial engagement stage"`。
- 优惠的写法：结果 + 受众 + 低门槛的下一步：`build-all-bound-marketing-engine/13 "Write three offers using the format result + audience"`（页面）。写三个，让业主挑。
- 各阶段、各角色内容不同；先从历史上阻挠成交的角色写起：`abm-get-roi-6-weeks/09 "I'd recommend starting with those that have historically been blockers of your deals."`；对高管直接推销常适得其反：`build-all-bound-marketing-engine/11 "Why pitching the C-suite directly is often a mistake"`（页面）。
- 信息要前后一致，否则好名单"死在渠道里"：`use-ai-abm-list-building-and-outreach/00 "that gold really dies in the channel"`。AI 写初稿，核心信息由人把关：`build-all-bound-marketing-engine/14 "AI assists analysis but core messaging should remain"`（页面）。
- 证明材料要有真实案例才引：`abm-get-roi-6-weeks/09 "Then back these use cases with real world case studies."`；没有可公开的案例就不写，不编（课程没讲：CLAUDE.md 第 3 节通用红线 1）。事实只引事实表编号。
- 观察句里的事实必须是从对方公开页面看到的（KB 卡片 li-dm-observation-question 的限制注）。

### 7. 渠道内的做法（部分课程）

- **顺序**：先预热再外联，让对方至少"听过你"：`abm-get-roi-6-weeks/06 "start ad programming one to two weeks before you start outbound"`；另一门课的版本是 2–3 周：`build-all-bound-marketing-engine/09 "outreach should start after at least 2–3 weeks of exposure."`（页面）。两门课不一致，取短的（1–2 周）。预热广告是付费，money 硬停；没有预算时跳过预热，改成"先在业主 LinkedIn 上评论对方的内容两周，再写附言"（做法来自 KB 卡片 li-engage-before-connect，业主流程；课程没讲没广告时怎么预热：Claude 规则（待找课），找课关键词：ABM without ads warm up; social selling before outreach）。
- **序列**：3 条消息，第 1 条只讲优惠，第 2 条补背景和证据，第 3 条问一个容易回答的小问题；不要太早要会议：`build-all-bound-marketing-engine/15 "Does it avoid asking for a meeting too early?"`（页面）、`abm-get-roi-6-weeks/02 "We have rarely seen this work."`。
- **LinkedIn**：附言不推销（KB 卡片 li-connect-note-templates），第一条私信是一句针对对方的观察加一个开放式问题（li-dm-observation-question），前几条以帮忙为目的（li-dm-help-not-pitch）；跟进到上限仍没回就停，改为评论让他看到你（li-followup-ghosted-engage）。这些全部由业主本人发，我们只写草稿；LinkedIn 用户协议禁止机器人发消息，课程里讲的外联自动化工具我们不用（业主规则优先：KB 卡片 li-owner-drafts-only）。课程也提醒自动化有账号安全上限：`build-all-bound-marketing-engine/08 "Managing LinkedIn automation limits for long-term account safety"`（页面）。
- **已有关系的打法**（有第一方数据时优先）：已输单再激活，只选"过去一年内、输单超 6 个月"的账户，信息围绕"变了什么"：`abm-get-roi-6-weeks/08 "we only targeted closed-lost deals within the past year, and more than six months old"`、`abm-get-roi-6-weeks/08 "Always tie your outreach to something meaningful that has shifted since the last conversation."`；先用已有渠道，之后再扩：`abm-get-roi-6-weeks/02 "focus on existing channels you already have running and have proven success with"`。
- **每个打法按四个 D 设计**（数据、分发、目的地、方向）：`abm-get-roi-6-weeks/02 "These four components are data, distribution, destination and direction."`；阶段：认知 → 初步互动 → 有意义互动 → 合格账户 → 商机：`abm-get-roi-6-weeks/02 "First is awareness, then it's initial engagement, and then it's meaningful engagement"`。
- 邮件外联：具体做法课程没讲（见第 5 节待找课）；合规按 B 章第 12 节。
- 名单别用在冷名单上烧光：`build-all-bound-marketing-engine/04 "This approach helps you avoid burning through your total addressable market with spammy cold outreach."`（页面）。

### 8. 节奏（课程）

- 课程自带的规划节奏：第 1–2 周受众与信息分析：`abm-get-roi-6-weeks/10 "In the first two weeks your focus will be on audience and messaging analysis."`；第 3–4 周渠道与运营：`abm-get-roi-6-weeks/10 "In weeks three and four, you'll shift your focus to channel strategy and operations."`；第 5 周出方案框架：`abm-get-roi-6-weeks/10 "you should have 80% of the program framework"`；第 6 周定稿。
- 方案的 90 天分周表：第 1–2 周盘点第一方数据、定画像和触发；第 3–4 周建名单（T1 至少 5 个）、写序列草稿、建追踪表；第 5–6 周业主验证名单、定稿；第 7–12 周分 3 批外联（每批 1–2 周，每批后看接受率和回复率再改下一批）。第 7–12 周的批次拆法是推断，课程只讲"预热 + 外联若干批次"：`build-all-bound-marketing-engine/04 "The 60-day implementation timeline for the marketing engine."`（页面）（推断）。
- 复盘节奏：运营指标每周、结果趋势每月、深入分析每季度：`fix-abm-measurement-funnel-attribution-and-outcome-modeling/02 "weekly for operational metrics, monthly for outcome trends, quarterly for deeper analysis"`。
- 交给 growth-weekly：每周的名单更新和序列草稿；不接 growth-daily-social（课程没讲：现有分工）。

### 9. 投入（部分课程）

- 要专人加销售配合：`abm-get-roi-6-weeks/01 "you need to reset expectations."`；时间也算成本：`growth-strategy/29 "Time is money, too."`。
- 课程没有给人月数，只有一个人做过的讲师自述；我们每周约 2–3 小时（写名单、草稿、周报），业主每周约 1–2 小时（验证名单、改草稿、自己发、跟进回复）：课程没讲：Claude 规则（待找课），找课关键词：ABM program hours per week small team; outbound prospecting time per week。
- 预算：预算写估计（标依据和把握度，测完换真实花费，见 SKILL.md C11）；预热广告、数据工具、邮件工具要客户定，money 硬停（课程没讲：业主 2026-12-23 预算写估计，替换 2026-12-11"方案不定预算"）。课程里的参照：视频预热测试每周 100 美元（页面，讲师工作簿）：`build-all-bound-marketing-engine/11 "Set budget allocation: 95% reach, 5% conversion."`（页面）。
- 不要先花大钱买技术：`abm-get-roi-6-weeks/01 "purchasing about 200 K in tech that should function as your easy button"`。

### 10. 衡量和过线（部分课程）

- **成功标准**开测前写死，按阶段分，不全用会议数：`fix-abm-measurement-funnel-attribution-and-outcome-modeling/04 "the plays that create engagement should be defined by engagement metrics."`；认知阶段不用会议数评：`fix-abm-measurement-funnel-attribution-and-outcome-modeling/10 "not the right measurement to focus awareness level programming on meetings booked"`。主指标一个（外联阶段 = 正向回复数；整份名单回复率），次要一两个（接受率、有意义互动账户数）。
- 标准前先预测：`strategic-analytics-framework-ga4/03 "make these predictions before the campaign starts"`。别想追踪所有：`fix-abm-measurement-funnel-attribution-and-outcome-modeling/06 "one of the biggest mistakes is trying to track everything."`；先导指标选 3–5 个：`fix-abm-measurement-funnel-attribution-and-outcome-modeling/02 "Pick 3 to 5 leading indicators that show progress before revenue"`。
- **阶段基准**：第 2 个月到 X，第 3 个月到 Y：`growth-strategy/29 "after 2 months we expect X, after 3 months Y"`；账户少，量小，不做显著性检验，用先导指标、业主的定性反馈、前后对比互证（变化 20% 以上才当作改动带来的：`cro-agency-masterclass/11 "If it's 20% or more, it's probably because because of you"`）。
- **过线值的参照区间**（都是讲师或页面的宣称，没有独立验证，不当通过线，只作预期区间）：整份名单 10% 回复是最低可接受线：`find-right-topics-get-higher-outbound-reply-rates/01 "minimum acceptable."`（前文"if 10% of all of the contacts are replying"）；普通冷外联约 3% 回复：`build-all-bound-marketing-engine/08 "Standard cold outbound yields a 3% reply rate"`（页面）；连接接受率基准 38%：`build-all-bound-marketing-engine/11 "Benchmark campaigns against a 38% connection accept rate"`（页面）。我们的过线值用第 11 步 `assumed_rates.csv` 粗算，标"估计"。
- **粗算**倒推：要几个合格商机，往回推每级合格率：`fix-abm-measurement-funnel-attribution-and-outcome-modeling/10 "then we need 1,000 offer page visits to get 100 meetings"`（讲师的演示数字，是假设值）。
- 合格商机三问（对的买家、明确下一步、有预算或理由）：`fix-abm-measurement-funnel-attribution-and-outcome-modeling/10 "So question number one, is it a qualified opportunity."`。
- 名单切片别太细：`fix-abm-measurement-funnel-attribution-and-outcome-modeling/12 "you don’t want to segment so much that the sample sizes get too small"`。

### 11. 停线和结果处理（部分课程）

- **结果怎么处理**写成表：高于、达标、低于各做什么：`fix-abm-measurement-funnel-attribution-and-outcome-modeling/06 "if the metrics are above target, at target, or below target"`。高于 = 加第 2 个细分，再测一轮；达标 = 再测一批；低于 = 先查名单还是信息（见下）。
- 同一结果两次才算赢：`experimentation-led-gtm/03 "hit success twice before you declare a win"`；一次测试定不了生死：`growth-strategy/29 "One test doesn't determine whether a channel works for you."`。
- 低于线时先换信息，再换名单：回复率低先换钩子（课程里钩子可以先在内容上测：`find-right-topics-get-higher-outbound-reply-rates/01 "a hook is a hook"`），名单里回复集中在哪个职位就收窄到哪个；改大处，不在末端调小参数：`experimentation-led-gtm/18 "We want to make big changes first"`。
- 先导指标明显不行时不一定停，先退一步做大改再测（`growth-strategy/28 "really take a step back and make major improvements"`），大改后仍明显不行才停：`b2b-experimentation-overlooked-growth-lever/01 "also pull the plug"`；不要只看回复率，它会烧市场、伤名声：`find-right-topics-get-higher-outbound-reply-rates/01 "Reply rate is a trap, burns through your market, creates reputation damage."`。
- 平台警告、限制、连接通过率持续偏低（业主流程规定低于 20% 就停）立刻停（业主规则，KB 卡片 li-owner-invite-guardrails，40/100/20% 是业主流程设定，不是平台公布的限额）。
- **怎么测**想法清单：第一招不灵换哪招：换细分 → 换钩子 → 换触点组合（邮件加 LinkedIn 评论）→ 已输单再激活。把各方面都列进去、测期内都试到（`growth-strategy/28 "you've really tried all the different areas"`）；课程里的整体节奏是每季度回顾一次（第 8 节出处）。

### 12. 风险和红线（部分课程）

- 总体失败率高：`abm-get-roi-6-weeks/01 "only 22% of ABM programs were deemed successful as of 2023"`（讲师引用的行业研究）；销售和市场没对齐、没专人、衡量不清是主要原因（第 1、9 节出处）。
- 邮件外联的法律：美国所有州适用的是 CAN-SPAM：`email-marketing-fundamentals/02 "the only law that applies in all 50 states is can spam"`；要求：`email-marketing-fundamentals/02 "you have to have a working opt out mechanism"`、准确标明发件人、写物理地址、不误导：`email-marketing-fundamentals/02 "We can be mysterious, we cannot be misleading."`。加拿大的反垃圾邮件法要求对方先主动同意：`email-marketing-fundamentals/02 "People have to take an action to get on your list."`；欧盟 GDPR 同样要明确许可。课程讲的是订阅名单；对**没有联系过的人发冷邮件**在加拿大和欧盟能不能发，课程没讲：Claude 规则（待找课），找课关键词：CASL cold email B2B implied consent; GDPR legitimate interest cold outreach。找到之前：目标账户在加拿大、欧盟的，不出邮件外联草稿，只出 LinkedIn 评论和业主人工联系的草稿。
- 不买名单：名单只来自第一方数据和公开名录（`email-marketing-fundamentals/08 "Don't buy email lists."` 讲订阅名单，这里引申到外联名单，引申是 Claude 规则，待找课，关键词同上）。
- 平台规则：LinkedIn 自动化有账号安全上限（第 7 节出处）；业主规则：不私信、不加人、不点连接，评论和私信都是业主发（见开头红线）。
- 不编案例、客户数、成果；对方的信息只用公开页（课程没讲：CLAUDE.md 第 3 节通用红线 1、3）。客户版只写职务不写第三方姓名，不负面点名同行（growth-proposal 规则）。
- 非英语和非软件行业：课程例子几乎都是软件和服务公司，对酒店、制造等行业的适用性课程没讲：Claude 规则（待找课），找课关键词：outbound sales for manufacturers B2B; hospitality sales outreach corporate accounts。

### 13. 业主要做的事（部分课程）

- 给第一方数据：CRM 导出、老客户名单、询盘、已输单（业主要同意被联系的范围）；验证名单；告诉我们"你当时怎么知道这个账户该联系了"（第 3 节出处）。
- 发送：连接请求、私信、邮件全部由业主本人发（publish 硬停）；登录 LinkedIn 和邮箱（login 硬停）。
- 回复来了谁几分钟内跟：见第 14 节。给 T1、T2 约定响应时限：`use-ai-abm-list-building-and-outreach/12 "Set SLAs (service level agreements) for Tier 1 and Tier 2 outreach"`（页面）。
- 每周花多少分钟（第 9 节估计），和业主用语：课程没讲：Claude 规则（待找课），找课关键词：client time commitment agency retainer; sales owner outreach time per week。

### 14. 线索交接（课程）

- 引第 10 步报告"线索交接"一节；本渠道入口是：LinkedIn 回复、邮件回复、业主手机上的电话和短信。回复要几分钟内有人跟：`experimentation-led-gtm/18 "within like 2 to 5 minutes"`；先问两三个筛选问题：`experimentation-led-gtm/18 "What are the 2 or 3 questions I could ask"`。
- 合格商机三问同第 10 节出处；自报来源开放填写：`b2b-gtm-strategy-get-10m-arr/08 "an open text field in our demo form"`。
- 回复不要直接催会议：先给下一步内容（第 7 节出处）。

### 15. 第一批交付（没有课）

课程没讲：growth-weekly 草稿规则、业主 2026-12-07（草稿只进输入框，不发送）。第一批：账户名单表（T1 至少 5 个，含触发和来源）、触发清单、追踪表、3 条序列草稿（第 7 节格式）、连接附言草稿（业主流程：不超过 200 字符、提到对方名字、有一句只写给他的话、第一次不提要求：KB 卡片 li-owner-invite-guardrails）、已输单再激活草稿（有已输单时）。文件名 `abm_` 开头，`>` 英文块 + `中文：` 行 + 依据标签，过 `check_weekly.py`；每条草稿标"业主发送"。

---

## B 章：邮件订阅和通讯（email）

只算有许可的名单（订阅、通讯、培育序列）；一对一的销售、外联邮件归 A 章。品牌渠道，第 2、10、11 节用品牌版字段。

### 1. 结论和角色（课程）

- 开头照抄第 10 步该行；角色 = 品牌渠道：`growth-strategy/26 "social media, PR, SEO, community, e-mail, newsletter"`；销售邮件不算：`growth-strategy/26 "more than, for example, sales emails"`。
- 优势是名单上的人都主动要过：`email-marketing-fundamentals/01 "everyone on this list already asked for marketing from us"`。没有许可名单时 wait（触发条件：有了第一批线索或客户）；先解决名单增长，不是先写邮件。
- 不买名单：`email-marketing-fundamentals/08 "Don't buy email lists."`；B2B 先有培育序列再开线索表单：`email-marketing-fundamentals/07 "you better make sure that's in place before you launch the lead form"`。
- 本渠道承接其他渠道的线索（网站表单、展会、LinkedIn 引来的人），所以和 `seo`、`linkedin`、`abm` 共用欢迎和培育序列，第 1 节写明共用。

### 2. 目标和假设（部分课程）

品牌版：写**目标**（让订阅的人记住什么、愿意做什么下一步），不套增长测试卡：`growth-strategy/28 "they should be tested in a different way"`。

- **目标**：把线索和老客户留在一个自有渠道里，用欢迎序列和定期通讯保持被记住，让他们在有需要时先想到我们。依据是邮箱是自己拥有、不依赖平台的联系方式：`email-marketing-fundamentals/01 "you own a database of customers or prospects"`。
- 每个目标配一个明确指标（第 10 节）：`brand-strategy/04 "before we do an effort in a specific channel versus after"`；课程没给"名单多大才值得做通讯"的人数线，也没给 B2B 转化率基准：课程没讲：Claude 规则（待找课），找课关键词：email list size minimum newsletter; B2B email marketing small list benchmarks。
- 是否值得做的判断条件见第 1 节；课程没给品牌版邮件目标的数字，目标数字用"估计"，第一个月数据出来后替换。

### 3. 受众和现状（课程）

- 现状逐项记（照第 5 节清单对一遍）：名单条数和来源、每个人的同意方式、近 30 天发过几封、有没有欢迎序列、表单有几个、投诉率和退信率、发件信誉分。查发件信誉：`email-marketing-fundamentals/03 "You can actually find out your sender reputation by going to Senderscore.org"`；用的是营销邮件实际的发件域名。
- 沉睡订阅者占比：超过一年没开没点的人，讲者经验是名单的 30%–40%：`email-marketing-fundamentals/07 "30, maybe even 40% of your list"`。
- 同行有没有通讯：看官网订阅入口（第 10 步 probe）；买家在邮件里要什么：引第 4 步原话编号。

### 4. 选点（课程）

选点 = 注册入口放哪里、先上哪几封自动邮件、名单怎么分。写成表，对象写原文（页面名、邮件名）。

- 每个有互动的地方都放入口：`email-marketing-fundamentals/09 "ask at every interaction"`；首页至少一个：`email-marketing-fundamentals/09 "at least one ask on the home page of your site"`；内容页上给更大的内容或好优惠换邮箱：`email-marketing-fundamentals/09 "offer larger content or a really good discount"`。
- 白皮书和原创研究可以换邮箱，但不要默认同意：`email-marketing-fundamentals/09 "make sure that you're not assuming permission"`；保留一部分不设门槛的内容给搜索：`email-marketing-fundamentals/09 "at least some ungated content"`。
- 线下：讲座后给资料、展会上用"登记抽奖"表单、前台二维码，都是入口：`email-marketing-fundamentals/09 "register to win"`。
- 选先上哪几类自动邮件：课里列了七类最该做的自动邮件：`email-marketing-fundamentals/12 "the top seven automated campaigns you should probably be doing"`，其中欢迎、生日、线索培育是三类；B2B 先做欢迎或线索培育，B2C（含酒店）可加生日；其余几类按业务取舍，写进 decisions。
- 电商另有欢迎、弃购、召回三个基础自动流：`klaviyo/best-practices-for-flows/01 "Launch 3 essential flows"`（页面）；非电商业务只取欢迎和召回。

### 5. 设置清单（课程）

每条写谁做；邮件平台的开通和登录由业主做（login），付费订阅是 money 硬停。

- 合规：发件人身份准确、有退订、有物理地址（可用邮政信箱）、不误导（A 章第 12 节出处）；表单不预勾选，说明用途、链接隐私政策：`email-marketing-fundamentals/02 "make sure that you're not pre checking checkboxes"`（原文是 "make sure that you're not pre checking checkboxes"，核对见检查结果）。
- 表单：网站至少 2 个（一个弹窗、一个页脚内嵌）：`klaviyo/best-practices-for-sign-up-forms/01 "Publish at least 2 sign-up forms on your website"`（页面）；手机上 1–3 个输入框：`klaviyo/best-practices-for-sign-up-forms/01 "Aim for 1 to 3 input fields"`（页面）；开双重确认：`klaviyo/best-practices-for-sign-up-forms/01 "Enable double opt-in"`（页面）；表单要写清给什么价值：`email-marketing-fundamentals/09 "prominence, privacy promise and progressive profiling"`（四个 P 之一是价值说明，不要一次问全）。
- 技术：发件信誉看四件事：发件 IP 和域名的口碑、打开和退信、投诉、内容；硬退信保持在 1%–1.5% 以下：`email-marketing-fundamentals/03 "hard bounces should stay under one or 1.5%"`；投诉低于 0.1%：`email-marketing-fundamentals/03 "Spam complaints should be less than 0.1% of your list every time you send."`；退信和投诉当退订立即移除：`email-marketing-fundamentals/07 "Complaints should be treated like unsubscribes"`。
- 先建欢迎序列再开表单（第 1 节出处）；邮件要带来源标记，才分得清收入来自哪封：`email-marketing-fundamentals/13 "If you can track Google Analytics revenue from each e mail campaign"`。
- 选哪个邮件平台、选哪个付费档课程没讲（课程里提到 Mailchimp、HubSpot、Klaviyo 等，没有比较）：课程没讲：Claude 规则（待找课），找课关键词：email service provider comparison small business; Mailchimp vs Klaviyo B2B。

### 6. 内容和信息（课程）

- 主题行：影响约 40% 的打开：`email-marketing-fundamentals/04 "subject lines could be 40% of why somebody does or doesn't open your e mail"`；优惠放进主题行：`email-marketing-fundamentals/04 "The offer should go in the subject line."`；不超过 45 个字符：`email-marketing-fundamentals/04 "They should also be under 45 characters."`；预览文本和主题行配合，不要把笑点放在预览文本里：`email-marketing-fundamentals/04 "don't put punch lines in the preheader."`。
- 按钮通常比文字链接好，但要用自己的受众测：`email-marketing-fundamentals/04 "buttons nearly always, nearly always, beat text links."`。
- 欢迎邮件是互动最高的邮件之一，可做成三封：说你为什么订阅、重申价值、提下一步：`email-marketing-fundamentals/07 "Your welcome e mail is likely to be one of your most engaged"`。
- 通讯栏目从第 7 步支柱和买家反复问的问题来（引第 4 步原话编号）：`content-strategy-demand-generation/17 "What questions are you just sick and tired of answering?"`；挑已经有反响的内容换形式复用：`free-webinar-aeo-geo-best-practices-what-works-2026/01 "Take one piece of content that's working and repurpose it in different format."`。
- 表单和邮件内容要一致：`email-marketing-fundamentals/10 "it should match the exact content that we're sending in e mail"`。
- 事实只引事实表编号；价格只用 `copy.price_phrases`（课程没讲：profile 红线）。

### 7. 渠道内的做法（课程）

- **欢迎序列**：注册后马上自动发；多封，覆盖前 90 天（讲者的例子）：`email-marketing-fundamentals/12 "if we can't do that in three months, we may not ever do it"`（目标是把订阅者在三个月内变成第一次下单或咨询，是讲者的经验）。电商每个渠道一套欢迎流：`klaviyo/anatomy-of-a-flow-welcome-series/01 "It is best practice to have 1 welcome series per channel."`（页面）。
- **线索培育**（B2B）：线索表单之前先建好；至少几封，第一天先发一封，第三天销售没联系上再发一封，每封让下一步容易，解答销售过程里常见的问题：`email-marketing-fundamentals/07 "Day three, if sales hasn't been able to get ahold of them"`。
- **沉睡重新激活**：三封，先问想看什么，再问还想不想订，最后告别；没响应的人移除：`email-marketing-fundamentals/07 "tell us what you want to see"`；没响应的占大头，讲者建议一并移除（第 3 节 30%–40% 出处）。每年至少手动做一次。
- **定期通讯**：按第 8 节节奏；每封只有一个主要下一步。
- 我们只写草稿；邮件由业主在邮件平台里审、点发送（publish 硬停）。不用邮件平台的"定时发送"代业主发出去。

### 8. 节奏（部分课程）

- 至少每 30 天发一封：`email-marketing-fundamentals/07 "sending at least once a month is good for technical reasons"`（原因：30 天内没发，一个退订会被算成极高的退订率）。
- 发得多的爬坡：用 30 或 60 天逐步升到每周 1–3 封：`klaviyo/let-engagement-drive-your-sending-strategy/01 "Steadily increase your sending cadence over the course of 30 or 60 days"`（页面，电商）；轻内容每月 1–2 封：`klaviyo/getting-started-with-campaigns/02 "Send these campaigns 1-2 times per month."`（页面）。
- B2B 名单小，起步每月 1 封通讯加欢迎序列，第 3 个月再看要不要加频（推断）：课程没讲 B2B 小名单的频率：Claude 规则（待找课），找课关键词：B2B newsletter frequency; email cadence small list。
- 90 天分周表：第 1–2 周合规和发件信誉检查、建欢迎序列；第 3–4 周上表单（2 个）；第 5–8 周首封通讯和线索培育；第 9–12 周沉睡重新激活加月报（月报见第 10 节）。周表是 Claude 排的，依据是第 5、7 节各条的先后顺序（课程没讲：Claude 规则（待找课），找课关键词：email program 90 day launch plan）。
- 交给 growth-weekly：每月通讯草稿；不接 growth-daily-social（课程没讲：现有分工）。

### 9. 投入（部分课程）

- 时间也算成本：`growth-strategy/29 "Time is money, too."`；做出一封邮件的时间很短（讲者自述）：`email-marketing-fundamentals/01 "I can make an email like the one on the screen in an hour. Maybe."`。
- 我们每周约 1–2 小时（草稿、月报），业主每周约 15 分钟审稿点发送：课程没讲：Claude 规则（待找课），找课关键词：email marketing hours per month small business; newsletter production time。
- **预算和资源**：预算写估计（标依据和把握度，测完换真实花费，见 SKILL.md C11），工时照写；邮件平台费用和设计费要客户定（课程没讲：业主 2026-12-23 预算写估计，替换 2026-12-11"方案不定预算"）。

### 10. 衡量和过线（部分课程）

- **衡量指标**按三问：有没有带来对的人，有没有被读，有没有走到下一步：`email-marketing-fundamentals/13 "did we bring in the right audience?"`、同课 `"did we engage them?"`、同课 `"did we get them to take the next step"`。
- **基线**开始前记一次：名单条数、近 30 天发送、投诉率、退信率、发件信誉分；做前做后对比：`brand-strategy/04 "before we do an effort in a specific channel versus after"`。
- 月报：左边写"为什么、要做什么"，右边放指标和图：`email-marketing-fundamentals/13 "Every metric in your graph"`（原文接"…should maybe translate into a recommendation"）；名单增长率对比自己的目标和历史平均；打开率在 iOS 15 之后可信度下降：`email-marketing-fundamentals/13 "e mail open rate has become a little less valuable since IOS 15"`，所以以点击和下一步动作为主。
- 技术线：投诉率低于 0.1%、硬退信低于 1%–1.5%（第 5 节出处）；退订率超过 1% 会伤发件信誉：`email-marketing-fundamentals/03 "an unsubscribe rate over 1%"`。
- 每封邮件的收入或线索：无线上成交时，把"填了咨询表"这类动作设成价值：`email-marketing-fundamentals/13 "find something that actually matters"`。
- **复查节点**：第 3 个月看方向（名单有没有在涨、欢迎序列有没有人走完），第 6 个月定去留；品牌回忆要 3–6 个月：`align-sales-marketing-and-leadership-b2b/02 "Brand recall takes three to six months of dedicated effort"`。
- 过线的数字（名单增长率目标、点击率线）课程没给：课程里的 +2% 对 4% 目标只是月报例子；用第 11 步比率粗算并标"估计"：Claude 规则（待找课），找课关键词：email benchmarks B2B click rate; list growth rate benchmark。

### 11. 停线和结果处理（部分课程）

- 品牌渠道边做边调，不因前几个月没询价就停：`brand-strategy/04 "test, learn and adjust your plan along the way"`。
- **结果怎么处理**：技术线（投诉率、硬退信、退订率）超过第 5 节的线就先停发、清名单、查来源，再恢复；名单增长低于目标先看入口位置和价值说明（第 4 节）；打开和点击低先换主题行和下一步按钮。
- 沉睡的人按第 7 节重新激活，没响应的移除，别留着拉低数据：`email-marketing-fundamentals/12 "reactivate maybe 5% of your list and maybe unsubscribe one or 2%"`（讲者例子）。
- 停发超过 30 天再恢复要重新爬坡：`klaviyo/let-engagement-drive-your-sending-strategy/01 "go dark for 30 days or more"`（页面）。
- 平台基准要先发够：`klaviyo/compare-your-performance-with-benchmarks/01 "sent at least 25 emails in the last 6 months"`（页面）；没发够之前只和自己的历史比。
- **怎么做**想法清单：第一招不灵换哪招：换入口位置 → 换赠品 → 换欢迎序列第一封 → 换发送时间（课里有"数据决定发送时间"一课，没细读，需要时再读 `email-marketing-fundamentals/12`）。

### 12. 风险和红线（课程）

- 美国：CAN-SPAM（A 章第 12 节出处）；加州等州要明确许可：`email-marketing-fundamentals/02 "We are actually setting the ability for somebody to take an act to opt in."`；加拿大要主动同意：`email-marketing-fundamentals/02 "People have to take an action to get on your list."`；欧盟 GDPR 要明确许可、写在表单上。讲者提醒自己不是律师：`email-marketing-fundamentals/02 "I am not a lawyer."`。北美范围的业务（美国加加拿大）按更严的加拿大和加州做。
- 注册表单要把"同意营销邮件"做成可选、不预勾选，不要把它藏在服务条款里：`email-marketing-fundamentals/08 "Auto opting in or requiring opt ins is a definite bad practice."`（原文 "auto opting in or requiring opt ins is a definite bad practice"）。
- 不买名单；名单不分享、不转卖：`email-marketing-fundamentals/02 "promise not to rent or sell that information"`（隐私承诺一并写进表单）。
- 发信息之前核事实、价格（profile 红线）；不写没有的优惠。
- 发送由业主点（publish）；我们不碰邮件平台账号。

### 13. 业主要做的事（部分课程）

- 开邮件平台账号并登录一次，给我们只读或草稿权限（login）；权限给够不给多：`meta/meta-business-suite/01 "Ensure people have the appropriate permissions to perform their tasks."`（页面，讲的是 Meta，原则相通）。
- 每月审一封通讯并点发送（publish）；给优惠和资料；确认名单里每个人的同意来源。
- 每周花多少分钟（第 9 节估计）：课程没讲：Claude 规则（待找课），找课关键词：client time commitment agency retainer; newsletter approval workflow。

### 14. 线索交接（课程）

- 引第 10 步报告"线索交接"一节；本渠道入口是培育邮件里的"回复"和预约按钮。销售没联系上的线索第三天再发一封：`email-marketing-fundamentals/07 "Day three, if sales hasn't been able to get ahold of them"`。
- 表单提交后几分钟内联系：`experimentation-led-gtm/18 "within like 2 to 5 minutes"`；两三个筛选问题：`experimentation-led-gtm/18 "What are the 2 or 3 questions I could ask"`；自报来源开放填写：`b2b-gtm-strategy-get-10m-arr/08 "an open text field in our demo form"`。

### 15. 第一批交付（没有课）

课程没讲：growth-weekly 草稿规则、业主 2026-12-07（草稿只进输入框，不发送）。第一批：欢迎序列 3 封草稿（第 6、7 节）、表单文案（价值说明、同意句、隐私链接）、第一封通讯草稿、沉睡重新激活 3 封草稿、月报模板（第 10 节）、合规和发件信誉检查清单（第 5 节）。文件名 `email_` 开头，`>` 英文块 + `中文：` 行 + 依据标签，过 `check_weekly.py`；每封标"业主审后发送"。

---

## C 章：合作伙伴（partners）

品牌渠道，第 2、10、11 节用品牌版字段。课程只有 `partner-customer-marketing`，例子是软件公司和家装行业；联系伙伴、发邀约、谈条件都由业主本人做，我们只写名单、评分表和草稿（publish 硬停；不私信、不加人）。

### 1. 结论和角色（课程）

- 开头照抄第 10 步该行；角色 = 品牌渠道：`growth-strategy/26 "Brand and growth have their own KPIs."`；和 `borrowed`（借势）、`referral` 共用伙伴和客户关系时第 1 节写明。
- 合作伙伴营销的定义：和外部关系做的需求生成，共创价值和结果：`partner-customer-marketing/01 "partner marketing combines external relationships, partners, with demand generation marketing"`（原文 "Partner marketing combines external relationships, partners, with demand generation marketing"）。
- 好伙伴三条：互补而不竞争：`partner-customer-marketing/05 "a good partner is often a complimentary solution for a non-competitive business."`；受众相同；要有长期打算：`partner-customer-marketing/05 "Long-term should always be the goal of partnerships."`。找不到互补不竞争、客户重合的伙伴时 wait。
- 缺点要写进结论：依赖伙伴：`partner-customer-marketing/05 "it's highly dependent on the partner"`；坏伙伴能毁掉生意：`partner-customer-marketing/02 "bad partners can truly break your business"`。

### 2. 目标和假设（部分课程）

品牌版：写**目标**，不套增长测试卡：`growth-strategy/28 "they should be tested in a different way"`。

- **目标**：让谁知道我们、记住什么（例：通过一个互补伙伴的客户名单，让我们的目标受众先在可信的地方听到我们）。依据：和伙伴合作的好处是更温的介绍和更少销售味：`partner-customer-marketing/03 "warmer introductions because of the inherent trust"`。
- 每次合作都问"三赢"：我方、伙伴、客户都得好处：`partner-customer-marketing/03 "providing more value than if the partnership did not exist"`。
- 对一个合作要先定目标或 KPI（入驻时）：课程只说要定，没给具体数字（第 10 节）。
- 不要期待立刻有结果：`partner-customer-marketing/02 "it's going to take time to actually get results out of the program"`。

### 3. 受众和现状（部分课程）

- 受众重合：要找客户重合至少一半的伙伴：`partner-customer-marketing/02 "find people who are at least half your customer base"`；"你们面对的是同样的人"是必须有的条件：`partner-customer-marketing/02 "You need to be speaking with the same people"`。
- 现状：已有的伙伴关系、朋友关系、已有联合过的客户（业主事实，进 owner_queue）；同行的合作伙伴名单：`partner-customer-marketing/02 "you can probably check out their partner network"`；之后每隔一段回看对手的名单，比自己的大不大。
- 客户最清楚谁适合合作：`partner-customer-marketing/02 "your customers have the most insight"`。
- 课程里没有酒店、本地服务、制造业的例子；这些业务里的"互补伙伴"（例：同一游客群的本地商家、供应商和客户的上下游）怎么找、有没有用，课程没讲：Claude 规则（待找课），找课关键词：local business cross promotion partnerships; hospitality partnership marketing; B2B manufacturer channel partners。

### 4. 选点（课程）

选点 = 伙伴名单。写成表：伙伴（原文公司名）、为什么互补、客户重合证据、评分、来源。每个伙伴要能追到公开名录、同行合作页或第 4、5 步产出；完整方案至少 5 个。

- 找法（课里列的）：应用商店和集成市场；LinkedIn；Capterra、G2 这类评测站；行业刊物、网站、通讯（靠赞助商养活，赞助商常是潜在伙伴）；同行的合作伙伴名单；线下展会和活动；问自己的客户：`partner-customer-marketing/02 "app stores are huge ways to find new partners."`、同课 `"Industry pubs, websites, newsletters."`。
- 评分：用合作伙伴评分表给机会和现有伙伴打分，权重按属性：`partner-customer-marketing/02 "score partner opportunities as well as current partners"`（评分表是课程附件 `_sheet_*.xlsx`，没读表格，只用讲解里的属性：品牌、做事方式、人）。
- 好伙伴的判断：受众相同；品牌气质相近；成功但不是垄断或刚起步：`partner-customer-marketing/02 "neither a monopoly nor a complete upstart"`。
- 避开的：太大（不需要你）或太小（顾不过来）、客户重合太少、内容对不上、没有执行力：`partner-customer-marketing/02 "If they can't get on weekly, monthly recurring communications with you and your team"`（原文接"…they should be avoided as a partner"）。
- 大小怎么选：想要现成的转介绍和快见收入，选大伙伴并谈分成；想要好审、好入驻，选小的（讲者说法，大意）：`partner-customer-marketing/02 "smaller partners are easier to vet quickly"`。
- 找来的伙伴只能用公开页确认互补和重合，不替业主联系（红线）。

### 5. 设置清单（部分课程）

- 伙伴营销框架表（模板）：伙伴、目的、故事、渠道或战术、激励五栏：`partner-customer-marketing/03 "What marketing tactics or channels are you going to utilize to tell this story?"`。
- 入驻清单：定 KPI、交换素材（标志、最新营销素材、销售资料）、分享数据和营销计划、列出谁在例会上：`partner-customer-marketing/02 "a key aspect of onboarding partners is asset exchange"`（课程附有入驻清单模板 `Onboarding checklist`，没读）。
- 合同是可选的：`partner-customer-marketing/02 "optionally, entering into a formal"`（原文接"contract with said partner"）；分成怎么写：开头谈，也可以稍后：`partner-customer-marketing/03 "while rev shares are typically negotiated at the very beginning of a partnership"`。
- 我们这边：一个负责人、一张伙伴表、一个共享素材文件夹、联合活动的追踪链接和表单；谁做、要不要业主登录写进表（权限给够不给多，见 B 章第 13 节出处）。
- 付费合作（分成、联合广告）和合同是 money 硬停，写进 owner_queue；分成比例课程没给数字，不写。

### 6. 内容和信息（课程）

- 合作活动的四类目的：我们卖伙伴、伙伴卖我们、卖合作本身、双方一起做对客户有价值的内容：`partner-customer-marketing/03 "your partner selling you or your product or service"`（讲者列的四个目的之一）。
- 好活动三条：让你好看、让伙伴好看、让客户得到价值：`partner-customer-marketing/03 "providing more value than if the partnership did not exist"`。
- 故事：新产品或功能、共同客户的成功案例、新研究或趋势；共同客户的案例是最好的"三赢"：`partner-customer-marketing/03 "mutual case study"`（讲者原话"Mutual case study. ... is the trifecta partner marketing"，只引前一段）。
- 联合内容的低成本入口：给对方博客写客座文、联合白皮书、社媒互相提及、联合网络研讨会、五人五问做综述（`social_owned.md` 8.1 引 `content-strategy-demand-generation/14`，本节不另引）。
- 事实、案例、客户名只用事实表和对方书面同意的内容；不编（课程没讲：CLAUDE.md 第 3 节通用红线 1）。

### 7. 渠道内的做法（课程）

- **伙伴生命周期四段**：研究 → 谈判 → 入驻 → 发展：`partner-customer-marketing/02 "researching partners"`（原文 "the first phase of the partnership lifecycle is obviously researching partners"）。
- **谈判**用"三赢"，开头夸真实的事（新产品、集成）开门，再讲共享价值和分成：`partner-customer-marketing/02 "win-win win approach"`（原文 "the win-win win approach"）。六条说服原则（互惠、承诺、社会认同、喜欢、权威、稀缺）是讲者引用的书；对小公司找大伙伴，权威和社会认同最要紧。
- **常用战术四类**：内容、直接响应（邮件）、活动、激励和项目：`partner-customer-marketing/03 "partner marketing can be anything that, number one, involves at least one partner."`。邮件的好处：更广的触达、更温的介绍、更少销售味、数据互通：`partner-customer-marketing/03 "efficient data capture"`；对本业务来说，邮件版本在 B 章落地。
- **激励**：分成是最简单有效的见回报方式；折扣和试用也能把犹豫的人推过线；打包适合互补产品：`partner-customer-marketing/03 "an agreement in which you share in the revenues generated by your partner"`。
- 活动用框架表填，先做一个合作活动，别一开始就谈下个月几个活动、明年多少收入（成熟项目才这样）：`partner-customer-marketing/02 "great partners can generate new customers for your business for years"`（这条讲先慢慢建关系）。
- 所有触达（邀约、提案、联合活动文案）都由业主发或业主批准；我们不私信、不加人。

### 8. 节奏（部分课程）

- 和伙伴要有每周或每月的固定沟通；做不到的就不是好伙伴（第 4 节出处）；大伙伴适合每季或每半年做一个大活动，小的合作每月一个（课程说法是大意，没数字）。
- 90 天分周表：第 1–2 周写好伙伴画像和评分表；第 3–4 周列名单（至少 5 个）、业主挑 1–2 个；第 5–6 周业主联系、谈目的和三赢；第 7–8 周入驻（KPI、素材、例会）；第 9–12 周做第一个联合活动（内容类，最省事）。周表是 Claude 排的（课程没讲：Claude 规则（待找课），找课关键词：partner marketing 90 day plan; co-marketing campaign timeline）。
- 复盘：每季一小时回看渠道组合，分加码、疲劳、浪费时间、新点子四桶：`b2b-gtm-strategy-get-10m-arr/07 "block one hour every quarter with your team"`。
- 交给 growth-weekly：联合内容草稿和伙伴例会议程草稿；不接 growth-daily-social（课程没讲：现有分工）。

### 9. 投入（部分课程）

- 这是一个复杂、多方参与的工作，要有够用的资源和预期：`partner-customer-marketing/02 "it needs to be treated with adequate resource, adequate attention and adequate expectations"`（原文 "it needs to be treated with adequate resource, adequate attention and adequate expectations"）。负责人要懂沟通、会讲故事、能管项目、透明、不放弃：`partner-customer-marketing/04 "Transparent and persistent."`。
- 我们每周约 1–2 小时（找伙伴、评分、写草稿、周报），业主每周约 30–60 分钟（联系、例会）：课程没讲：Claude 规则（待找课），找课关键词：partner marketing manager hours per week; co-marketing time commitment。
- **预算和资源**：预算写估计（标依据和把握度，测完换真实花费，见 SKILL.md C11），工时照写；联合广告、分成、赠品由客户定（课程没讲：业主 2026-12-23 预算写估计，替换 2026-12-11"方案不定预算"）。时间也算成本：`growth-strategy/29 "Time is money, too."`。

### 10. 衡量和过线（部分课程）

- **衡量指标**：课程说合作营销要用 KPI 和例行回顾衡量，要把销售关闭的合作线索作为透明回报：`partner-customer-marketing/04 "measure campaign success, distribute output"`（原文 "They also measure campaign success, distribute output, and manages the overall program effectiveness."）。本业务可用：合作带来的线索数、联合活动的报名和回复、伙伴名单带来的访问（带来源标记）、自报来源提到伙伴的询价、联合内容的互动。
- 替代指标（品牌渠道不好直接算回报）：品牌搜索、直接访问、被提及次数：`borrowed-attention-winning-pipeline-zero-click-environment/01 "track proxies such as direct traffic branded search number of mentions"`。
- **基线**：开始前记品牌搜索量、直接访问、自报来源里提到伙伴的比例；做前做后：`brand-strategy/04 "before we do an effort in a specific channel versus after"`。
- **复查节点**：第 3 个月看方向（第一个联合活动有没有做出来、数据有没有互通），第 6 个月定去留。
- 课程没给任何数字阈值；量级用第 11 步比率粗算并标"估计"：课程没讲：Claude 规则（待找课），找课关键词：partner marketing KPIs benchmarks; partner sourced pipeline percentage。

### 11. 停线和结果处理（部分课程）

- 品牌渠道边做边调，不因前几个月没询价就停：`brand-strategy/04 "test, learn and adjust your plan along the way"`。
- **结果怎么处理**：伙伴做不到固定沟通、做不到承诺、乱发销售的，停这个伙伴换下一个（第 4 节"避开的"出处）；联合活动数据互通不了的，先改成只做内容类合作；有反响的活动换形式复用；每季分四桶复盘（第 8 节出处）。
- 一次活动定不了伙伴的去留：`growth-strategy/29 "One test doesn't determine whether a channel works for you."`。
- 先从问题开始，再探索机会：`align-sales-marketing-and-leadership-b2b/10 "Solve problems first, then explore opportunities."`（已有的漏斗问题先修，找新伙伴是机会）。
- **怎么做**想法清单：第一招不灵换哪招：换伙伴类型（内容 → 活动 → 分成）→ 换活动形式 → 换伙伴大小。把各方面都列进去、测期内都试到（`growth-strategy/28 "you've really tried all the different areas"`）。

### 12. 风险和红线（部分课程）

- 对伙伴依赖度高；伙伴一旦停止配合，渠道就没了：第 1 节出处。
- 伙伴发来的线索要被好好对待，别乱撒网：`partner-customer-marketing/02 "Don't prioritize unique partner leads or intros."`（原文是列在"坏伙伴"里的一条：不重视合作线索的伙伴要避开，原文大小写和标点以文件为准）。
- 联合宣传里不替伙伴编功能和数字，不冒用对方商标；共同客户的案例要对方书面同意（课程没讲：CLAUDE.md 第 3 节通用红线 1；案例同意的做法 Claude 规则，待找课，关键词：customer case study permission release; co-branding trademark use guidelines）。
- 邮件互发名单有隐私法规问题：把伙伴的邮箱给另一家可能算"出售数据"：`email-marketing-fundamentals/02 "even sharing that e mail address with"`（原文接"Appleby's may be considered as a sale of data"）。所以联合邮件由伙伴发给他们自己的名单，我们不拿到伙伴的邮箱名单，除非订阅者同意。
- 客户版只写职务不写伙伴公司里的个人姓名，不负面点名同行和第三方站（growth-proposal 规则）。
- 不私信、不加人；邀约由业主发（publish）。

### 13. 业主要做的事（部分课程）

- 挑伙伴；联系对方（邮件、LinkedIn、电话都由业主本人）；谈条件（分成、合同）；批准联合内容和对外说法；参加例会（publish、login）。
- 告诉我们"现在有哪些朋友关系、合作过谁、哪些客户同时用别人的服务"（第 3 节"现状"）。
- 每周花多少分钟（第 9 节估计）：课程没讲：Claude 规则（待找课），找课关键词：client time commitment agency retainer; partner program owner time。

### 14. 线索交接（部分课程）

- 引第 10 步报告"线索交接"一节；本渠道入口是伙伴给的介绍邮件、联合活动报名和表单。
- 合作线索要当作独特线索对待，不要像普通线索那样广撒网跟进：`partner-customer-marketing/02 "understands the uniqueness of the leads created by partner marketing"`（原文 "a partner who understands the uniqueness of the leads created by partner marketing"）。
- 几分钟内联系：`experimentation-led-gtm/18 "within like 2 to 5 minutes"`；自报来源开放填写：`b2b-gtm-strategy-get-10m-arr/08 "an open text field in our demo form"`。
- 把线索结果回报给伙伴（成交了没有），这是下次谈分成的依据（课程没讲：Claude 规则（待找课），找课关键词：partner lead feedback loop; referral partner reporting）。

### 15. 第一批交付（没有课）

课程没讲：growth-weekly 草稿规则、业主 2026-12-07（草稿只进输入框，不发送）。第一批：伙伴画像和评分表（第 4 节）、候选伙伴名单（至少 5 个，含来源）、给业主的联系草稿（短邮件或 LinkedIn 附言，不推销：KB 卡片 li-connect-note-templates 的原则，三赢开头）、伙伴营销框架表填好的第一个联合活动方案、入驻清单。文件名 `partners_` 开头，过 `check_weekly.py`；每条标"业主发送"。

---

## D 章：客户转介绍（线上推荐计划，referral）

增长渠道。课程只有 `growth-strategy/30` 加一份 Klaviyo 页面；例子是电商和订阅产品，不是酒店或高客单 B2B。转介绍的话术和奖励由业主发；我们不私信客户、不替业主联系客户（publish 硬停）。

### 1. 结论和角色（课程）

- 开头照抄第 10 步该行；角色 = 增长渠道。不是每个生意都适用：`growth-strategy/30 "It isn't relevant for every single business"`。
- 四个前提：价值和体验够强、客户基数够大、成本低、好解释：`growth-strategy/30 "The first part is always that the value and experience is strong"`（原文 "The first part is always that the value and experience is strong"）；要有忠实客户：`growth-strategy/30 "You need to have raving fans to refer."`；低价更容易：`growth-strategy/30 "a lower product cost tends to work better"`；产品好解释，复杂的人不愿推荐。
- 高价、复杂、多人决策的 B2B（课程举建造工程的例子）不适合做转介绍循环，只做到让推荐变容易：`growth-strategy/30 "it's quite hard to get a natural link with this"`（原文 "it's quite hard to get a natural link with this to make sure that it's just the right people talking towards each other"）。
- 还没有客户时 wait（触发条件：有了第一批客户）。

### 2. 目标和假设（课程）

- **目标**：为什么测转介绍：它通常比其他渠道便宜，规模大了也不涨价：`growth-strategy/30 "it tends to stay a lot cheaper, even at scale"`（原文 "So, it tends to stay a lot cheaper, even at scale."）；推荐比直接推销更可信：`growth-strategy/30 "92% of customers trust recommendations from others more than direct messaging"`（讲者引用的研究；Klaviyo 另一个数字 86%，两个都是页面或讲者说法，没有独立验证）。
- **假设**四段式：`strategic-research-experimentation/10 "There are four main parts to every hypothesis."`。例："因为现有客户里有多少人已经推荐过（第 3 节的调查结果），所以我们在 X 时刻加一个转介绍邀请，预期被推荐来的新客增加，用每月被推荐新客数除以现有客户数衡量"。
- **测试时长**：1–3 个月：`growth-strategy/28 "Are you going to give it one, two, three months?"`；课程说通常第一个设置不会成功，要调：`growth-strategy/30 "It is usually not the first setup that works."`，所以写 2 个月第一轮、第 3 个月第二轮。
- 先算潜力再决定投不投：病毒系数 = 被推荐的新客数 ÷ 现有客户数，理想是大于 1：`growth-strategy/30 "Of course, the ideal is more than one."`；小于 1 也有价值，只是循环会变慢；放大因子 = 1 ÷（1 − 系数）：`growth-strategy/30 "what is the end factor"`（原文 "You then want to work out what is the end factor."）。课程例子：10,000 客户、3,000 被推荐，系数 0.3，潜力约 4,290 个（讲者例子）。

### 3. 受众和现状（课程）

- 现状先用数据：有购买后问卷的，问"怎么听说我们"，看现在有多少人是口碑来的：`growth-strategy/30 "have some form of post purchase survey"`（原文 "It'll be helpful to have some form of post purchase survey"）；没有的，用客户调查估算：`growth-strategy/30 "how many of them have successfully referred someone in the past"`。
- 调查问法：问"你推荐过吗、推荐了几个"，不问"你会不会推荐"，因为人说的和做的不一样：`growth-strategy/30 "what people say they do and actually do may differ"`（原文 "what people say they do and actually do may differ"）；只发给已经用了一段时间的客户：`growth-strategy/30 "I tend to send this to all the customers who've been on board long enough"`（原文 "to enjoy the value of the product"）。
- 访谈补深：他们怎么说的、对方有什么疑虑、什么会让他们多推荐；问"你是怎么向别人解释我们的"：`growth-strategy/30 "I like to also ask them how they actually explain the product and service"`（原文 "I like to also ask them how they actually explain the product and service."）。
- 动机分三类：个人所得、社会所得（地位）、利他：`growth-strategy/30 "personal gain"`（原文列了 personal gain、social gain、altruism）。
- 同行怎么做：第 5 步竞品表和第 10 步采证；客户数、客户满意度是业主事实，进 owner_queue（第 10 步 probe：现有客户数不采）。

### 4. 选点（部分课程）

选点 = 邀请谁、在哪个时刻邀请、用哪种机制。写成表：时刻或人群（原文）、机制、依据。

- 邀请谁：已用过一段时间、体验好的客户；也可以先从内部团队推荐一批人把循环启动（课程说 Harry's 是全队努力的结果）：`growth-strategy/30 "it was also a full team effort that got the loop started"`。
- 时刻：购买后、有惊喜的时刻（"wow moment"）、客户自己在对话里被问到推荐时：`growth-strategy/30 "I've had some kind of WOW moment with them"`（原文 "it's often because I've had some kind of WOW moment with them"）。具体哪些时刻对本业务有效，要靠第 3 节的访谈，课程只给方法。
- 机制清单（课程列了十来种，先从中挑 2–3 个想法，不要都做）：不奖励的普通推荐、社会地位、双向奖励、里程碑、预发布排队、抽奖、优惠券、排行榜、VIP、给予型、分销：`growth-strategy/30 "try to think a bit about all these different methods"`（原文 "try to think a bit about all these different methods and which one could be right for you"）。
- 阶梯奖励要慎用：只有人们自然会推荐多于一个人时才有效：`growth-strategy/30 "the natural behavior needs to be that you refer more than one"`。
- 酒店、本地服务这类低频、高信任的业务适合哪种机制（比如"给予型"、让老客户送朋友一个小礼遇），课程没讲：Claude 规则（待找课），找课关键词：hotel referral program guest; local service referral reward; low frequency purchase referral。

### 5. 设置清单（部分课程）

- 追踪：购买后问卷加一题"怎么听说我们"，开放填写，同时有选项：`b2b-gtm-strategy-get-10m-arr/08 "an open text field in our demo form"`；被推荐的人要有可识别的入口（专属链接、专属说法、专属预约入口），才算得出被推荐新客数。
- 解释工具：产品复杂、推荐的人不会讲时，给他们一条短视频或一个说明页：`growth-strategy/30 "giving them tools, potentially, to explain it"`（原文 "or giving them tools, potentially, to explain it, like a short little video that they could share"）。说明页和视频的文案用第 7 步信息，事实引事实编号。
- 被推荐者的落点页：改善被推荐的人落在哪、看到什么：`growth-strategy/30 "including where that referred person is landing"`。落点页由第 15 步 `landing_spec.md` 给。
- 邮件触发：购买后邀请、奖励通知、休眠的推荐人再唤起，用 Klaviyo 页面的三种流：`klaviyo/set-up-a-referral-program-to-grow-your-customer-base/01 "Post-purchase referral invite"`（页面，电商例子）。非电商业务由业主人工发（每个都是 publish）。
- 平台工具：课程提到 impact.com、Social Snowball 等，没有比较；买不买是 money 硬停：课程没讲选哪个：Claude 规则（待找课），找课关键词：referral program software small business; Referral platform comparison。

### 6. 内容和信息（部分课程）

- 邀请的措辞要多试：金额还是百分比，同一个奖励换说法结果不同：`growth-strategy/30 "Sometimes monetary amounts work better, sometimes percentage."`；给予型更能降低推荐的风险（讲者例子：把"各得一周"改成"送出两周"）：`growth-strategy/30 "rather than getting any weeks, you receive zero"`（原文 "So rather than getting any weeks, you receive zero, you gift your week to the other person"）。
- 沟通要多次，不只一次或两次：`growth-strategy/30 "we communicate it once or twice, and then we don't get why people aren't referring"`（原文 "we communicate it once or twice, and then we don't get why people aren't referring."）。
- 让推荐的人自己的话进来：访谈里问他们怎么向别人说，把最好的几句用进邀请和说明页（客户原话进来要对方书面同意，课程没讲：Claude 规则（待找课），找课关键词：customer testimonial consent release）。
- 事实、价格、奖励金额只用事实表和 profile 允许的说法（课程没讲：profile 红线）。

### 7. 渠道内的做法（课程）

- **循环四步**：用户用了产品 → 有触发 → 分享 → 对方注册试用：`growth-strategy/30 "There are four steps to a viral loop."`。触发可以是内部（想到就推荐）或外部（提醒、朋友提问）。
- **新循环四步加第零步**：先确认价值和体验；用研究找触发和奖励、头脑风暴循环；上线并测试；持续优化：`growth-strategy/30 "which is the prerequisite of having superior value"`（原文 "if you include step zero, which is the prerequisite of having superior value and evaluating whether they're right for you"）。
- **三类循环**：人工奖励、自然口碑、产品内循环：`growth-strategy/30 "natural referral. This is really word of mouth."`（原文 "There's also natural referral. This is really word of mouth."）。自然口碑为主的业务，也可以只增加触发时刻，不用加奖励：`growth-strategy/30 "even with natural referral, you could improve the number of referrals"`（原文 "And even with natural referral, you could improve the number of referrals through improving the number of triggers."）。
- 口碑已经很高时，一个不带奖励的普通推荐有时更好，因为奖励会削弱真诚：`growth-strategy/30 "people might not even like a financial reward"`（原文 "people might not even like a financial reward because it degrades the authenticity of referring"）。
- 这些邀请、话术、奖励由业主发给客户；我们只写草稿和设置，不私信客户（红线）。

### 8. 节奏（部分课程）

- 课程没给周表，只给顺序：先算潜力和调查（第 2、3 节）→ 设计循环 → 上线测试 → 优化三个指标。
- 90 天分周表：第 1–2 周购买后问卷和客户调查、算系数；第 3–4 周 3–5 个访谈、挑机制；第 5–6 周上线第一个设置（邀请 + 说明页 + 追踪）；第 7–10 周跑，每两周看一次三个指标；第 11–12 周第二轮（换措辞或奖励）。周表是 Claude 排的（课程没讲：Claude 规则（待找课），找课关键词：referral program launch timeline; referral loop test plan）。
- 交给 growth-weekly：邀请话术和说明页文案草稿；不接 growth-daily-social（课程没讲：现有分工）。

### 9. 投入（部分课程）

- 课程说的资源：客户调查和访谈的时间、奖励预算、落点页和分享素材；启动期要内部团队先推荐一批人：`growth-strategy/30 "it was also a full team effort that got the loop started"`（第 4 节出处）。时间也算成本：`growth-strategy/29 "Time is money, too."`。
- 调查要给小奖励，否则只会收到最爱你们的人的回答，系数会算高：`growth-strategy/30 "I do tend to give some kind of reward for it"`（原文 "With this whole survey, I do tend to give some kind of reward for it"）。
- 我们每周约 1–2 小时（调查和访谈整理、草稿、周报），业主每周约 30 分钟（发邀请、回复、批准奖励）：课程没讲：Claude 规则（待找课），找课关键词：referral program hours per week; customer interview time commitment。
- **预算和资源**：预算写估计（标依据和把握度，测完换真实花费，见 SKILL.md C11），工时照写；奖励金额由客户定，money 硬停（课程没讲：业主 2026-12-23 预算写估计，替换 2026-12-11"方案不定预算"）。

### 10. 衡量和过线（部分课程）

- **成功标准**开测前写死，主指标一个：病毒系数；次要两个：被推荐人转化率、被推荐客户留存率：`growth-strategy/30 "the viral coefficient, is the program actually working?"`（原文 "The viral coefficient, is the program actually working?"）。另看被推荐的销售占总销售的百分比，用比例不用绝对值，因为总销售涨了推荐也会自然涨：`growth-strategy/30 "see if the percentage of customers that are coming from referral is actually growing"`（原文 "you want to see if the percentage of customers that are coming from referral is actually growing."）。
- 事先写预期：`strategic-analytics-framework-ga4/03 "make these predictions before the campaign starts"`；阶段基准：`growth-strategy/29 "after 2 months we expect X, after 3 months Y"`。
- **粗算**：现有客户数 × 预期推荐比例 × 被推荐转化率，比率用第 11 步 `assumed_rates.csv`；课程自己的例子（系数 0.3、潜力 4,290）是讲者数字，不当本业务的预期：`growth-strategy/29 "back-of-the-napkin math is often enough"`。
- 量小：不做显著性检验，看先导指标（邀请发出数、点开数、被推荐人访问数）、业主的定性反馈、前后对比互证：`b2b-experimentation-overlooked-growth-lever/01 "optimize for micro conversions if you don't have enough traffic"`。
- 过线的数字（系数多少算过线）：课程只给"大于 1 理想"，没有按行业的基准：课程没讲：Claude 规则（待找课），找课关键词：referral program benchmarks viral coefficient; referral conversion rate benchmark。

### 11. 停线和结果处理（部分课程）

- **结果怎么处理**写成表：高于、达标、低于各做什么。系数低时先拆开看是邀请的人少、被推荐的人没转化，还是推来的人留不住：`growth-strategy/30 "is it the number of referrals or the conversion of those referrals to uses"`（原文 "is it the number of referrals or the conversion of those referrals to uses, or is it the retaining side of it?"）。
- 按问题调：邀请的语气和时机、奖励的价值和说法、分享的渠道和素材、产品本身（做出"哇"时刻）、被推荐者的漏斗、留存（被推荐的人信息不同，沟通要换）。
- 两次才算赢：`experimentation-led-gtm/03 "hit success twice before you declare a win"`；一次测试定不了生死：`growth-strategy/29 "One test doesn't determine whether a channel works for you."`。
- 先导指标两轮后仍没起色（系数几乎不动、邀请没人点）就停：`b2b-experimentation-overlooked-growth-lever/01 "also pull the plug"`；课程没给"何时停"的数字，两轮是我们的规则：课程没讲：Claude 规则（待找课），找课关键词：when to stop referral program; referral program failure diagnosis。
- **怎么测**想法清单：先换措辞（金额 ↔ 百分比），再换奖励形式（双向 ↔ 给予型），再换邀请时刻，最后换机制；每次只改一处，先小范围。

### 12. 风险和红线（部分课程）

- 说和做不一致：不要只信客户说"会推荐"（第 3 节出处）。
- 奖励不能和平台规则冲突：评价平台和地图平台禁止拿奖励换评价、互评：`brightlocal/review-handbook/25 "A review swap is basically where"`；所以转介绍的奖励只给"介绍新客"，不给"留好评"。课程没讲转介绍奖励在酒店、OTA 等具体平台规则下能不能发：Claude 规则（待找课），找课关键词：incentivized referral platform policy; OTA referral reward rules。
- 隐私：把被推荐人的邮箱、电话拿来联系，要对方先同意：`email-marketing-fundamentals/02 "People have to take an action to get on your list."`；被推荐人没有主动同意前，不发营销邮件。
- 不编客户数量、推荐成果、案例（课程没讲：CLAUDE.md 第 3 节通用红线 1）；奖励金额只用客户给的数字。
- 业主的私信、邮件、连接请求规则同开头红线：不私信、不加人，业主本人发。

### 13. 业主要做的事（部分课程）

- 给客户数据口径（现有客户数、复购、有没有购买后问卷）：业主事实，进 owner_queue。
- 批准问卷、邀请话术、奖励；亲自发（publish）；登录问卷和邮件平台（login）。
- 做 3–5 个客户访谈（自己约，自己谈，我们给提纲）：课程说的访谈内容见第 3 节；
- 每周花多少分钟（第 9 节估计）：课程没讲：Claude 规则（待找课），找课关键词：client time commitment agency retainer; customer interview recruiting small business。

### 14. 线索交接（部分课程）

- 引第 10 步报告"线索交接"一节；本渠道入口是被推荐人的电话、预约按钮、表单（带专属入口）。
- 几分钟内联系：`experimentation-led-gtm/18 "within like 2 to 5 minutes"`；被推荐的人通常对品牌有信任，漏斗走得更快，但缺了品牌的基础信息，所以沟通要补：`growth-strategy/30 "referees, they go through your funnel a bit quicker"`（原文 "sometimes referees, they go through your funnel a bit quicker because they're already trusting it, but then the information they'd usually get from that is missing."）。
- 自报来源开放填写（第 5 节出处），并记下是谁推荐的，用来给推荐人回信致谢（致谢话术课程没讲：业主决定）。

### 15. 第一批交付（没有课）

课程没讲：growth-weekly 草稿规则、业主 2026-12-07（草稿只进输入框，不发送）。第一批：购买后问卷和客户调查题目（第 3 节问法）、访谈提纲、系数和潜力计算表、2–3 个机制想法的对比表（第 4 节）、邀请话术草稿（两种措辞各一）、被推荐者说明页文案、追踪表。文件名 `referral_` 开头，过 `check_weekly.py`；每条标"业主发送"。

---

## E 章：联盟和佣金推荐（affiliate）

2026-12-14 补。范围：给第三方（内容站、达人、顾问、中介、介绍人）按成交付佣金的推荐；不付佣金的老客户转介绍在 D 章，互补公司的长期合作在 C 章。增长渠道，第 2、10、11 节用增长版字段。

### 1. 结论和角色（课程）

- 开头照抄第 10 步该行。课程把联盟归进付费循环：`growth-strategy/25 "paid media, affiliates, distribution partners"`；可以从转介绍起步再走到联盟：`growing-appsumo-80m-performance-marketing/02 "we went from referral to affiliate marketing"`。

### 2. 目标和假设（部分课程）

- 四段式：`strategic-research-experimentation/10 "There are four main parts to every hypothesis."`；测试时长 1–3 个月：`growth-strategy/28 "Are you going to give it one, two, three months?"`。

### 3. 受众和现状（部分课程）

- 行业里有没有现成按佣金推荐的人、同行有没有公开的推荐计划（第 10 步采证）；毛利和能出的佣金比例是业主事实。

### 4. 选点（部分课程）

- 先从已经在推荐我们的人开始（D 章的转介绍人），再找行业里的中介和内容站：`growing-appsumo-80m-performance-marketing/02 "we went from referral to affiliate marketing"`。名单只写职务和公开页，姓名只进内部版。

### 5. 设置清单（部分课程）

- 联盟和付费广告都是按结果付钱，差别在你能控制多少：`growing-appsumo-80m-performance-marketing/03 "the control that you have over the program"`；按成交比例或按点击付：同课 `"a percentage of a transaction or you're paying a cost per click"`。每个推荐人一个专属链接、代码或登记表；佣金规则写成一页纸（Claude 规则（待找课），找课关键词：affiliate agreement template）。

### 6. 内容和信息（没有课）

- 课程没讲：Claude 规则（待找课），找课关键词：affiliate creative kit。给推荐人一份素材包：一句话介绍、适合谁、不适合谁、怎么联系，只用 profile 允许的说法。

### 7. 渠道内的做法（部分课程）

- 每月给推荐人回报一次他带来的线索和成交，佣金按时结（同课 03 讲可控性）；推荐人不能代我们承诺价格和服务（Claude 规则（待找课））。

### 8. 节奏（没有课）

- 课程没讲：Claude 规则（待找课），找课关键词：affiliate program management cadence。每月对账一次。

### 9. 投入（部分课程）

- 佣金比例：业主定（money 硬停）。按成交付，不先付钱；要输得起的原则同付费渠道：`plan-validate-and-scale-your-ppc-campaigns/16 "be willing to lose their entire ad budget on the test"`。

### 10. 衡量和过线（部分课程）

- 成功标准事先写：`strategic-analytics-framework-ga4/03 "Defining success at the end of the campaign is too late"`；看推荐来的合格线索、成交和佣金占毛利；第 2、3 个月两个节点：`growth-strategy/29 "after 2 months we expect X, after 3 months Y"`。

### 11. 停线和结果处理（部分课程）

- 同一结果两次才算赢：`experimentation-led-gtm/03 "hit success twice before you declare a win"`。三个月没有一条合格线索的推荐人停掉，换人。

### 12. 风险和红线（没有课）

- 课程没讲：推荐人要向被推荐人说明自己拿佣金；养老、医疗等受监管行业的中介规则先查（Claude 规则（待找课），找课关键词：affiliate disclosure rules; referral fee regulation senior care）。

### 13. 业主要做的事（没有课）

- 课程没讲：CLAUDE.md 第 2 节硬停。业主定佣金、签协议、本人联系推荐人、按时付佣金。

### 14. 线索交接（部分课程）

- 推荐来的线索几分钟内跟：`experimentation-led-gtm/18 "within like 2 to 5 minutes"`；交接字段加"推荐人"一栏。

### 15. 第一批交付（没有课）

- 课程没讲：Claude 规则。推荐人候选表、佣金规则一页纸草稿（比例留空待业主定）、素材包、邀请草稿。草稿放 `plans/affiliate_drafts/`，前缀 `aff_`。

## 待找课汇总（本手册的 Claude 规则，按章）

找课关键词已写在各条后面。优先级：A 章冷邮件（发件域预热、各国法规、没广告时怎么预热）、B 章 B2B 小名单的频率和基准、C 章非软件行业的合作、D 章低频高信任业务的转介绍机制和平台奖励规则。四章共有的"业主每周花多少分钟"和"我们每周几小时"、90 天周表，都是 Claude 规则，需要一门讲代理和客户配合的课。
