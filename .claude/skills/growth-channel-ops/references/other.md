---
handbook: other
channels: [reddit, marketplace, b2b_platforms, xiaohongshu, wechat, public_tenders, offline_ads]
written: 2026-12-13
basis_reddit: [课程, 课程, 部分课程, 课程, 部分课程, 没有课, 部分课程, 没有课, 部分课程, 部分课程, 部分课程, 部分课程, 部分课程, 部分课程, 没有课]
basis_marketplace: [课程, 课程, 没有课, 部分课程, 没有课, 没有课, 部分课程, 没有课, 部分课程, 部分课程, 部分课程, 没有课, 部分课程, 没有课, 没有课]
basis_b2b_platforms: [没有课, 课程, 没有课, 没有课, 没有课, 没有课, 没有课, 没有课, 部分课程, 部分课程, 部分课程, 没有课, 部分课程, 没有课, 没有课]
basis_xiaohongshu: [部分课程, 课程, 没有课, 没有课, 没有课, 部分课程, 没有课, 没有课, 部分课程, 部分课程, 部分课程, 没有课, 部分课程, 部分课程, 没有课]
basis_wechat: [部分课程, 课程, 没有课, 没有课, 没有课, 部分课程, 没有课, 没有课, 部分课程, 部分课程, 部分课程, 没有课, 部分课程, 部分课程, 没有课]
basis_public_tenders: [部分课程, 课程, 没有课, 没有课, 没有课, 没有课, 没有课, 没有课, 部分课程, 部分课程, 部分课程, 没有课, 部分课程, 没有课, 没有课]
basis_offline_ads: [部分课程, 部分课程, 没有课, 没有课, 部分课程, 没有课, 部分课程, 没有课, 部分课程, 部分课程, 部分课程, 没有课, 没有课, 部分课程, 没有课]
---

# 其他渠道手册：Reddit、电商平台、B2B 平台、小红书、微信、公开招标、线下广告（一本七章）

内部笔记，不给客户。这七个渠道的专门课程很少或没有，所以放一本（G 章线下广告 2026-12-14 补；Quora 等问答站按 A 章做）。写法按 growth-channel-ops 的 15 节骨架：每节标题后写依据强弱（课程 / 部分课程 / 没有课），front matter 的 `basis_<channel_id>` 按 1–15 节记同样的值。**没有课的节不凑**：写"课程没讲：<来源>"，来源是免费材料（平台官方帮助页、从业者文章，不是课）、profile、CLAUDE.md 或 Claude 规则；Claude 规则一律标"（待找课）"并附找课关键词。

依据强弱的记法（和 `local.md` 一致，但更严）：

- **课程**：这一节的做法能直接回 CXL 或本地和平台课的原文（包括通用的测试卡、品牌衡量框架）。
- **部分课程**：课程给了原则或相邻做法，本渠道的具体数字、顺序是推断或 Claude 规则。
- **没有课**：CXL 和已购课程没讲；做法来自免费材料（平台官方、从业者文章）或 Claude 规则。免费材料引用写 `free/<文件名>/00 "原话"`，它们不是课，不能当课程依据说。

材料来源：`growth-feasibility/rubric.yaml` 各渠道条目、`references/channel_conditions.md` 第 11、12、13、22、24、28 节、`references/social_owned.md` 第 6 节、`D:/korey_seo/scratch_offload/course_gaps_1212/`（cn_channels.md、trade_ecom.md，两份都记着"没找到可推荐的课"）、`D:/korey_seo/scratch_offload/free_sources_1212/`。2026-12-13 引语已用 `tools/quote_check.py` 逐条回原文核对。

**金额一律不进手册正文**：平台年费、企业号年审费、推广费、佣金，凡是报价或费用数字，写进方案前先走 price_confirm（业主 2026-12-08 规则）。下面只写"有这笔费用"。

## 共用做法（各章引用，写作"同共用 Gn"）

七个渠道在可行性量表里的角色：`reddit` 和 `xiaohongshu` 是品牌渠道（社区、社媒归品牌：`growth-strategy/26 "social media, PR, SEO, community, e-mail, newsletter"`）；`marketplace`、`b2b_platforms`、`wechat`、`public_tenders`、`offline_ads` 是增长渠道。增长渠道第 2、10、11 节用测试卡字段，品牌渠道用品牌版字段。

- **G2 目标和假设（课程）**。增长版字段：**目标**（`growth-strategy/28 "Why are you testing this channel?"`）、**假设**（四段：因为 → 试什么 → 谁的什么行为变化 → 用什么衡量，`strategic-research-experimentation/10 "There are four main parts to every hypothesis."`）、**测试时长**（`growth-strategy/28 "Are you going to give it one, two, three months?"`）。只用于增长渠道：`growth-strategy/28 "this is purely for the growth channels you want to try out"`。品牌版字段：**目标**、**衡量指标**、**基线**、**复查节点**、**结果怎么处理**、**预算和资源**、**怎么做**，不套增长测试卡：`growth-strategy/28 "they should be tested in a different way"`；每项一个明确指标：`brand-strategy/04 "with every strategy, you need to make sure you have a very clear KPI"`。
- **G9 投入（部分课程）**。时间也算成本：`growth-strategy/29 "Time is money, too."`。每周几小时的数字课程没讲：Claude 规则（待找课），找课关键词：channel management hours per week; agency retainer hours social. 预算由客户定，方案只写工时（业主 2026-12-11）；付费测试要输得起：`plan-validate-and-scale-your-ppc-campaigns/16 "be willing to lose their entire ad budget on the test"`。
- **G10 衡量和过线（部分课程）**。增长版：开测前把成功标准写死：`strategic-analytics-framework-ga4/03 "Defining success at the end of the campaign is too late"`；阶段基准"第 2 个月到 X，第 3 个月到 Y"：`growth-strategy/29 "after 2 months we expect X, after 3 months Y"`；量小看先导指标：`b2b-experimentation-overlooked-growth-lever/01 "optimize for micro conversions if you don't have enough traffic"`；前后对比变化 20% 以上才当作是改动带来的：`cro-agency-masterclass/11 "If it's 20% or more, it's probably because because of you"`。品牌版：看认知、互动、品牌搜索随时间变化：`growth-strategy/26 "such as brand searches over time"`；直接访问、提及作替代指标：`borrowed-attention-winning-pipeline-zero-click-environment/01 "track proxies such as direct traffic branded search number of mentions"`；做前记基线、做后比：`brand-strategy/04 "before we do an effort in a specific channel versus after"`；3–6 个月才看得出：`align-sales-marketing-and-leadership-b2b/02 "Brand recall takes three to six months of dedicated effort"`。过线值的数字课程没讲：用第 11 步 `assumed_rates.csv` 粗算，标"估计"（Claude 规则（待找课），找课关键词：low volume testing without statistical significance; triangulate qualitative quantitative）。
- **G11 停线和结果处理（部分课程）**。高于、达标、低于各做什么，结论写下一步：`advanced-experimentation-masterclass/05 "Are you going to iterate? Are you going to implement"`；同一结果两次才算赢：`experimentation-led-gtm/03 "hit success twice before you declare a win"`；一次测试定不了生死：`growth-strategy/29 "One test doesn't determine whether a channel works for you."`；先导指标明显不行时不一定停，先退一步做大改再测（`growth-strategy/28 "really take a step back and make major improvements"`），大改后仍明显不行才停：`b2b-experimentation-overlooked-growth-lever/01 "also pull the plug"`。品牌渠道边做边调：`brand-strategy/04 "test, learn and adjust your plan along the way"`。待测清单不永远放着：`b2b-gtm-strategy-get-10m-arr/07 "Don't discount channels forever"`。
- **G13 业主要做的事（部分课程）**。登录、批准、给事实都要业主：`cro-agency-masterclass/08 "You cannot optimize if you don't have access to data."`。每周多少分钟课程没讲：Claude 规则（待找课），找课关键词：client time commitment agency retainer; client onboarding responsibilities。
- **G14 线索交接（部分课程）**。引第 10 步报告"线索交接"一节，本渠道入口的差别各章自己写。表单进来几分钟内联系：`experimentation-led-gtm/18 "within like 2 to 5 minutes"`；两三个筛选问题：`experimentation-led-gtm/18 "What are the 2 or 3 questions I could ask"`；自报来源开放填写：`b2b-gtm-strategy-get-10m-arr/08 "an open text field in our demo form"`。
- **G15 第一批交付（没有课）**。课程没讲：growth-weekly 草稿规则。文件名前缀按渠道（`reddit_`、`mkt_`、`b2b_`、`xhs_`、`wx_`、`tender_`），`>` 英文块 + `中文：` 行 + 依据标签，过 `check_weekly.py`；中文渠道（小红书、微信）草稿正文用中文，不要求 `>` 英文块，其余格式不变；设置类文字也写成草稿，由业主自己去填；不发布、不发送。

---

## A 章：Reddit 和论坛（reddit）

品牌渠道，只读监听为主。**Reddit 全程只读**是 CLAUDE.md 第 3 节红线 3、4 的硬规定：不发帖、不回帖、不私信、不点赞、不加入、不关注、不收藏、不注册；登录状态下读公开页面也只读、放慢、单 space 每天不超过 50 页（默认，推断，写 decisions），见到限制或警告立刻停。这一章的"做法"只有三种：读（版规、置顶、近 30 天帖子）、记（关键词、版块、版主、买家原话）、报（写给业主的监听简报）。

### 1. 结论和角色（课程）

- 开头照抄第 10 步该行：三个计分项、总分、结论、资源参考分（顺序同第 10 步报告）、角色（品牌）。
- 社区算品牌渠道：`growth-strategy/26 "social media, PR, SEO, community, e-mail, newsletter"`。
- 过门槛的条件：买家每周都在、能说出版主或负责人：`build-brand-mental-availability-zero-click-behavior/08 "pick where your ICP shows up weekly, and you can name the owner."`（页面）。课程把 Reddit 列为买家可能出没的社区之一：`b2b-gtm-strategy-get-10m-arr/03 "likely in communities: LinkedIn, Slack, Reddit, Facebook groups"`，要先画图再判断。
- 全球版块再活跃也只作 VoC 来源，不算过门槛；本地服务业务只认服务区域内的城市、地区版块：课程没讲：Claude 规则（待找课），找课关键词：local business Reddit marketing; city subreddit promotion。
- 周期要写清：它见效有限：`b2b-gtm-strategy-get-10m-arr/05 "Reddit might help for six months."`，所以不当长期主渠道。

### 2. 目标和假设（课程）

- 用品牌版字段（见共用 G2）。**目标**写"听见买家怎么说、记住哪几个版块和哪几个人"，不写"拿到询盘"。
- **衡量指标**：监听简报里买家原话条数、新增可用版块数、被提及次数（不是发帖数，我们不发）。**基线**：开始前记一次版块清单和近 30 天买家发帖数。**复查节点**：第 3 个月看方向，第 6 个月定去留（见共用 G10）。

### 3. 受众和现状（部分课程）

- 买家实际在哪发言为准，不看自述：`borrowed-attention-winning-pipeline-zero-click-environment/01 "it's important to look at the reality of where people spend their time"`。
- 现状 = 第 10 步采证：子版块 about 页成员数、近 30 天买家发帖数、版主名单（old.reddit.com 公开页，带采集日期）。数字照抄第 10 步 `collected_evidence.csv`，没有就写"没采到"，不估。
- 这种现状数据的取法课程没讲：Claude 规则（待找课），找课关键词：community research audience mapping subreddit; SparkToro audience research。（课里只有 Whitespark 提到用受众研究工具看买家在哪个平台，没给做法，不作引语。）

### 4. 选点（课程）

选点 = 版块名 + 版主或负责人 + 要盯的关键词。每个都要能在第 4 步台账、第 10 步 `collected_evidence.csv` 或 raw 里找到（plan_check 查）。

- 选一个"主栖息地"，另加最多两个"谁"（版主、常驻回答者）：`build-brand-mental-availability-zero-click-behavior/02 "Rule: ignore audience size. Choose fit and access."`（页面）；默认负责人类型：`build-brand-mental-availability-zero-click-behavior/02 "Default owner types: host, editor, moderator, organizer."`（页面）。
- 监听清单：5 个关键词、3 个版块、每天扫一次：`build-brand-mental-availability-zero-click-behavior/08 "Community monitoring: list 5 keywords, 3 communities, and one daily scan habit."`（页面）。表格第一列写版块名（`r/xxx`）。
- 完整方案至少 5 个对象时，把"关键词"也算对象，各自挂原话编号（E）或选题编号（T）。

### 5. 设置清单（部分课程）

- 监听设置：关键词清单、版块清单、触发事件提醒：`build-brand-mental-availability-zero-click-behavior/07 "setting up alerts for discussion around trigger events"`。我们不开账号、不订阅（只读红线）；提醒由业主自己的 Reddit 账号设，业主愿意才设（login 硬停，进 owner_queue）。
- Whitespark 的手册建议用公司名注册账号：`whitespark/guides/05 "using your company's name"` 此处只作了解，我们不替业主注册。
- 每行写谁做、要不要业主登录。

### 6. 内容和信息（没有课）

- 课程没讲：Claude 规则（待找课）。我们不在 Reddit 发内容，这一节只写"监听简报"的栏目：买家问了什么、用了哪些词、提到了哪些竞品、哪些帖子版主置顶。每条挂原话编号（E）。找课关键词：Reddit B2B marketing; Reddit content strategy for businesses。
- 业主自己想发时，Whitespark 举过不硬卖的做法（水管工在本地版块开问答帖，免费答问不推销）：`whitespark/guides/04 "limit their AMA sessions to a local audience"`。只作参考，我们不写草稿、不填输入框（Reddit 只读）。

### 7. 渠道内的做法（部分课程）

- 先读版规再谈别的：`whitespark/guides/05 "adhere carefully to guidelines published by the groups within Reddit"`。每个版块的规则、置顶、近 30 天被删帖的类型都记进监听简报。
- 不做的：自建版块、在别人版块刷帖：`borrowed-attention-winning-pipeline-zero-click-environment/01 "don't mean to create your own subreddit and to post spammy stuff"`（讲的是别这样做）。
- 要在场，但不靠发帖：同课 `"you need to find a way to be there"`。我们的"在场"= 读 + 记 + 把买家原话和选题交给 VoC、内容流水线、业主。是否由业主本人参与讨论，课程没讲怎么判断：Claude 规则（待找课），找课关键词：Reddit B2B marketing; community engagement ladder。

### 8. 节奏（没有课）

- 课程没讲：Claude 规则（待找课）。每天一次扫描（来自 BBC 08 的"一个每日扫描习惯"），每周一份监听简报，第 3、6 个月复查。找课关键词：Reddit monitoring routine; social listening weekly report。
- 交给 growth-daily-social 的只有"扫、挑、记"，不填框；不接 growth-weekly 的发帖草稿。

### 9. 投入（部分课程）

- 见共用 G9。我们每周约 1 小时（扫描 + 简报），业主每周 0 分钟必做，愿意参与时自行安排：Claude 规则（待找课）。

### 10. 衡量和过线（部分课程）

- 品牌版，见共用 G10。指标：监听简报条数、新原话条数、品牌词在版块里被提到的次数。
- 品牌搜索随时间变化只作旁证，Reddit 单渠道很难分出来，不单独归因（课程没讲：Claude 规则（待找课），找课关键词：attribution dark social brand search lift）。

### 11. 停线和结果处理（部分课程）

- 见共用 G11。连续两个月简报里没有可用的新买家原话，就停读、版块降为"偶尔看"，释放工时：Claude 规则（待找课），找课关键词：community channel review cadence。
- 平台限制、警告、验证码一出现立刻停读（CLAUDE.md 第 3 节红线 3、4）。

### 12. 风险和红线（部分课程）

- **Reddit 只读**（CLAUDE.md 第 3 节红线 3、4）：不发帖、不回帖、不私信、不点赞、不加入、不关注、不收藏、不注册、不替业主操作账号；探路只在输入框打一个短词再清空，不按 Enter。方案里不写任何"发帖计划"。
- 版块可能完全禁止自我推广：`whitespark/guides/05 "Some subreddits forbid all forms of self-promotion."`；被识破会被封并带来负面传播：`whitespark/guides/04 "communities like Reddit frequently forbid self-promotion"`。
- 客户版不点名版主或用户个人，只写"一个本地版块"；不贴帖子原文，只写意思。
- 读取限制：登录状态单 space 每天 ≤50 页（默认，推断，写 decisions）；Reddit 全站搜索曾被限流（`course_gaps_1212/trade_ecom.md`），见到 `ERR_HTTP_RESPONSE_CODE_FAILURE` 一类先停，不绕。

### 13. 业主要做的事（部分课程）

- 见共用 G13。必做：无。可选：业主自己决定要不要用自己的账号读版块，不要求登录（login 硬停）。每周花多少分钟课程没讲，这里写"0–10 分钟看简报"（Claude 规则（待找课））。

### 14. 线索交接（部分课程）

- Reddit 不收线索（只读，不发帖，没有表单入口）。本节写"从简报里挑出的买家问题，交给谁、多久回应"：业主挑中某条后自己去回，我们不替发。引共用 G14 的筛选问题。
- 买家主动来问时（通常是业主自己的参与带来的），按第 10 步报告"线索交接"处理，自报来源写"Reddit"：`b2b-gtm-strategy-get-10m-arr/08 "an open text field in our demo form"`。

### 15. 第一批交付（没有课）

- 同共用 G15。第一批：监听清单表（5 关键词 × 3 版块）、版块规则摘要表、第一周监听简报样稿。文件名 `reddit_` 开头。没有发帖草稿，也没有设置文字草稿（不开账号）。

---

## B 章：电商平台（marketplace，Amazon 等）

增长渠道，短期，只在对应象限（B2C 或 B2B 电商）下评。课程只有 Growth Strategy 第 27 课提醒"复杂度被低估、没有站内广告起不来"；平台怎么开店、怎么上架，只有 Amazon 官方 Seller University 材料（免费，不是课）；`course_gaps_1212/trade_ecom.md` 记着找课的结果：没有口碑背书的付费课（FBA 课程水分大）。

### 1. 结论和角色（课程）

- 开头照抄第 10 步该行；增长渠道。
- 分销类渠道的提醒：`growth-strategy/27 "underestimated in terms of complexity and effort needed to build it up"`。
- 没有站内广告预算就 wait：`growth-strategy/27 "not possible to really build a lot of momentum without also running Amazon ads"`（触发条件：业主定了站内广告预算）。要把它当一个主要渠道、不同时做太多别的：同课 `"see this as one major channel"`。
- 选这个渠道时和"自家网站、购物广告"是同一批货，第 1 节写明共用库存和图片，不重复算工时（课程没讲：第 10 步组合检查）。

### 2. 目标和假设（课程）

- 增长版，见共用 G2。**假设**例：因为（同类商品在平台上有搜索和评价）→ 上架 N 个单品并开站内广告 → 平台买家下单 → 用平台后台订单数和广告花费衡量。
- 测试时长 1–3 个月；平台从上架到有评价需要时间，第 2、3 个月两个节点都要有数据（见 G2，课程没讲平台的起量周期：Claude 规则（待找课），找课关键词：Amazon new product launch timeline; marketplace launch playbook）。

### 3. 受众和现状（没有课）

- 课程没讲：免费材料（平台官方）+ Claude 规则（待找课）。现状 = 第 10 步采证：站内同类商品数、评价数、有无品牌旗舰店（免登录可读），带采集日期。找课关键词：Amazon marketplace research; competitor ASIN analysis。
- 品类在平台上有搜索：关键词工具会给出 Amazon 的联想词：`content-strategy-demand-generation/08 "suggestions out of YouTube and Bing and Amazon"`（只说明工具能看，不是评估方法）。

### 4. 选点（部分课程）

- 选点 = 要上架的单品（SKU）、要打的站内搜索词、要对标的竞品商品页。每个都要能在 profile、第 13 步选题表或第 10 步采证里找到。
- 站内搜索词可借关键词工具的 Amazon 联想词：`content-strategy-demand-generation/08 "suggestions out of YouTube and Bing and Amazon"`。选哪几个单品先上课程没讲：Claude 规则（待找课），找课关键词：marketplace vs own store; Amazon product selection。

### 5. 设置清单（没有课）

- 课程没讲：免费材料（Amazon Seller University）。逐项成表，每行写谁做、要不要业主登录：
  - 开户四步：`free/yt_amazon-seller-university-overview/00 "Selling on Amazon can be broken down into four steps."`。账号类型（专业或个人）金额不进正文，走 price_confirm。
  - 商品条码：没有就申请豁免：`free/yt_amazon-seller-university-overview/00 "apply for a GTN exemption"`。
  - 品牌备案：要有注册商标或已申请：`free/yt_amazon-seller-university-beginner/00 "pending trademark application"`；备案要在上架前做：同材料 `"you'll want to do this before you list your products"`。商标有没有是业主事实，没有就写"待业主给"，不替业主查或申请。
  - 履约方式：自发货或 FBA：`free/yt_amazon-seller-university-beginner/00 "FBA products are eligible for Amazon Prime free two-day shipping"`。
- 找课关键词：Amazon seller central setup; Amazon FBA onboarding。

### 6. 内容和信息（没有课）

- 课程没讲：免费材料 + Claude 规则（待找课）。商品页的标题、五点描述、图片、A+ 内容：官方说 Seller University 教怎么上架、定价、履约、投广告：`free/doc_amazon-seller-university/00 "Learn how to list, price, fulfill, and advertise with Amazon"`。
- 首批 8–12 条 = 单品上架文案，每条挂事实编号（F）。事实只引事实表；价格只用 `copy.price_phrases`（不编）。找课关键词：Amazon listing optimization; A+ content brand story。

### 7. 渠道内的做法（部分课程）

- 站内广告是起量的前提（见第 1 节引语）。账户结构和出价怎么做课程没讲：Claude 规则（待找课），找课关键词：Amazon PPC; Amazon advertising for beginners。
- 上架 → 履约 → 评价管理 → 站内广告，顺序按官方四步（见第 5 节）。
- 评价和反馈要管：`free/yt_amazon-seller-university-beginner/00 "negative customer feedback"`（官方把差评列为账户健康的信号之一，上下文是"客户服务差的迹象"）。不买评价、不换评价（同本地评价规则，见 `local.md` B 章）。

### 8. 节奏（没有课）

- 课程没讲：Claude 规则（待找课）。第 1–2 周开户、备案、条码；第 3–4 周上架首批单品；第 5–12 周站内广告小预算测试，每周看一次后台。找课关键词：Amazon 90 day launch plan; marketplace weekly operations。
- 不接 growth-weekly 的社媒草稿；订单和库存是业主或运营每天处理。

### 9. 投入（部分课程）

- 见共用 G9。课程说要有团队里的人专门管站内广告这个渠道：`growth-strategy/27 "make sure that you have someone on your team"`；这里写工时：我们起草文案和广告方案，业主或运营负责后台；每周具体小时课程没讲（Claude 规则（待找课））。
- 平台佣金、广告花费、物流费由客户定，金额不进方案（price_confirm）。

### 10. 衡量和过线（部分课程）

- 增长版，见共用 G10。主指标一个：平台订单数（或广告带来的订单）；次要：广告花费占销售额比、转化率。毛利低于广告成本不值得做的判断来自 `course_gaps_1212/trade_ecom.md` 的 Claude 判断，课程没讲（Claude 规则（待找课），找课关键词：Amazon ACoS break even; marketplace unit economics）。
- 先写下预期值，再开测：`strategic-analytics-framework-ga4/03 "make these predictions before the campaign starts"`。

### 11. 停线和结果处理（部分课程）

- 见共用 G11。测试期不在广告词上小修小补：`growth-strategy/28 "Don't get caught in optimization phase"`。
- 站内广告预算耗尽而没有订单：先停广告、保留商品页，写 decisions；平台政策风险见第 12 节。

### 12. 风险和红线（没有课）

- 课程没讲：免费材料 + 业主红线。注意：商标不是我们能替业主确认的事实；评价不能买、不能换；平台规则以官方页为准。
- 不编"某某类目销量第一"之类的话；价格只用 `copy.price_phrases`；费用金额走 price_confirm。
- 找课关键词：Amazon account suspension; marketplace policy compliance。

### 13. 业主要做的事（部分课程）

- 见共用 G13。业主登录注册卖家账号、提供商标和条码、批准商品页（login、publish 硬停）；我们只给草稿。

### 14. 线索交接（没有课）

- 课程没讲：Claude 规则（待找课）。电商平台是订单不是线索：订单在平台内成交，我们不接管买家联系方式。第 10 步报告的"线索交接"在这里改写成"订单和售后谁盯"，写业主侧负责人。找课关键词：marketplace customer messaging; Amazon Business B2B leads。

### 15. 第一批交付（没有课）

- 同共用 G15。第一批：设置清单表（第 5 节）、首批 SKU 上架文案草稿、站内广告关键词清单、后台周报模板。文件名 `mkt_` 开头。

---

## C 章：B2B 平台（b2b_platforms，阿里国际站等）

增长渠道，按业主 2026-12-12 的决定：国际站用简单 Claude 规则，不找课，不是优先。课程没讲；材料只有阿里国际站官方页和官方学习中心视频（免费，不是课）。找课结果：`course_gaps_1212/trade_ecom.md` 第 1 节，没有可推荐的课。

### 1. 结论和角色（没有课）

- 课程没讲：Claude 规则（业主 2026-12-12：国际站用简单 AI 规则，不找课，不是优先）。开头照抄第 10 步该行；增长渠道。
- 适用：卖实物，买家是海外批发商、品牌方或采购；同类供应商在平台上有活跃店铺；业主愿意出平台年费和推广费（金额是业主事实，没定就 wait）。服务类、只做国内或零售不做。
- 找课关键词（业主说不找，仅记）：Alibaba.com seller course; cross-border B2B marketplace operations。

### 2. 目标和假设（课程）

- 增长版，见共用 G2。**假设**例：因为（同类供应商有询盘入口）→ 上架 N 个主推款并响应询盘 → 海外买家发来询盘 → 用平台后台询盘数和回复时长衡量。

### 3. 受众和现状（没有课）

- 课程没讲：Claude 规则。现状 = 第 10 步采证：平台上同类供应商数、询盘入口、星级（免登录可读，带日期）。
- 平台自述有星级评定：`free/yt_alibaba-learningcenter-01/00 "Star rating is to evaluate a supplier's overall capabilities to serve global buyer."`（官方视频，不是课）。

### 4. 选点（没有课）

- 课程没讲：Claude 规则。选点 = 要上架的主推款、要打的品类关键词、要点名的 RFQ 类目。每个能在 profile 或第 10 步采证里找到。
- 平台有"买家发布需求、供应商报价"的入口（RFQ）：`free/doc_alibaba-how-to-sell/00 "proactively quote on Requests for Quotation (RFQs)"`。

### 5. 设置清单（没有课）

- 课程没讲：免费材料（阿里国际站官方）。逐项成表：企业认证：`free/doc_alibaba-how-to-sell/00 "complete Business Verification"`；上架商品；店铺；交易保障（Trade Assurance，官方页的名称，具体条款以官方页为准）；手机端接收询盘提醒。每行写谁做、要不要业主登录。年费、推广费金额走 price_confirm。

### 6. 内容和信息（没有课）

- 课程没讲：免费材料。商品标题、图片、关键词按买家真实搜索写：`free/doc_alibaba-how-to-sell/00 "based on real buyer searches"`。事实只引事实表（规格、认证、产能不编，业主没给就写"待业主给"）。

### 7. 渠道内的做法（没有课）

- 课程没讲：免费材料。询盘要快回：`free/doc_alibaba-how-to-sell/00 "Respond within 4 hours to boost your chances of closing a deal."`。
- 星级取决于最弱的一项，所以三项都不能偏科：`free/yt_alibaba-learningcenter-01/00 "Your star rating will be based on your lowest ranking amongst all indicators."`。
- 推广按点击付费：`free/doc_alibaba-how-to-sell/00 "You only pay when someone clicks"`；是否开推广由业主定，金额不进方案。
- 找课关键词：Alibaba.com store optimization; Alibaba P4P keyword ads。

### 8. 节奏（没有课）

- 课程没讲：Claude 规则。第 1–2 周认证和店铺；第 3–4 周首批商品；之后每周看后台（访问、点击、询盘），每天有人回询盘。

### 9. 投入（部分课程）

- 见共用 G9。每天回询盘的时间是主要成本，由业主或销售承担；我们起草商品文案和回复模板。

### 10. 衡量和过线（部分课程）

- 增长版，见共用 G10。后台能看到访问、点击、询盘、订单、广告花费：`free/doc_alibaba-how-to-sell/00 "Access dashboards showing store visits, clicks, inquiries, orders, and ad spend."`。主指标：有效询盘数（有产品、数量、国家的）；次要：首次回复时长、星级。

### 11. 停线和结果处理（部分课程）

- 见共用 G11。年费和推广费已付的情况下，停不停由客户定；写明"不续费"的判断条件（连续一个季度没有有效询盘）是 Claude 规则（待找课），找课关键词：B2B marketplace renewal decision; Alibaba ROI。

### 12. 风险和红线（没有课）

- 课程没讲：业主红线 + Claude 规则。不编工厂规模、年限、认证、客户（CLAUDE.md 第 3 节红线 1）；价格只用 `copy.price_phrases`；代运营刷询盘的风险（`course_gaps_1212/trade_ecom.md` 记着一篇问答提到，来源未核）不采用。找课关键词：Alibaba.com compliance; B2B marketplace scam inquiry。

### 13. 业主要做的事（部分课程）

- 见共用 G13。业主登录开户、做企业认证、每天回询盘（login、publish 硬停）。

### 14. 线索交接（没有课）

- 课程没讲：免费材料。官方说平台给卖家买家的联系方式和订单记录，可自行跟进：`free/doc_alibaba-how-to-sell/00 "gives you direct contact details and order history for your buyers"`。我们写：询盘进来后谁在 4 小时内回、报价由谁出、什么情况转线下渠道（价格走 price_confirm）。

### 15. 第一批交付（没有课）

- 同共用 G15。第一批：设置清单表、首批 3–5 款商品文案草稿、询盘首次回复模板（英文）、周报模板。文件名 `b2b_` 开头。

---

## D 章：小红书（xiaohongshu）

品牌渠道，新兴。**前提**：目标买家里有说中文的群体（北美华人老板、华人房东等），内容用中文写。CXL 和已购课程没有小红书课（`course_gaps_1212/cn_channels.md`：没有可推荐的付费课）；这一章的做法来自平台官方课《客资实战新手必修课》和两篇从业者文章（免费材料，不是课，单一来源）。

### 1. 结论和角色（部分课程）

- 开头照抄第 10 步该行；品牌渠道，新兴：`growth-strategy/24 "mix up the emerging and the mature"`（新渠道和成熟渠道搭配）。
- 门槛：没有说中文的买家群体就不做：`growth-strategy/29 "Either the costs are too high or the audience is too small."`（课程原则）；"没有中文买家就 fail"这条判断本身课程没讲：Claude 规则（待找课），找课关键词：RedNote overseas Chinese audience; Xiaohongshu cross-border business。
- 免费材料说企业号兼顾品牌和线索：`free/art_woshipm-xhs-leads-lowcost/00 "作用：品牌宣传+线索转化"`，量表仍按课程把社媒归品牌（`growth-strategy/26 "social media, PR, SEO, community, e-mail, newsletter"`）；业主点名按增长测时第 2、10 节改用增长版字段，并写进 decisions。

### 2. 目标和假设（课程）

- 品牌版，见共用 G2。**目标**先在两种里选一种写死：线索为主，还是声量为主：`free/art_woshipm-b2b-xiaohongshu/00 "核心目标是获取高质量的销售线索"`（从业者文章，一个观点）。B 端："粉丝量≠客户量"：`free/art_woshipm-b2b-xiaohongshu/00 "粉丝量≠客户量"`。
- **衡量指标**、**基线**、**复查节点** 按共用 G10 的品牌版。

### 3. 受众和现状（没有课）

- 课程没讲：免费材料 + Claude 规则（待找课）。现状 = 第 10 步采证：免登录能看到的同类笔记数和买家自述；看不到就写"没采到"，不估。
- 平台自述社区大部分是用户自发内容：`free/zcx-4249-5682/00 "社区里面90%是用户自发分享的UGC"`（官方课，平台自己的说法）。
- 找课关键词：Xiaohongshu audience research; RedNote for B2B overseas。

### 4. 选点（没有课）

- 课程没讲：Claude 规则（待找课）。选点 = 要写的搜索词和话题、要对标的同行账号、要对准的角色（决策者、执行者、使用部门，见第 6 节）。每个能在第 4 步原话、第 5 步竞品扫描或 raw 里找到；中文词写原文。找课关键词：Xiaohongshu keyword research; RedNote search SEO。

### 5. 设置清单（没有课）

- 课程没讲：免费材料（平台官方课）。逐项成表，每行写谁做、要不要业主登录（认证用业主的营业执照，login 硬停，进 owner_queue）：
  - 企业号：要有经营行为并提供工商信息资质：`free/zcx-4249-5620/00 "并能提供相关的工商信息资质证明"`；企业号每年年审：`free/zcx-4249-5621/00 "需每年进行一次年审"`；认证费、年审费金额走 price_confirm。
  - 运营人：企业号可以添加运营人（子账号），不需要对方有小红书账号：`free/zcx-4249-5621/00 "为当前企业号添加运营人"`。
  - 私信工具：私信通、留资卡、商家名片（官方课各有一节）。名片可配手机号、企业微信、个人微信：`free/zcx-4249-5689/00 "名片支持配置手机号、企业微信"`。
  - 没有可认证主体的海外业务只能做自然笔记，不投聚光（见 `channel_conditions.md` 第 12 节）。

### 6. 内容和信息（部分课程）

- 买家反复问的变内容：`content-strategy-demand-generation/17 "What questions are you just sick and tired of answering?"`。
- B 端干货三类（从业者文章，单一来源）：问题解决类、趋势洞察类、知识科普类；方向是"深度、利他与产品干货"：`free/art_woshipm-b2b-xiaohongshu/00 "深度、利他与产品干货"`。内容要指向某类角色，不要泛泛。
- 首批 8–12 个选题，每行挂选题编号（T）、原话编号（E）或事实编号（F）。内容用中文写；规则课程没讲：Claude 规则（待找课），找课关键词：Xiaohongshu content strategy B2B; RedNote note topics service business。

### 7. 渠道内的做法（没有课）

- 课程没讲：免费材料。路径：笔记 → 私信 → 留资 → 转到微信（线索类商家的常见路径，单一来源）：`free/art_woshipm-xhs-leads-lowcost/00 "通过笔记将客户引流到微信"`。
- 先做自然笔记，预算和资质都不够时先别投聚光；投不投、投多少是客户的决定，金额不进方案。
- **不做"素人账号"**：文章里的"素人矩阵""把品牌植入榜单"是冒充顾客的做法，违反我们的身份红线和 profile 红线：`meta/facebook-pages-groups/03 "You can’t use Facebook to misrepresent who you are or what you’re doing."`（页面，Facebook 的规则，原则相同；小红书自己的规则以官方页为准）。KOS（员工以真实身份做账号）可以保留。
- 找课关键词：Xiaohongshu 企业号运营; RedNote lead generation service business。

### 8. 节奏（没有课）

- 课程没讲：免费材料（单一来源，从业者建议，不是平台规定）：企业号每月笔记大于 12 篇、约每周 3 篇（文章原句较长，不作引语）；方案里写"每周约 3 篇"，标"（推断，来源单一）"。90 天分周表：Claude 规则（待找课），找课关键词：Xiaohongshu posting frequency B2B; RedNote 90 day plan。

### 9. 投入（部分课程）

- 见共用 G9。中文笔记由谁写、谁审是主要成本；业主出镜与否按 `spokesperson` 定。

### 10. 衡量和过线（部分课程）

- 品牌版，见共用 G10。线索为主时再加从业者文章列的四个指标：`free/art_woshipm-b2b-xiaohongshu/00 "私信开口率"`、`free/art_woshipm-b2b-xiaohongshu/00 "有效咨询率"`、`free/art_woshipm-b2b-xiaohongshu/00 "有效线索率"`（文章没给基准值，不编；过线值用 `assumed_rates.csv`，标"估计"）。

### 11. 停线和结果处理（部分课程）

- 见共用 G11。品牌渠道不因前几个月没询价就停，3–6 个月复查（G10）。平台警告、限流、违规提示出现就停笔记发布，等业主处理。

### 12. 风险和红线（没有课）

- 课程没讲：免费材料（平台官方课）+ profile 红线。
- 投放审核：平台有行业禁投和准入资质，海外置业、投资移民等类别不能推广：`free/zcx-4249-5778/00 "不可推广海外置业、法拍房"`；行业若在禁投范围内，只做自然笔记。教育类不能承诺效果：`free/zcx-4249-5778/00 "不可以涉及对于培训效果"`。
- 不冒充顾客（见第 7 节）；不编规模、案例（CLAUDE.md 第 3 节红线 1）；价格只用 `copy.price_phrases`。
- 笔记里留联系方式的规则以平台官方页为准（本手册没有读到逐字规定，不写"能留""不能留"）；留资走官方留资卡、名片。找课关键词：Xiaohongshu 违规 留资; RedNote advertising policy。

### 13. 业主要做的事（部分课程）

- 见共用 G13。业主提供营业执照做企业认证、批准笔记、必要时出镜（login、publish 硬停）；我们只给中文草稿。

### 14. 线索交接（部分课程）

- 见共用 G14。入口是私信、留资卡、商家名片（官方课）；私信接待分影响账号服务评分：`free/zcx-4249-5620/00 "私信资讯分"`（官方课，系统给的分数，由进线接待、回复效果、用户体验决定）。谁几分钟内回私信写进方案；转到微信后按第 10 步报告"线索交接"处理。

### 15. 第一批交付（没有课）

- 同共用 G15。第一批：设置清单表、账号简介和置顶笔记草稿（中文）、首批 4 篇笔记草稿（中文）、私信首句和留资话术。文件名 `xhs_` 开头；草稿正文中文。

---

## E 章：微信（wechat：公众号、视频号、社群）

增长渠道（按量表）。**前提**：目标买家里有说中文的群体。没有微信课（`course_gaps_1212/cn_channels.md`：私域训练营都是招生页，没有口碑）；做法来自企业微信官方帮助页和从业者文章（免费材料，不是课）。进群和发内容都要业主本人。

### 1. 结论和角色（部分课程）

- 开头照抄第 10 步该行；增长渠道。
- 门槛：没有说中文的买家群体就不做：`growth-strategy/29 "Either the costs are too high or the audience is too small."`（课程原则）；这条判断本身课程没讲：Claude 规则（待找课），找课关键词：WeChat for overseas Chinese; WeChat private domain B2B。
- 私域分两种，ToB 服务属深度服务型（看咨询转化和转介绍）：`free/art_woshipm-private-domain-two-modes/00 "典型业务：ToB服务"`。

### 2. 目标和假设（课程）

- 增长版，见共用 G2。**假设**例：因为（买家说中文、同行在用公众号或社群获客）→ 用公众号做内容基地、企业微信做 1 对 1 咨询 → 买家加微信咨询 → 用咨询转化数衡量。
- 起步先答四个问题（价值主张标准还是定制、决策高介入还是低介入、客单价、交付能否标准化）：来自 `free/art_woshipm-private-domain-two-modes/00` 的决策框架，写进第 1 节结论。

### 3. 受众和现状（没有课）

- 课程没讲：免费材料 + Claude 规则（待找课）。现状 = 第 10 步采证：搜狗微信搜索里同类公众号文章（免登录），买家是否说中文看画像。数字照抄 `collected_evidence.csv`，没采到不估。找课关键词：WeChat official account audit; WeChat 公众号 竞品分析。

### 4. 选点（没有课）

- 课程没讲：Claude 规则（待找课）。选点 = 要写的公众号选题、要接触的华人商会或行业群（业主本人进）、同行公众号。每个能在第 4 步原话、第 5 步竞品扫描、raw 里找到。找课关键词：WeChat group community B2B; 华人商会 微信群 运营。

### 5. 设置清单（没有课）

- 课程没讲：免费材料（企业微信官方帮助页）。逐项成表，每行写谁做、要不要业主登录（login 硬停，认证和开通都要业主）：
  - 企业微信客户联系：成员用企业微信添加客户的微信：`free/doc_wecom-customer-contact-overview/00 "成员可用企业微信添加客户的微信"`；不支持搜索微信号添加：`free/doc_wecom-add-customers/00 "不支持搜索微信号添加"`。
  - 客户群上限：`free/doc_wecom-customer-groups/00 "客户群人数最高可达500人"`；未认证企业外部群总人数有上限：`free/doc_wecom-customer-groups/00 "总人数上限为100人"`（认证要收服务费，金额走 price_confirm）。
  - 群发规则管理员可设：`free/doc_wecom-customer-groups/00 "每日可接收1条"`（官方给的几种规则之一，具体设哪种由业主定）。

### 6. 内容和信息（部分课程）

- 买家反复问的变内容：`content-strategy-demand-generation/17 "What questions are you just sick and tired of answering?"`。
- 深度服务型私域不发促销海报：内容是案例复盘、解决方案、行业文章（单一来源）：`free/art_woshipm-private-domain-two-modes/00 "私域不是卖场"`。
- 公众号不用频繁更新，有好内容再发（B2B 视频号文章，2020，偏旧）：`free/art_woshipm-b2b-shipinhao-live/00 "公众号作为内容基地"`。
- 首批 8–12 选题挂编号（T、E、F）；中文规则课程没讲：Claude 规则（待找课），找课关键词：WeChat official account content B2B; 公众号 内容 策略。

### 7. 渠道内的做法（没有课）

- 课程没讲：免费材料。路径：公众号 / 视频号做内容 → 1 对 1 加企业微信 → 咨询 → 成交。反模式：只发行业资讯和群内秒杀、没有 1 对 1 咨询和案例复盘，成交不了高客单合同（同文章的"反模式"）。
- 公众号留言要及时回：`free/art_woshipm-b2b-shipinhao-live/00 "留言信息一定要及时回复"`。
- 短视频不适合 B2B（该文章的判断，2020，偏旧，单一来源），视频号只作补充。
- 找课关键词：WeChat private domain B2B; 企业微信 SCRM 运营。

### 8. 节奏（没有课）

- 课程没讲：Claude 规则（待找课）。公众号每月 1–2 篇、企业微信 1 对 1 随时回、群每周一次（推断）。找课关键词：WeChat official account posting frequency; 私域 运营 节奏 SOP。

### 9. 投入（部分课程）

- 见共用 G9。1 对 1 咨询要有专业人员；不是我们能替业主做的事（我们只起草），工时由业主侧承担。

### 10. 衡量和过线（部分课程）

- 增长版，见共用 G10。深度服务型看咨询转化率和转介绍率：`free/art_woshipm-private-domain-two-modes/00 "关键指标：咨询转化率"`。主指标：来自微信的有效咨询数；次要：加微信数、转介绍数。过线值用 `assumed_rates.csv`，标"估计"。

### 11. 停线和结果处理（部分课程）

- 见共用 G11。连续两个月没有来自微信的有效咨询、同行也没有可借的做法，就停；触发条件和门槛没有课程依据（Claude 规则（待找课），找课关键词：WeChat channel ROI B2B service）。

### 12. 风险和红线（没有课）

- 课程没讲：profile 红线 + 平台官方页。进群、加好友、发内容都要业主本人（CLAUDE.md 第 3 节红线 3：不加群、不私信、不发帖）；我们只出草稿，不自动加好友、不群发。
- 微信群发和好友添加的规则以企业微信官方页为准；个人微信群发/加人的平台规则本手册没有读到，不写。
- 不编客户案例；价格只用 `copy.price_phrases`。找课关键词：WeChat marketing compliance; 企业微信 违规 群发。

### 13. 业主要做的事（部分课程）

- 见共用 G13。业主本人开通企业微信、扫码加客户、进群、回咨询（login、publish 硬停）。

### 14. 线索交接（部分课程）

- 见共用 G14。入口是企业微信 1 对 1 和公众号留言；进来后谁几分钟内回、自报来源写"微信"：`b2b-gtm-strategy-get-10m-arr/08 "an open text field in our demo form"`。

### 15. 第一批交付（没有课）

- 同共用 G15。第一批：设置清单表、公众号简介草稿（中文）、首批 3 篇文章大纲、企业微信欢迎语和 1 对 1 首句话术。文件名 `wx_` 开头；草稿正文中文。

---

## F 章：公开招标门户（public_tenders）

增长渠道，BL 象限。**课程完全没讲**（`channel_conditions.md` 第 28 节：Claude 规则，待找课；Frontop 测试发现政府和交通机构靠公开招标采购，主获客入口进不了评分表而补进量表）。只看公开招标；点名开发的名单归 abm。这一章几乎全是 Claude 规则，方案要如实标出，多数节标"没有课"，不凑。

### 1. 结论和角色（部分课程）

- 开头照抄第 10 步该行；增长渠道。门槛按量表：买家不走公开招标就 fail；有对口招标但没有投标资质或没进供应商名录就 wait（触发条件：拿到资质或进了名录）；有资质、有人写标书才 pass。这套判断课程没讲：Claude 规则（待找课），找课关键词：public procurement marketing; government tender business development; RFP response strategy。
- 可借的课程原则：条件没到的渠道要写触发条件，不永远放着：`b2b-gtm-strategy-get-10m-arr/07 "Don't discount channels forever"`。

### 2. 目标和假设（课程）

- 增长版，见共用 G2。**假设**例：因为（服务区域内近一季有 N 个对口招标）→ 对其中几个投标或进供应商名录 → 采购方评标 → 用入围数和中标数衡量。测试时长要覆盖一个完整招标周期，可能超过 3 个月，这一点课程没讲：Claude 规则（待找课），找课关键词：tender cycle length; government procurement timeline。

### 3. 受众和现状（没有课）

- 课程没讲：Claude 规则（待找课）。现状 = 第 10 步采证：服务区域公开招标门户免登录能看到的列表页（标题、发布机构、截止日），近一季对口招标数、中标公告里的同类公司。数字照抄采证文件，采不到写"没采到"。登录才能看的标书全文只记列表页，见登录框就停（CLAUDE.md 第 3 节红线 3）。
- 找课关键词：tender portal research; public tender market analysis。

### 4. 选点（没有课）

- 课程没讲：Claude 规则（待找课）。选点 = 门户名、发布机构名、对口招标标题（含截止日）、供应商名录。表格第一列写原文，每个能在第 10 步采证或 raw 里找到。找课关键词：government procurement portals list; vendor registration public sector。

### 5. 设置清单（没有课）

- 课程没讲：业主事实 + Claude 规则（待找课）。清单：投标资质（注册、保险、资格预审）、供应商名录登记、门户账号、标书模板。资质有没有是业主事实，没有就写"待业主给"，我们不替业主注册或提交（login、publish 硬停）。找课关键词：government vendor registration checklist; bid readiness checklist。

### 6. 内容和信息（没有课）

- 课程没讲：Claude 规则（待找课）。内容 = 标书里的能力陈述、过往业绩、团队资料，全部只引事实表（F 编号），不编业绩、年限、客户（CLAUDE.md 第 3 节红线 1）。找课关键词：bid writing; tender response template。

### 7. 渠道内的做法（没有课）

- 课程没讲：Claude 规则（待找课）。顺序：先只读列表页，筛出对口招标；业主确认有资质的才进入写标书；写标书是业主和销售的事，我们只起草陈述部分。不替业主提交。找课关键词：how to win government tenders; RFP response process。

### 8. 节奏（没有课）

- 课程没讲：Claude 规则（待找课）。每周扫一次门户列表页、记新增对口招标；有截止日的按日倒排。找课关键词：tender monitoring routine; bid calendar。

### 9. 投入（部分课程）

- 见共用 G9。写标书的工时可能很大；方案只写我们起草的工时，标书整体工时由业主评估（Claude 规则（待找课），找课关键词：cost of bidding per tender; bid no-bid decision）。

### 10. 衡量和过线（部分课程）

- 增长版，见共用 G10。主指标：投标数和入围数；次要：近一季对口招标覆盖率（投了多少个）。按个数分档的潜在触达口径见 `rubric.yaml` 的 `public_tenders` 条目（Claude 规则）。中标率的基准值没有，不编。

### 11. 停线和结果处理（部分课程）

- 见共用 G11。招标数据太少（一次投标定不了生死）：`growth-strategy/29 "One test doesn't determine whether a channel works for you."`。连续几次没入围就看资质和标书质量，再决定是否继续；具体几次课程没讲：Claude 规则（待找课），找课关键词：bid win rate benchmark; no-bid decision criteria。

### 12. 风险和红线（没有课）

- 课程没讲：业主红线 + Claude 规则（待找课）。不替业主提交标书；不编资质、业绩、证书；价格、报价走 price_confirm，不写进方案；不点名发标机构和竞争对手（客户版只写"一个公共机构"）。找课关键词：procurement compliance conflict of interest; tender bid rules。

### 13. 业主要做的事（部分课程）

- 见共用 G13。业主确认资质、登记供应商名录、审核并提交标书（login、publish 硬停）。

### 14. 线索交接（没有课）

- 课程没讲：Claude 规则（待找课）。招标不是线索，是有截止日的任务：写"谁在截止日前几天内给最终稿、谁提交"。找课关键词：tender workflow handoff; bid team roles。

### 15. 第一批交付（没有课）

- 同共用 G15。第一批：对口招标列表表（来自第 10 步采证）、资质缺口清单、标书陈述部分样稿（只引事实编号）。文件名 `tender_` 开头。

## G 章：线下广告（offline_ads，直邮、报纸、广播、户外）

2026-12-14 补。只在 B2C 获取线索、B2C 电商象限评；B2B 给重点客户寄东西在 `outbound.md` A 章，行业刊物广告在 `borrowed.md` C 章。专门课程没有，大半节写"课程没讲"。增长渠道，第 2、10、11 节用测试卡字段。

### 1. 结论和角色（部分课程）

- 开头照抄第 10 步该行。课程只把 TV、radio 放进渠道清单：`growth-strategy/26 "sales emails, loyalty programs, partnerships, influencers, TV, radio."`；直邮讲的是 B2B 重点客户，但说它仍然管用：`abm-get-roi-6-weeks/09 "Though a more traditional channel, it is still highly effective"`。

### 2. 目标和假设（部分课程）

- 四段式：`strategic-research-experimentation/10 "There are four main parts to every hypothesis."`；假设写清覆盖哪些邮编、用什么追踪回应。

### 3. 受众和现状（没有课）

- 课程没讲：Claude 规则（待找课），找课关键词：local print media audience age; direct mail targeting by postal code。看买家是否集中在可按邮编覆盖的区域、年龄层看不看纸媒；同行在本地报纸、社区刊物上投不投（第 10 步采证）。

### 4. 选点（没有课）

- 课程没讲：Claude 规则（待找课），找课关键词：direct mail list selection local。先选一种（直邮或一份社区刊物）、一片邮编做测试，不同时铺几种。

### 5. 设置清单（部分课程）

- 追踪先于花钱：`plan-validate-and-scale-your-ppc-campaigns/21 "Without the performance tracking, there's going to be no way to validate"`。每个投放一个专属电话或二维码或优惠码；直邮放二维码拉名单的做法见：`klaviyo/grow-your-mobile-messaging-strategy/02 "via direct mail and catalogs"`（页面）。

### 6. 内容和信息（没有课）

- 课程没讲：Claude 规则（待找课），找课关键词：direct mail copywriting local service。一张卡只讲一个理由、一个行动（打电话或扫码），价格只用 profile 价格短语。

### 7. 渠道内的做法（部分课程）

- 流媒体电视入场变便宜，可以在本地小范围试：`ppc-marketing-era-ai-hyper-charged-or-overhyped/01 "even TV advertising with either Roku or Disney, whatever, is becoming very, very cheap"`。直邮的"少而精"思路借 B2B 课：`abm-get-roi-6-weeks/09 "high quality direct mail to key accounts can help you cut through digital noise"`（借来的，不是本地消费者的课）。

### 8. 节奏（没有课）

- 课程没讲：Claude 规则（待找课）。一次投放后看 4–6 周回应，再决定加不加。

### 9. 投入（部分课程）

- 预算业主定（money 硬停）；要输得起：`plan-validate-and-scale-your-ppc-campaigns/16 "be willing to lose their entire ad budget on the test"`。印刷和投递费用先报价（price_confirm）。

### 10. 衡量和过线（部分课程）

- 成功标准事先写：`strategic-analytics-framework-ga4/03 "Defining success at the end of the campaign is too late"`；看专属电话、二维码、优惠码带来的来电和预约，每条成本。

### 11. 停线和结果处理（部分课程）

- 同一结果两次才算赢：`experimentation-led-gtm/03 "hit success twice before you declare a win"`；一次投放回应为零就停，不加量。

### 12. 风险和红线（没有课）

- 课程没讲：Claude 规则（待找课），找课关键词：Canada Post admail rules; CASL direct mail。不寄给要求退订的人；不写没确认的事实和价格（CLAUDE.md 第 3 节）。

### 13. 业主要做的事（没有课）

- 课程没讲：CLAUDE.md 第 2 节硬停。业主批预算、审稿、本人下单印刷和投递。

### 14. 线索交接（部分课程）

- 来电几分钟内接：`experimentation-led-gtm/18 "within like 2 to 5 minutes"`；交接字段的来源写到具体投放（哪张卡、哪片邮编）。

### 15. 第一批交付（没有课）

- 课程没讲：Claude 规则。投放区域表、一张卡或一则广告的文案草稿、追踪方式表、测试卡。草稿放 `plans/offline_ads_drafts/`，前缀 `off_`。
