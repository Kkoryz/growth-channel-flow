---
handbook: paid
channels: [google_ads, meta_ads, linkedin_ads, shopping_ads, lsa, display_video_ads]
written: 2026-12-13
basis_google_ads: [课程, 课程, 部分课程, 课程, 课程, 部分课程, 课程, 部分课程, 部分课程, 课程, 课程, 部分课程, 部分课程, 部分课程, 部分课程]
basis_meta_ads: [课程, 课程, 部分课程, 课程, 课程, 课程, 课程, 部分课程, 部分课程, 课程, 课程, 部分课程, 部分课程, 部分课程, 部分课程]
basis_linkedin_ads: [课程, 课程, 部分课程, 课程, 课程, 课程, 课程, 部分课程, 部分课程, 课程, 课程, 部分课程, 部分课程, 部分课程, 部分课程]
basis_shopping_ads: [部分课程, 部分课程, 没有课, 部分课程, 部分课程, 没有课, 部分课程, 没有课, 部分课程, 部分课程, 部分课程, 部分课程, 没有课, 没有课, 没有课]
basis_lsa: [部分课程, 部分课程, 部分课程, 部分课程, 部分课程, 没有课, 部分课程, 没有课, 部分课程, 部分课程, 部分课程, 部分课程, 没有课, 部分课程, 没有课]
basis_display_video_ads: [课程, 部分课程, 部分课程, 课程, 部分课程, 部分课程, 部分课程, 没有课, 部分课程, 部分课程, 部分课程, 部分课程, 没有课, 部分课程, 没有课]
---

# 付费广告手册：Google 搜索广告、Meta 广告、LinkedIn 广告、购物广告和 PMax、本地服务广告、展示和视频广告（一本六章）

内部笔记，不给客户。A 章 = Google 搜索广告（channel_id `google_ads`），B 章 = Meta 广告（`meta_ads`），C 章 = LinkedIn 广告（`linkedin_ads`），D 章 = 购物广告和 PMax（`shopping_ads`）。2026-12-14 补 E 章 = Google 本地服务广告（`lsa`）、F 章 = 展示、视频和其他平台广告（`display_video_ads`），两章写得短，只写和 A、B 章不同的地方。Microsoft 广告（Bing 搜索）按 A 章做，是 Google 搜索广告跑通后的扩量：`plan-validate-and-scale-your-ppc-campaigns/29 "Maybe test out Microsoft ads with Microsoft search."`。每章按 growth-channel-ops 的 15 节骨架写，标题后写依据强弱，front matter 的 `basis_<channel_id>` 按 1–15 节记同样的值。先读"共用章"，各章只写和它不同的地方。

引语写法同 `tools/quote_check.py`。主要来源：CXL PPC 课（`plan-validate-and-scale-your-ppc-campaigns`，Paid Media Pros 两位讲师）、`google-ads-beginners`、`google-ads-experiments`、`validate-scale-your-meta-ads`、`validate-scale-your-linkedin-ads`、`improve-ad-efficiency-linkedin-thought-leader-ads`，以及四个免费网络研讨会（`use-ai-max-and-pmax-b2b-without-losing-lead-quality`、`ppc-marketing-era-ai-hyper-charged-or-overhyped`、`why-b2b-ads-fail-and-how-make-sure-yours-dont`）。`growth-feasibility/references/paid.md` 第 0 节说这几个研讨会目录是空的，现在逐字稿已经抓到，本手册直接用。购物广告的课程很少，只有 PPC 课、实验课和 AI Max/PMax 研讨会里的几句，其余用 Google 官方帮助页和 Aaron Young 的 YouTube 教程（`free/…`，免费材料，不是课），按 CLAUDE.md 第 3 节红线 5 写成"课程没讲：<来源>"。

证据强度提醒：讲师多是代理商从业者，数字是他们自己账户或课程例子的经验值，不是对照实验；平台官方页面偏向多用自动化。LinkedIn 官方建议的受众规模和课程讲师的建议相反（见 C 章第 4 节），按"课程优先于我们自己的办法"（业主 2026-12-12），课程取讲师。

付费渠道在可行性量表里都是增长渠道（购物广告只在 B2B 电商、B2C 电商象限评）：第 2、10、11 节用增长版字段（**目标**、**假设**、**测试时长**、**成功标准**、**阶段基准**、**结果怎么处理**、**预算和资源**、**怎么测**、**粗算**）。

## 共用章：四个付费渠道都先读

### 0.1 红线和硬停（课程没讲：CLAUDE.md 第 2、3 节）

- 付费渠道一律有 money 和 publish 两个硬停：任何广告花费、预算、报价都要业主批准（money）；广告上线、改出价、改预算、点发布都由业主或业主授权的人点（publish）。我们只做到草稿：关键词表、否定词表、广告文案、受众定义、追踪方案、测试卡。
- 方案里的预算：**预算写估计（标依据和把握度，测完换真实花费，见 SKILL.md C11）；最终金额来自 profile（`money.*`）或业主定**。课程里的数（例如 LinkedIn 月预算约 $5,000、Meta 月预算 $2,000）是课程讲师的北美参考值，只用来判门槛和倒推方法，不写成"我们建议你花多少"。没预算的渠道，第 10 步判 wait，不做硬写。
- 账户和支付：开广告账户、绑定付款方式、验证广告主身份都是业主本人登录做（login）。我们不拿支付权限。
- 业主五问里的"有没有广告预算"没回之前，本手册所有"投多少"的位置都写"业主定"。

### 0.2 预算倒推法（四渠道通用，只写方法）

- 课程的方法是从目标倒推预算，不是先拍一个预算：测试预算 = 目标点击数 × 每次点击成本（CPC）。CPC 取平台自己给的估算，不估转化：平台的点击和 CPC 估算比转化估算靠谱。`plan-validate-and-scale-your-ppc-campaigns/18 "we need about 3000 clicks to generate 150 leads"`（课程例子：150 条线索、网站转化率 5%，所以需要约 3000 次点击）。
- 已知预算时反过来算：预算 × 目标回报率 = 收入，再看需要多少订单和多少点击，CPC 够不够。倒推出来"不现实"就退回去改目标、提高转化率或换受众和平台，不硬投。（同课 18、19）
- 目标要具体、可衡量、有时限，否则判不了成败：同课 18。
- 测试时长：PPC 课给的范围是 `plan-validate-and-scale-your-ppc-campaigns/03 "anywhere on the extremely short side of two weeks, up to 3 to 4 months"`；预算课下限是 `plan-validate-and-scale-your-ppc-campaigns/18 "I don't like running anything for less than 14 days"`。口径不同：前者是销售周期长度，后者是数据够判断的最短时间。方案里写：数据判断至少 14 天，B2B 看后端质量要等到销售周期走完（LinkedIn 要 3–6 个月，见 C 章）。
- 要输得起：`plan-validate-and-scale-your-ppc-campaigns/16 "be willing to lose their entire ad budget on the test"`。写进每个付费渠道的第 9 节。
- 业主没给预算时，写"测试预算：业主定；方法见共用章 0.2"，不写数。

### 0.3 追踪先于花钱（课程）

- 追踪是硬门槛：`plan-validate-and-scale-your-ppc-campaigns/21 "Without the performance tracking, there's going to be no way to validate"`。没有追踪的渠道第 10 步判 wait。
- 转化数量会变成好线索吗，要接到后端：`plan-validate-and-scale-your-ppc-campaigns/23 "quantity doesn't always equal quality"`。B2B 的表单数不等于线索质量，第 14 节的跟进结果要回流成转化。
- 导入线下转化：研讨会讲"没有线下转化数据，平台会一直为垃圾转化优化"：`ppc-marketing-era-ai-hyper-charged-or-overhyped/01 "they'll just keep optimizing for conversion spam"`。
- 转化追踪和平台设置的怎么做，各章第 5 节写。

### 0.4 竞品广告怎么查（课程，四渠道各取一段）

- 方法：列竞品 → 在搜索里搜自己的目标词 → 记谁在投、标题主题、行动号召、落地页和价格：`plan-validate-and-scale-your-ppc-campaigns/13 "Can I compete?"`。竞品研究不决定做不做，只预判风险：`plan-validate-and-scale-your-ppc-campaigns/13 "The goal here is not to do a deep dive on the competition."`
- Meta 广告资料库（免登录）可查同行在不在投、投多久：`validate-scale-your-meta-ads/26 "the longer the ad has been running"`，投得越久越可能有效（讲师经验，不是定律）。第 10 步 probe 已写这一条。
- LinkedIn 广告库在 PPC 课资源里列过，但没有逐字稿，不写步骤（见 C 章第 4 节）。

### 0.5 本手册的缺口（先看，详见 `scratch_offload/handbooks_1213/paid.md`）

- AI Max 和 PMax 的操作细节只有一个研讨会（Jack Paxton，电商代理商）和实验课一节，数字是讲师的经验值。
- 购物广告：没有专门的课，只有 Google 官方帮助页和一个 YouTube 教程，大半节写"课程没讲：<来源>"。
- Meta 广告课（`validate-scale-your-meta-ads`）是电商视角；B2B 服务商用 Meta 的依据很弱，D 章之外的 B 章第 1 节写明。
- LinkedIn 广告库、SpyFu 的演示没抓到逐字稿。

## A 章：Google 搜索广告（google_ads）

### 1. 结论和角色（课程）

- 开头照抄第 10 步该行：三个计分项、总分、结论、资源参考分（顺序同第 10 步报告）；角色 = 增长渠道。
- 值不值得测的条件，一条条复核：
  - 关键词规划器里有对应词和量，一个建议词都没有就不是好渠道：`plan-validate-and-scale-your-ppc-campaigns/12 "you just don't see the suggestions come back"`。量用第 13 步已查的，第一轮没有就不写量（probe 规则）。
  - 买家会主动搜。新品牌、新品类没人搜，搜索抓不到需求：`plan-validate-and-scale-your-ppc-campaigns/02 "They can't search for something that they don't know exists."`
  - 能和竞争对手打：`plan-validate-and-scale-your-ppc-campaigns/13 "Can I compete?"`
  - 追踪能装、能接得住线索：见 0.3 和第 14 节。
  - 客户价值（LTV）撑得住点击成本：`google-ads-beginners/10 "consider lifetime value"`。
- B2B 转化量很小的账户别一上来用自动出价：`google-ads-beginners/07 "B2B can still be a struggle for it because there are less conversions"`。
- 和 SEO、本地搜索共用关键词和落地页，第 1 节写明；两者都在本季测试时，关键词表共用一份（课程没讲：第 10 步 F08 组合检查的共用规则）。

### 2. 目标和假设（课程）

- 目标写"为什么测这个渠道"：`growth-strategy/28 "Why are you testing this channel?"`
- 四段式假设：`strategic-research-experimentation/10 "There are four main parts to every hypothesis."` 例（写法）：因为（买家在搜、词有量）→ 我们投这几组搜索词到这几页 → 预期搜索买家提交询价 → 用 CPL 和销售接受的线索数衡量。
- 测试时长：`growth-strategy/28 "Are you going to give it one, two, three months?"`；具体天数见共用章 0.2。
- 季节：B2B 别在圣诞到新年之间测：`plan-validate-and-scale-your-ppc-campaigns/27 "nobody is at work"`。开始日期避开。

### 3. 受众和现状（部分课程）

- 受众画像：PPC 课第 4–11 课教怎么做付费用的画像，要写痛点、目标、会搜什么、什么促使他们现在搜（B2B 线索和 B2B 电商用 08、10）：`plan-validate-and-scale-your-ppc-campaigns/08`、`10`（只用页面和讲课内容，不写逐字）。第 4 步的买家原话是主要素材，不重编画像。
- 现状：自己账户（若已有）的转化、花费、搜索词；没有就写"无账户，从零开始"。账户是业主的，取数需要业主给只读权限（见第 13 节）。
- 竞品现状：搜自己的目标词，记谁在投、标题主题、CTA、落地页（共用章 0.4）。如果大家 CTA 都一样，问"我们能不能不一样"：`plan-validate-and-scale-your-ppc-campaigns/14` 页面描述（只有搜索那段有逐字稿）。
- 现状取数的细节（谁采、采几个词、多长）课程没讲：Claude 规则（待找课），找课关键词：SERP competitor ad audit; search ad landscape analysis。

### 4. 选点（课程）

选点 = 搜索词组、广告组主题、落地页、地域、受众观察名单。第一列写对象原文；每个都能在第 13 步选题表、第 4 步买家原话或 profile 里找到。

- 关键词按"买家会怎么搜"来选，用关键词规划器验证：`plan-validate-and-scale-your-ppc-campaigns/12 "you just don't see the suggestions come back"`。完整方案至少 5 个词组（课程没讲数量：C06 规则）。
- 否定词：不提供的东西（例如 free）先加账户级否定词：`google-ads-beginners/08` 的搜索词报告一节。
- 受众：全部以观察模式加进去，不先限定：`google-ads-beginners/10` 的受众一节。
- 地域和排期：地域按 profile `markets`；B2B 可只投工作日，再按自己数据里转化和来电多的时段排（`use-ai-max-and-pmax-b2b-without-losing-lead-quality/01` 演示段，讲课，无逐字）。目标类型选线索或销售，不选流量：`use-ai-max-and-pmax-b2b-without-losing-lead-quality/01 "I would always choose leads or sales"`。
- 品牌词：有人投你的品牌词才要出价保护：`use-ai-max-and-pmax-b2b-without-losing-lead-quality/01 "use it for brand protection"`。

### 5. 设置清单（课程）

每行写谁做、要不要业主登录。账户、付款方式、验证都是业主做（login）。

- 追踪先做：导入 GA4 目标，或用 Google Ads 标签；区分主要转化（用于出价）和次要转化（只观察）：`google-ads-beginners/02`（设置转化一节，页面和讲课）。最简单的做法是 GA4 事件加增强型转化，再升级：`use-ai-max-and-pmax-b2b-without-losing-lead-quality/01 "start with the simplest thing possible"`。电话线索可以用通话追踪，通话够长才算：同研讨会。
- 建搜索系列时不用 Google 的目标引导，取消展示网络、关掉自动生成素材：`google-ads-beginners/03` 的系列创建一节。
- 广告用响应式搜索广告，标题和描述不用全填满：`google-ads-beginners/03 "it's going to have trouble rotating all those versions"`。
- 命名规范：`use-ai-max-and-pmax-b2b-without-losing-lead-quality/01 "naming convention is actually really important"`，让后面查账户和自动工具读得懂。
- 落地页：现有页面不够转化导向就另做，CTA 给用户价值（白皮书、报价、计算器），不只问成交：`plan-validate-and-scale-your-ppc-campaigns/03`、`21`（讲课，不写逐字）。落地页由第 15 步 landing_spec 定。
- 清单分权限和责任：`cro-agency-masterclass/08 "Use a checklist for scope, access, tools, communication, and reporting."`（页面）

### 6. 内容和信息（部分课程）

- 广告文案先读别的广告主怎么写再写：共用章 0.4。主题取第 7 步支柱，口径取第 4 步买家原话；不写 profile 没给的价格（用 `copy.price_phrases`）。
- 搜索广告的信息要让买家一眼知道"这个页面能解决我现在搜的问题"，一个广告组共享同一份文案、关键词主题要收紧：`google-ads-beginners/05` 的关键词分组一节。
- 价格是否写进广告：竞品报价明显低于你时要慎重，写出来能筛人，不写可能多付无效点击：`plan-validate-and-scale-your-ppc-campaigns/14`（页面描述，没有逐字）。profile 禁止公开价格的业务，一律不写价。
- 首批 8–12 条标题和描述变体，每行挂选题编号（T）、原话编号（E）或事实编号（F）。变体数量课程没讲：Claude 规则（待找课），找课关键词：responsive search ad asset testing; RSA headline variants。

### 7. 渠道内的做法（课程）

课程之间有冲突的写明选了哪种。

- **起步顺序**（`google-ads-beginners` 01–11、PPC 课 21）：追踪 → 建系列 → 广告组和关键词 → 出价 → 受众观察 → 搜索词报告加否定词。
- **出价**：新账户先最大化转化，攒数据后再换目标 CPA 或 ROAS：`google-ads-beginners/07 "For new accounts, I usually recommend you start with max conversions first."` 品牌词用手动 CPC（同课）。
- **AI Max 和 PMax 的位置**：AI Max 开在搜索系列里，是在 PMax 之前的一步；`use-ai-max-and-pmax-b2b-without-losing-lead-quality/01 "you definitely do lose some control"`，所以只在这些情况下用：缩放卡住、没时间做关键词研究、愿意让 Google 选文案和落地页。受限行业（法律、金融、健康）更保守：`use-ai-max-and-pmax-b2b-without-losing-lead-quality/01 "if you're in legal finance or health"`。输入数据差，结果就差：`use-ai-max-and-pmax-b2b-without-losing-lead-quality/01 "the quality of the data that you put in"`（原话接着说"决定你得到的结果质量"）。
- **起步预算不到日预算门槛时留在搜索最大化转化**，攒到一些转化再换 AI Max，然后才考虑 PMax：`use-ai-max-and-pmax-b2b-without-losing-lead-quality/01 "minimum of a hundred dollars a day"`（讲师电商参考值；我们的客户按 profile 和业主定）。
- **转化要多少才能放手给自动出价**：讲师给"每周约 30 个"：`use-ai-max-and-pmax-b2b-without-losing-lead-quality/01 "30 conversions a week"`；另一场研讨会讲账户结构：月转化在 30–50 个上下，结构要少分段：`ppc-marketing-era-ai-hyper-charged-or-overhyped/01 "you probably need to be a little less segmented in the account"`。两者口径不同（一个讲能不能放手给 AI，一个讲结构分多细），方案写"转化少就合并结构、先手动或最大化转化"，不写死数。
- **冲突**：PMax 实验课讲师说别对 PMax 实验太兴奋，且它不让排除资源位：`google-ads-experiments/07 "you can't exclude any of those properties, you can't really control anything"`。小量 B2B 服务商不做 PMax（推断，见第 1 节和 D 章）。
- **竞品和搜索词复盘**：搜索词每周至少看一次；出价和成本别每天调，看得太勤不利于算法学习：`google-ads-beginners/08`、`09`；拍卖洞察每月或每季看一次对手加减预算：`google-ads-beginners/09`。
- 测试期不要陷进优化：`growth-strategy/28 "Don't get caught in optimization phase"`。

### 8. 节奏（部分课程）

- 90 天分周表：第 1–2 周做追踪、受众、素材、落地页；第 3 周起上线，14 天内不动预算，之后搜索词周报、出价周看两次；第 2、3 个月两个节点看阶段基准：`growth-strategy/29 "after 2 months we expect X, after 3 months Y"`。
- 中途只在"特别好或特别差"时动预算：PPC 课 22。
- 周内分工：搜索词周报、否定词、素材草稿由我们起草；上线、预算、出价改动由业主点（publish、money）。哪些交给 growth-weekly、哪些要业主点课程没讲：growth-weekly 现有分工。

### 9. 投入（部分课程）

- 工时：我们每周起草搜索词报告、否定词、文案变体；业主每周批准和上线（具体小时数课程没讲：Claude 规则（待找课），找课关键词：PPC management hours per week; paid search agency retainer scope）。
- 预算：**业主定，方法见共用章 0.2**。测试预算要输得起：`plan-validate-and-scale-your-ppc-campaigns/16 "be willing to lose their entire ad budget on the test"`。
- 时间也算成本：`growth-strategy/29 "Time is money, too."`

### 10. 衡量和过线（课程）

- **成功标准**开测前写死，主指标一个、次要一两个：`strategic-analytics-framework-ga4/03 "Defining success at the end of the campaign is too late"`、同课 `"make these predictions before the campaign starts"`。主指标例：销售接受的线索成本；次要：转化率、CPC 在预估内。
- **过程指标顺序**：CPC 是否在预估范围 → 转化率 → 每条线索成本 → 是否真变成 CRM 里的线索和成交（PPC 课 23）。
- **粗算**：`growth-strategy/29 "back-of-the-napkin math is often enough"`；比率用第 11 步 `assumed_rates.csv`。
- **统计显著**：PPC 课没给固定转化数，用事先倒推的目标（如 MQL 数、CPC 上限）判。实验课：没达显著也可以决策：`google-ads-experiments/05 "don't be afraid to make that call without stat sig"`。
- **看后端**：LinkedIn 等渠道的点击成本更高，更要看销售接受的线索成本（C 章）；搜索也一样，别只看表单数。
- 量小用先导指标和业主的定性反馈互证，变化 20% 以上才当作改动带来的：`cro-agency-masterclass/11 "If it's 20% or more, it's probably because because of you"`。

### 11. 停线和结果处理（课程）

| 结果 | 做法（课程依据） |
|---|---|
| 高于预期值 | 已经验证有效、没有用满预算才加预算；放量慢、一次只改一个变量、有底部漏斗承接（`plan-validate-and-scale-your-ppc-campaigns/29`、`30`）。放量方向：新 CTA、新画像、展示和 YouTube、扩地域、Microsoft 广告：`plan-validate-and-scale-your-ppc-campaigns/29 "Maybe test out Microsoft ads"` |
| 达标 | 同一结果两次才算赢：`experimentation-led-gtm/03 "hit success twice before you declare a win"`；再测一轮后转成常规渠道 |
| 低于 | 先查失败常见原因再决定是不是渠道问题：预算或时间不够、创意和 CTA 不对、竞争力不够、评价差、落地页差、追踪坏了、期望不现实（PPC 课 27）；修好再测一轮，再不行才停 |
| 先导指标明显不行 | 停：`b2b-experimentation-overlooked-growth-lever/01 "also pull the plug"` |

- 一次测试定不了生死：`growth-strategy/29 "One test doesn't determine whether a channel works for you."`
- **怎么测**（想法清单）：第一招不灵换哪招：1) 换匹配方式或搜索词组；2) 换落地页或 CTA；3) 换出价方式；4) 换受众观察名单。用实验工具做 50/50 分流，先问一个具体问题：`google-ads-experiments/04 "Try and answer a specific question"`；最值得测的三类是出价类型、受众、广泛对短语精确（`google-ads-experiments/04–06`）。限制：共享预算系列、购物、App 系列不能做实验（`google-ads-experiments/01`）。

### 12. 风险和红线（部分课程）

- 账户风险：广告政策、广告主验证。账户可能因政策、品牌词、受限行业被要求验证，验证前可能暂停：`free/doc_googleads-advertiser-verification/00 "Build trust, increase transparency, and get access to more features by completing advertiser verification."`。免费材料，非课程。
- 受限行业（法律、金融、健康）：见第 7 节。
- 自动化失控：自动出价低量学不会、PMax 排不了资源位（第 7 节）。
- 追踪坏了、期望不现实是失败常见原因（PPC 课 27）。
- 文案红线读 profile 红线整节：不编规模、年限、案例；价格只用 `copy.price_phrases`；客户版不点名第三方。我们不拿发布权限（publish）和支付权限（money）：业主红线，课程没讲：CLAUDE.md 第 2 节。

### 13. 业主要做的事（部分课程）

- 开广告账户、绑付款方式、完成验证、给我们只读权限、批准预算（money）、点上线和改动（publish）：都进 owner_queue（login、money、publish）。
- 没有数据访问就没法优化：`cro-agency-masterclass/08 "You cannot optimize if you don't have access to data."`
- 每周花多少分钟：课程没讲：Claude 规则（待找课），找课关键词：client time commitment agency retainer; paid media client onboarding checklist。

### 14. 线索交接（部分课程）

- 引第 10 步报告"线索交接"一节，只写本渠道入口的差别：搜索广告的线索来自表单或电话，电话线索用通话追踪、通话够长才算转化（见第 5 节）。
- 谁几分钟内跟、问哪两三个筛选问题：`experimentation-led-gtm/18 "within like 2 to 5 minutes"`、`experimentation-led-gtm/18 "What are the 2 or 3 questions I could ask"`。
- 自报来源用开放填写栏：`b2b-gtm-strategy-get-10m-arr/08 "an open text field in our demo form"`。
- 接不住线索也是风险：讲师见过客户因线索太多关了广告（PPC 课 03，讲课，无逐字）。

### 15. 第一批交付（部分课程）

- 文件清单：关键词表（词、匹配方式、广告组主题、预估量来自第 13 步）、账户级否定词表、响应式搜索广告标题和描述草稿、转化追踪方案、测试卡（目标、假设、时长、成功标准、阶段基准、粗算）、落地页需求清单。
- 草稿放 `plans/google_ads_drafts/`，文件名前缀写 `gads_`（前缀要主会话在 `plan_check.py` 登记，课程没讲：growth-weekly 草稿规则，Claude 规则（待找课），找课关键词：ad copy handoff format）。设置类文字也写成草稿，业主自己去填；不替业主点上线。

## B 章：Meta 广告（meta_ads）

### 1. 结论和角色（课程）

- 开头照抄第 10 步该行，角色 = 增长渠道。
- 门槛逐条复核（课程是电商视角）：
  - 产品要"视觉化、需要解释"，功能性、搜索意图强、容易懂的更适合 Google：`validate-scale-your-meta-ads/02`（讲课大意，无逐字）。
  - 月预算太小自己管不值：`validate-scale-your-meta-ads/02 "you're better off just finding a SaaS tool or an app"`（讲师参考值：月 $2,000 以下；我们的客户按业主定，门槛判断用 wait）。
  - 客单价：`validate-scale-your-meta-ads/17 "average order values over $75"`（电商品牌健康检查，参考值；低于要靠捆绑或提价）。
  - 受众在 Meta 上有规模：同一个"HR 总监"画像在 LinkedIn 约 17 万人，Meta 只有几千到两万，登山靴反过来（`plan-validate-and-scale-your-ppc-campaigns/12`，讲课，无逐字）。
- **B2B 服务商的位置**：Meta 课里 B2B 只有一句，重点放线索、用即时表单（`validate-scale-your-meta-ads/03`，讲课）；LinkedIn 课指出 Meta 线索常被销售嫌质量低：`validate-scale-your-linkedin-ads/02 "Meta knows a lot about who you are personally"`。所以 B2B 服务商把 Meta 当补充和再营销渠道，不当主渠道（推断，课程没直接这么说）。
- 但按研讨会的说法，B2B 也不因"按职位找到的人太少"直接判不做，可以宽定向、靠素材把对的人筛出来：`b2b-demand-generation-fix-your-b2b-playbook/08 "targeting broad but having a super clear creative"`。

### 2. 目标和假设（课程）

- 目标、四段式假设、时长同 A 章第 2 节：`growth-strategy/28 "Why are you testing this channel?"`、`strategic-research-experimentation/10 "There are four main parts to every hypothesis."`
- 先把产品和理想客户画像对好：`validate-scale-your-meta-ads/02 "get the product and ideal customer avatar right"`。假设里要写"哪个画像、看到什么钩子、做什么动作"。
- 创意测试最短时间和花费见第 10 节，写进测试时长。

### 3. 受众和现状（部分课程）

- 做 2–3 个客户画像表：痛点、兴趣、会点和不会点的原因（`validate-scale-your-meta-ads/04`，讲课）；画像要对得上平台：`validate-scale-your-meta-ads/02 "you really need to make sure your avatar aligns"`。
- 群的用处是画像：群里的痛点、常提的工具和主页 → 选兴趣、写素材钩子；Meta 不能直接选"某个群的成员"（第 10 步 rubric 的 signals，业主流程）。
- 同行在不在投：Meta 广告资料库（免登录，第 10 步 probe），只读（课程没讲：第 10 步 probe 规则）。
- 现状取数（已有账户的受众、花费、素材表现）要业主给只读权限。

### 4. 选点（课程）

选点 = 受众（兴趣、类似受众、互动受众、宽泛）、版位、素材钩子、落地页。

- **先宽后窄**：`validate-scale-your-meta-ads/22 "start wide and then go narrow"`。受众阶梯：兴趣 → 类似受众（要有客户名单或转化数据）→ 数据驱动的宽泛投放（`validate-scale-your-meta-ads/23`，讲课）。没有名单和转化数据的新账户，类似受众先不做（课程没直接说，推断）。
- 创意顺序：钩子、创意、文案。钩子率目标 30–50%：`validate-scale-your-meta-ads/06 "aim for a 30 to 50% hook rate"`。
- 完整方案至少 5 个选点（兴趣词、素材钩子、落地页等），每个都追到第 4 步原话或第 6 步定位。

### 5. 设置清单（课程）

- 先装像素，再加服务器端接口，关注匹配率（`validate-scale-your-meta-ads/21`、`25`，讲课）。没追踪不开投（共用章 0.3）。
- 账户结构：冷（拉新）、热（再营销）、保留三层，小预算可合并，但三层都要有（`validate-scale-your-meta-ads/02`，讲课）。
- 系列类型从有转化的开始，出价起步用"最高量"，别一上来用成本上限：`validate-scale-your-meta-ads/16`（讲课，95% 的情况下上限设太低拿不到展示）。
- 权限给够不给多：`meta/meta-business-suite/01 "Ensure people have the appropriate permissions to perform their tasks."`（页面）
- 清单分权限和责任：`cro-agency-masterclass/08 "Use a checklist for scope, access, tools, communication, and reporting."`（页面）

### 6. 内容和信息（课程）

- 素材钩子来自买家反复问的和痛点：`content-strategy-demand-generation/17 "What questions are you just sick and tired of answering?"`
- 创意是分层测的：钩子、创意、文案各自对比，A 比 B 好要改善约 25%（`validate-scale-your-meta-ads/06`，讲课）。
- 竞品钩子用广告资料库的"最长在投"取 3–5 条，找反复出现的钩子、优惠和痛点（`improve-ad-performance-ai-competitor-research/03`、`08`）；竞品的数字要用多个模型交叉核对（同课 10）。不照抄竞品文案。
- 首批 8–12 条素材概念，每行挂选题编号（T）、原话编号（E）或事实编号（F）。

### 7. 渠道内的做法（课程）

- 起步顺序：画像 → 结构 → 转化系列 → 最高量出价 → 宽定向 → 创意测试（课 02–06、16、22）。
- 验证：赢家只占测试的一部分：`validate-scale-your-meta-ads/22 "your winners are only going to be 20 to 30% of the tests"`；每个系列里低于平均的创意至少停掉 80%：`validate-scale-your-meta-ads/22 "pausing at least 80%"`；ROAS 和 MER 都看，不只看平台自报的（讲课 22）。
- 新渠道一开始成本最高：`validate-scale-your-meta-ads/22 "usually the highest cost time for a brand"`，别因此追新平台：`validate-scale-your-meta-ads/22 "don't just jump over to the next channel"`。
- 放量：优先放拉新里已经有效的系列，每次小幅加预算；平台期就开新测试，不一次把新系列设得很大（`validate-scale-your-meta-ads/23`，讲课）。
- 冲突：Meta 课"先最高量"，LinkedIn 课恰好相反"先手动出价压低"（C 章第 7 节）。平台机制不同，不是矛盾，不能照搬。Meta 课用大受众宽定向放量，PPC 课教用画像和兴趣验证渠道，阶段不同。

### 8. 节奏（部分课程）

- 创意测试最少 5 天：`validate-scale-your-meta-ads/06 "spend at least $300 over five days"`（讲师例子，对应客单价约 $100，是客单价的 3 倍；我们的客户算法见第 10 节，不用 $300）。
- 90 天分周表：第 1–2 周画像、素材、追踪；第 3 周起创意测试；之后按周看钩子率、停掉最差的创意、小幅放量。阶段节点：`growth-strategy/29 "after 2 months we expect X, after 3 months Y"`。
- 一单要触达多次，不期待首击成交（`validate-scale-your-meta-ads/02`，约 $100 的产品平均 6–8 个触点，讲课）。
- 周分工课程没讲：growth-weekly 现有分工。

### 9. 投入（部分课程）

- 预算：**业主定**。门槛参考：月预算太低不值得自己管（见第 1 节）；预算平台期常出现在某个月预算附近：`validate-scale-your-meta-ads/17 "plateau usually around"`（讲师说约 $10,000–15,000 一个月，电商经验，不是我们的上限）。
- 预算结构：拉新约七成、再营销约三成，因品牌而变；小预算可合并成一个系列（`validate-scale-your-meta-ads/17`、`26`，讲课）。
- 工时同 A 章第 9 节（课程没讲：Claude 规则，找课关键词同 A 章）。

### 10. 衡量和过线（课程）

- 成功标准、预期值先写：`strategic-analytics-framework-ga4/03 "Defining success at the end of the campaign is too late"`。
- 创意测试的最小花费按客单价算，不写死：课程讲师的例子是客单价的 3 倍、至少 5 天（见第 8 节）。我们的客户按 profile 客单价乘 3 得到最低花费，业主定是否接受。
- 效率底线：MER（总收入除总广告花费，含所有渠道）：`validate-scale-your-meta-ads/17 "make sure that you're at a minimum of a three"`（电商增长阶段参考值，B2B 服务商不适用，见第 1 节）。B2B 服务商用线索成本和销售接受线索数，口径来自第 11 步 `assumed_rates.csv`。
- 看点击转化，别只看浏览转化；追踪不是 100% 准也能判，只要点击成本、转化率、客单价达到（`validate-scale-your-meta-ads/17`，讲课）。
- 量小互证：先导指标、业主定性反馈、前后对比互证，变化 20% 以上才当作改动带来的：`cro-agency-masterclass/11 "If it's 20% or more, it's probably because because of you"`。

### 11. 停线和结果处理（课程）

- 结果表同 A 章第 11 节：高于 → 放量（小步）；达标 → 同一结果两次才算赢；低于 → 先查原因再改，不行才停。
- 表现差就少花，不必花满预算（`validate-scale-your-meta-ads/22`，讲课）。
- **怎么测**：第一招钩子不灵换第二招：1) 换钩子（前三秒）；2) 换画像和兴趣；3) 换优惠；4) 换落地页。小预算少变体，不要同时做十个测试（`validate-scale-your-meta-ads/22`，讲课）。

### 12. 风险和红线（部分课程）

- 流量质量要看跳出率等后端指标：课程举例 Reddit 流量跳出率 95%，对照网站平均 60%，判为质量差（`validate-scale-your-meta-ads/22`，讲课）。
- 平台自报 ROAS 会重复归因，要有自己的数据对账（`validate-scale-your-meta-ads/22`，讲课）。
- 不冒充身份、不暴露他人个人信息：`meta/facebook-pages-groups/03 "You can’t use Facebook to misrepresent who you are or what you’re doing."`（页面）
- 广告审核、特殊类别（住房、就业、金融等）Meta 有定向限制：课程没讲：Claude 规则（待找课），找课关键词：Meta advertising policies special ad categories; Meta ad account restrictions。
- 我们不拿发布权限和支付权限（业主红线，课程没讲：CLAUDE.md 第 2 节）。

### 13. 业主要做的事（部分课程）

- 开广告账户和商务管理平台、绑付款方式、给我们只读权限、批准预算和素材（money、publish、login）。
- 权限给够不给多：`meta/meta-business-suite/01 "Ensure people have the appropriate permissions to perform their tasks."`（页面）
- 每周分钟数课程没讲：Claude 规则（待找课），找课关键词同 A 章第 13 节。

### 14. 线索交接（部分课程）

- 引第 10 步报告"线索交接"一节；Meta 的线索来自即时表单或落地页表单，即时表单的质量常被销售嫌（第 1 节）。写清楚谁几分钟内跟、问哪两三个问题：`experimentation-led-gtm/18 "within like 2 to 5 minutes"`、`experimentation-led-gtm/18 "What are the 2 or 3 questions I could ask"`。
- 自报来源开放填写：`b2b-gtm-strategy-get-10m-arr/08 "an open text field in our demo form"`。

### 15. 第一批交付（部分课程）

- 文件清单：2–3 个画像表、素材概念和钩子草稿（前三秒脚本）、受众定义、追踪方案、创意测试卡、竞品钩子表（来自广告资料库）。
- 草稿放 `plans/meta_ads_drafts/`，前缀 `mads_`（同 A 章第 15 节的登记说明）。视频类素材只写脚本，录制是业主的（record 硬停）。
- 素材字数和格式（主页简介字数等）：`meta/facebook-pages-groups/01 "This section has space for 255 characters."`（页面）

## C 章：LinkedIn 广告（linkedin_ads）

### 1. 结论和角色（课程）

- 开头照抄第 10 步该行，角色 = 增长渠道。
- 门槛逐条复核：
  - 客户价值：`validate-scale-your-linkedin-ads/02 "a lifetime value over about $10,000"`；低于约 5,000 就危险：`why-b2b-ads-fail-and-how-make-sure-yours-dont/01 "If it's below 5k, it starts to get dicey."`；5,000 到 10,000 更好，10,000 以上几乎不用想（同研讨会，讲师经验）。LTV 来自业主，没有就判 wait。
  - 能等：`validate-scale-your-linkedin-ads/02 "set aside at least 3 to 6 months"`。花几百到一千美元没成单就放弃是不对的（同课，讲课）。
  - 受众有职位、行业、公司特征，规模在 2–10 万，少于 300 人投不了（第 4 节）。
  - 月预算起点约 $5,000（北美，讲师参考值）：`validate-scale-your-linkedin-ads/19 "starting around $5,000 a month"`。**研讨会提醒这是个误区：不需要一上来就 $10,000 一个月**：`why-b2b-ads-fail-and-how-make-sure-yours-dont/01 "you don't necessarily need like 100k to get started"`（原文讲的是"不需要一大笔钱才能起步"这个误区）。我们的客户预算业主定，判门槛用 wait。
- 想先做个人品牌或思想领袖广告（TLA）的，需要有内部发言人能持续出纯教育内容（`improve-ad-efficiency-linkedin-thought-leader-ads/14`、`09`，页面和讲课）。
- 公司页广告触达越来越差，TLA 更被推荐（`improve-ad-efficiency-linkedin-thought-leader-ads/02` 页面）。

### 2. 目标和假设（课程）

- 目标、四段式假设、时长同 A 章第 2 节：`growth-strategy/28 "Why are you testing this channel?"`。LinkedIn 的测试时长按销售周期，至少 3–6 个月；数据够判断的最短时间 14 天（共用章 0.2）。
- 课程把一条 LinkedIn 活动拆成三要素：受众、信息、优惠，其中优惠最重要：`validate-scale-your-linkedin-ads/02`（讲课）。假设里要写出"给哪个受众什么优惠"。
- 冷流量前 90 天转化很少，别因此放弃：`why-b2b-ads-fail-and-how-make-sure-yours-dont/01 "converting a ton of that traffic in the next 90 days"`。所以第 2 节的假设和第 10 节的阶段基准要分开写：前 90 天看先导指标，后面才看线索质量。

### 3. 受众和现状（部分课程）

- 受众画像同 A 章第 3 节；LinkedIn 能定向到职位、职能、级别、技能、公司规模、行业、公司名单（课程说约 26 种）。
- 现状：已有自然内容和互动的基础（LinkedIn 个人号和公司页，见第 10 步 `collected_evidence.csv`）；有没有客户名单、网站访客池（再营销的前提，访客约 300 人以上才能投：`improve-ad-efficiency-linkedin-thought-leader-ads/08` 页面）。
- 零基础的小企业没有任何名单和访客池，课程说先从搜索和自然内容起步（`run-efficient-organic-and-paid-b2b-campaigns/09`，讲课）。

### 4. 选点（课程）

选点 = 受众定义、广告形式、阶段（冷、再营销一、再营销二）、优惠。

- 窄而准的定向：职能 + 级别 + 公司规模 + 行业，把规模压到 2–10 万；每次取消"受众扩展"和 LinkedIn 受众网络：`validate-scale-your-linkedin-ads/16 "turn off your LinkedIn audience expansion and your audience network"`。
- 受众规模：讲师认为 2–10 万就很好：`validate-scale-your-linkedin-ads/08 "if you have audiences that are between about 20,000 to 100,000, you're doing great"`。
- **冲突**：LinkedIn 官方帮助页建议内容广告和消息广告受众至少 30 万：`free/doc_linkedin-help-audience-size/00 "For Sponsored Content and Sponsored Messaging, we suggest a minimum of 300,000"`；官方的最低可投门槛是 300：`free/doc_linkedin-help-audience-size/00 "The minimum audience size required for an ad set is 300 member accounts"`。官方还说"限制规模会伤害最初的活动"：`free/doc_linkedin-ad-targeting-best-practices/00 "Limited scale will hurt your initial campaigns"`。课程优先于平台建议（业主 2026-12-12），按讲师取 2–10 万；第一个月数据出来后看展示和成本再定（这一句是做法，课程没讲：Claude 规则，找课关键词：LinkedIn audience size cost per click B2B）。
- 三阶段漏斗：阶段 1 冷受众（视频、思想领袖广告、文档广告）；阶段 2 对阶段 1 互动者再营销；阶段 3 对阶段 2 互动者再营销，CTA 如约演示、免费审计。三阶段必须互相排除：`validate-scale-your-linkedin-ads/11`、`12`（讲课）。
- 竞品广告：LinkedIn 广告库在课程资源里列过，但没有逐字稿，不写查法：`plan-validate-and-scale-your-ppc-campaigns/14` 页面（只有页面描述）。

### 5. 设置清单（课程）

- 装 Insight Tag、建转化；有条件加转化接口（`validate-scale-your-linkedin-ads/02`、`28`，讲课）。
- 目标类型首选"网站访问"（只为链接点击付费）：`validate-scale-your-linkedin-ads/06`（讲课）。
- **取消默认设置**：最大投放是最贵的出价方式：`validate-scale-your-linkedin-ads/17 "maximum delivery is the most expensive way to pay for your traffic"`；日预算可超 50%：`validate-scale-your-linkedin-ads/16 "overspend your daily budget by up to 50%"`；高价值点击加价、受众扩展、受众网络全部关掉。
- 命名含 A/B 标记和日期、测试日志（`validate-scale-your-linkedin-ads/31`，讲课）。
- 公司页要有、发言人个人号要能发 TLA：TLA 只支持文字、单图、视频帖，文档、投票、多图、文章不行（`improve-ad-efficiency-linkedin-thought-leader-ads/09` 页面）。
- 权限和清单同 B 章第 5 节。

### 6. 内容和信息（课程）

- 优惠最重要，给"此刻就有用"的东西：内容、咨询、免费审计（`validate-scale-your-linkedin-ads/02`，讲课）。
- TLA 内容要纯教育、不带销售腔：`improve-ad-efficiency-linkedin-thought-leader-ads/03 "Content is purely educational"`（页面）；视频按七项公式打分（前两秒钩子、字幕、纯教育等），5 分以上才作首个 TLA（`improve-ad-efficiency-linkedin-thought-leader-ads/03`、`09`，页面）。
- 测试顺序：广告类型 → 目标类型 → 优惠 → 创意 → 文案 → 落地页（`validate-scale-your-linkedin-ads/14`，讲课）。
- 首批 8–12 条创意，每行挂选题编号（T）、原话编号（E）或事实编号（F）。发言人出镜和录制是业主的（record）；脚本我们写。

### 7. 渠道内的做法（课程）

- **出价**：默认最大投放最贵，改手动 CPC，起始出价远低于平台建议，几个工作日看花费能否接近日预算，不够再小步加（`validate-scale-your-linkedin-ads/16`、`17`、`19`，讲课）。链接点击率低于 0.45% 暂停检查，0.45–1% 靠出价控制量，高于 1% 才考虑最大投放（`validate-scale-your-linkedin-ads/16`，讲课）。
- **冷流量要晚**：先搭基础，再做 LinkedIn 再营销，铺开再营销，最后才引入 LinkedIn 冷流量；一开始就把预算全放冷流量，没结果就走人是最大的坑：`why-b2b-ads-fail-and-how-make-sure-yours-dont/01 "start with retargeting and not a cold"`、`why-b2b-ads-fail-and-how-make-sure-yours-dont/01 "LinkedIn retargeting starts to make a lot of sense"`。
- **冲突（起步顺序）**：`validate-scale-your-linkedin-ads/11`（三阶段漏斗，阶段 1 就是冷受众）和上面的研讨会（先再营销、后冷流量）讲法不同。取舍：有搜索、网站访客池的先做再营销；零名单零访客池的，课程说先从搜索和自然内容起步（第 3 节），再进冷受众。写进方案第 7 节并说明选了哪种。
- **放量顺序**：新受众 → 同一受众换定向类型 → 加不同库存的广告类型 → 最后才加预算和出价（效率会降）；每次改一项，下降就退回（`validate-scale-your-linkedin-ads/18`、`32`，讲课）。
- **TLA**：静态 TLA 和视频 TLA 的起步设置、读数在第 10 节；点击率低于 3% 暂停换帖，不先改出价：`improve-ad-efficiency-linkedin-thought-leader-ads/07 "Pause this post. Add a new eligible post with a stronger hook."`（页面）。
- 测试期别陷进优化：`growth-strategy/28 "Don't get caught in optimization phase"`。

### 8. 节奏（部分课程）

- 90 天分周表：第 1–2 周追踪、受众、素材；第 3 周起上线；前 2–4 个工作日跑手动低出价观察花费；之后每周看链接点击率和频次。预算漏斗分配：第 1 个月顶部占比最高，第 3 个月前后约一半给顶部、一半给中底部（`validate-scale-your-linkedin-ads/19`，讲课）。
- 阶段节点：`growth-strategy/29 "after 2 months we expect X, after 3 months Y"`。
- TLA 起步至少花满 48 小时、总花费到门槛才评价：`improve-ad-efficiency-linkedin-thought-leader-ads/07 "minimum 48h spend, at least $30 total"`（页面练习的参考值，业主定实际金额）。
- 周分工课程没讲：growth-weekly 现有分工。

### 9. 投入（部分课程）

- 预算：**业主定**。门槛参考：月预算约 $5,000 起、撑 3–6 个月，LTV 约 $10,000 时预算至少等于甚至两三倍它才有证明力（`validate-scale-your-linkedin-ads/02`，讲课）。**这些是课程的北美参考值，只用来判 wait、不写成我们的建议金额。**
- 北美点击成本高（课程讲师给 $10 以上），单价撑不住就别开（`validate-scale-your-linkedin-ads/02`，讲课）。
- 工时：我们每周起草创意和读数；发言人（TLA）要业主或其专家出面；代理商不要交给"随便什么说会 LinkedIn 的代理"，要问对方怎么保持更新、每周多少时间（`validate-scale-your-linkedin-ads/31`，讲课）。小时数课程没讲：Claude 规则（待找课），找课关键词同 A 章第 9 节。

### 10. 衡量和过线（课程）

- 统计意义的门槛随指标层级变（讲师经验）：顶层指标（点击率、CPC）约 `validate-scale-your-linkedin-ads/03 "statistical significance after spending about $1,000 total"`；中层（转化率、CPL）需要多得多；底层（成交率）更多（同课，讲课）。小客户的预算过不了底层门槛，所以按先导指标和销售接受线索来判，量小不做显著性检验。
- 基准（讲课，`validate-scale-your-linkedin-ads/04`）：信息流链接点击率约 0.45%；低摩擦内容下载转化率约 10–15%，高摩擦（约谈、买）约 1–5%；视频观看率约 25%；消息打开率约 55%。低于基准先查创意和主题行。
- **质量比成本重要**：LinkedIn 点击和线索更贵，要看到后端——到会率、每个销售接受的线索成本（`validate-scale-your-linkedin-ads/03`，讲师客户案例：每线索贵约三倍，但每个销售接受线索成本不到对方一半）。
- TLA 读数（页面）：静态 TLA 互动率 > 4%、每次互动成本 < $1.50；视频 TLA 互动率 > 3%（`improve-ad-efficiency-linkedin-thought-leader-ads/04`）。
- 先导指标：`fix-abm-measurement-funnel-attribution-and-outcome-modeling/02 "Pick 3 to 5 leading indicators that show progress before revenue"`。
- 阶段基准：第 2 个月看先导指标，第 3 个月看方向，第 6 个月看后端质量和去留（`align-sales-marketing-and-leadership-b2b/02 "Brand recall takes three to six months of dedicated effort"` 讲品牌，这里借来作周期参照，课程没直接说广告）。
- 粗算比率取第 11 步 `assumed_rates.csv`，客户版只写量级。

### 11. 停线和结果处理（课程）

- 结果表同 A 章第 11 节；LinkedIn 的特别规则：
  - 创意链接点击率低于 0.45% 先暂停检查（讲课 16）；TLA 点击率低于 3% 暂停换帖（页面 07）。
  - 前 90 天冷流量转化少是正常的，别在这时停（第 2 节）。
  - 先导指标 3 个月仍不行才停：`b2b-experimentation-overlooked-growth-lever/01 "also pull the plug"`。
- 同一结果两次才算赢：`experimentation-led-gtm/03 "hit success twice before you declare a win"`。
- **怎么测**：第一招不灵换哪招：1) 换优惠；2) 换受众切法（职能 + 级别换行业）；3) 换广告形式（文档、视频、TLA）；4) 换阶段（先再营销）。每次只改一项，用测试日志记。

### 12. 风险和红线（部分课程）

- 成本高、周期长、互动率低，用户一个月只登录几次（`validate-scale-your-linkedin-ads/02`，讲课）。
- 默认设置会多花钱（第 5 节）；对话广告每封付费、点击成本很高（`validate-scale-your-linkedin-ads/04`，讲课）。
- 发言人帖的内容要经本人同意，不替人编观点、不编经历：profile 红线 + CLAUDE.md 第 3 节红线 1。TLA 的帖子权限在发言人个人号，发布由本人点（publish）。
- 不点名个人和第三方：`meta/facebook-pages-groups/03 "Content can’t identify individuals by name, convey their personal information or facilitate identity theft."`（页面，Facebook 的规则，借来作通用底线）
- 广告政策和账户验证见 A 章第 12 节。

### 13. 业主要做的事（部分课程）

- 开广告账户、绑付款、给只读权限、批准预算（money）、发言人审稿和点发布（publish）、拍视频（record）、出名单（客户名单和目标公司名单）。
- 没有数据访问没法优化：`cro-agency-masterclass/08 "You cannot optimize if you don't have access to data."`
- 每周分钟数课程没讲：Claude 规则（待找课），找课关键词同 A 章第 13 节。

### 14. 线索交接（部分课程）

- 引第 10 步报告"线索交接"一节；LinkedIn 线索来自文档下载、即时表单、消息回复、落地页预约，写明各入口谁跟。
- 谁几分钟内跟、两三个筛选问题：`experimentation-led-gtm/18 "within like 2 to 5 minutes"`、`experimentation-led-gtm/18 "What are the 2 or 3 questions I could ask"`；自报来源开放填写：`b2b-gtm-strategy-get-10m-arr/08 "an open text field in our demo form"`。
- 低摩擦的内容下载线索还不算销售线索，要二次培育（课程没讲：Claude 规则（待找课），找课关键词：content download lead nurture B2B; MQL to SQL handoff）。

### 15. 第一批交付（部分课程）

- 文件清单：受众定义（含规模估计和排除关系）、三阶段漏斗图、手动出价起步表（出价数由业主和第一周数据定）、3–5 条创意草稿、TLA 资格和内容审计、追踪方案、测试卡。
- 草稿放 `plans/linkedin_ads_drafts/`，前缀 `lia_`（同 A 章第 15 节的登记说明）。注意 LinkedIn 自然帖草稿的前缀 `li_` 已被占用，别混。
- TLA 的帖子文字草稿：用 growth-weekly 格式（`>` 英文块 + `中文：` 行 + 依据标签），由发言人本人去发。

## D 章：购物广告和 PMax（shopping_ads）

本章依据最弱。只在 B2B 电商、B2C 电商象限评（第 0 步）。课程只有 PPC 课（B2B 电商和 B2C 电商例子的几课）、实验课一节、AI Max/PMax 研讨会；其余是 Google 官方帮助页和 Aaron Young 的 YouTube 教程（免费材料，不是课），写"课程没讲：<来源>"。**没有任何一课专讲 Merchant Center 商品数据质量。**

### 1. 结论和角色（部分课程）

- 开头照抄第 10 步该行，角色 = 增长渠道，象限 BE、CE。
- 门槛：能在线下单、有 Merchant Center 商品数据，没有就 fail；装不上转化追踪或没有预算就 wait；PMax 要先有足够转化，不够先跑标准购物广告或搜索（第 10 步 rubric，只影响做法）。
- PMax 的位置：`use-ai-max-and-pmax-b2b-without-losing-lead-quality/01 "Pmax is if you have enough data."`；讲师给的量是每周约 30 个转化：`use-ai-max-and-pmax-b2b-without-losing-lead-quality/01 "30 conversions a week"`（讲师经验值）。
- 购物广告用商品数据决定在哪些搜索里出现，不用关键词：`free/doc_googleads-shopping-ads/00 "Shopping ads use your existing Merchant Center product data"`。免费材料，非课程。
- 购物广告和 PMax 的区别和选择：官方说两者都能出购物广告，PMax 覆盖更多版位（`free/doc_googleads-shopping-ads/00`）。新账户先标准购物还是直接 PMax：课程没讲：Claude 规则（待找课），找课关键词：Google Shopping vs Performance Max for new accounts; standard Shopping campaign structure 2026。

### 2. 目标和假设（部分课程）

- 目标、四段式假设同 A 章第 2 节：`strategic-research-experimentation/10 "There are four main parts to every hypothesis."`
- PMax 测试的写法：用实验工具对比 PMax 和标准购物：`google-ads-experiments/07 "test Performance Max versus a standard Shopping campaign"`。假设写"因为……有足够转化 → 开 PMax 对照标准购物 → 预期……的 ROAS 或订单变化 → 用……衡量"。
- 测试时长：官方说学习期可能要两周：`free/doc_googleads-shopping-onboarding/00 "Your campaign may require up to 2 weeks to learn."`（免费材料）；共用章 0.2 的天数同样适用。

### 3. 受众和现状（没有课）

- 课程没讲：Google 官方帮助页 `free/doc_googleads-shopping-onboarding/00` 和 `free/doc_googleads-pmax-getting-started/00`（准备商品数据、关联账户）。现状要看：商品数、数据有没有错误、商品图和价格是否完整（Merchant Center 诊断页）。取数需要业主给只读权限。
- 受众画像沿用 PPC 课第 11 课（B2C 电商）的写法：购物行为、触发购买、需要的信息（图、尺码、评价）：`plan-validate-and-scale-your-ppc-campaigns/11`（讲课，无逐字）。

### 4. 选点（部分课程）

选点 = 商品分组、商品标题和属性、国家、受众信号。

- 购物广告用商品属性匹配搜索：`free/doc_googleads-shopping-ads/00 "Shopping ads use the product attributes you defined in your Merchant Center data feed"`。所以"选点"是选哪些商品先投，不是选词。先投毛利合适、评价好、库存稳的商品（课程没讲：Claude 规则，找课关键词：Shopping campaign product segmentation margin; Merchant Center feed optimization）。
- 受众信号：PMax 里放观察用的受众，AI 用它判断你的客户是谁：`use-ai-max-and-pmax-b2b-without-losing-lead-quality/01`（讲课，无逐字）。排除现有客户：`use-ai-max-and-pmax-b2b-without-losing-lead-quality/01 "you can exclude your existing customers"`。
- 品牌词：保护品牌用，没人投你的品牌词可以不管；PMax 偷品牌词的问题用品牌排除和否定词解决：`ppc-marketing-era-ai-hyper-charged-or-overhyped/01 "keep testing and iterating on brand"`。
- 完整方案至少 5 个商品分组或类目。

### 5. 设置清单（部分课程）

- 关联 Merchant Center 和 Google Ads：需要同一个邮箱账号，不然看不到关联选项：`free/yt_aaronyoung-google-shopping-setup-2026/00 "If you don't have these two accounts under the same email"`（后半句：看不到关联选项）。免费材料，非课程。
- 转化追踪必须先有：`free/doc_googleads-shopping-onboarding/00 "Set up conversion tracking for your website."`；追踪没开，花费可能被限：`free/doc_googleads-shopping-onboarding/00 "If conversion tracking is not active, Google Ads may limit your campaign spend."`
- 活动目标只留购买，其余（加购、注册）设成次要目标，免得出价学错：Aaron Young 教程（同上 `free/yt_aaronyoung-google-shopping-setup-2026/00`，讲课，无逐字）。
- 追踪的最简方案：GA4 加增强型转化，再升级：`use-ai-max-and-pmax-b2b-without-losing-lead-quality/01 "start with the simplest thing possible"`；追踪数据质量是 AI 活动的前提（同课）。
- 命名规范：`use-ai-max-and-pmax-b2b-without-losing-lead-quality/01 "naming convention is actually really important"`。
- 审核：新建活动要 1–2 天审核（官方帮助页，免费材料）。

### 6. 内容和信息（没有课）

- 课程没讲：商品标题、图片、描述怎么写成购物广告。官方说 Google 可能用页面和 AI 内容丰富你的广告，可以在设置里关闭（`free/doc_googleads-shopping-ads/00`，免费材料）。素材由商品数据决定，不是写广告文案。
- 商品标题、属性优化课程没讲：Claude 规则（待找课），找课关键词：Merchant Center product title optimization; Google Shopping feed best practices。

### 7. 渠道内的做法（部分课程）

- **起步顺序**（Aaron Young 教程，免费材料）：关联 Merchant Center → 新建活动选"销售"→ 选购物 → 起步出价手动 CPC 或最大化点击 → 尽快转目标 ROAS：`free/yt_aaronyoung-google-shopping-setup-2026/00 "we want to eventually move over to a target row as quick as possible"`（转录里 ROAS 被写成 row）。已有转化数据的账户可直接用最大化转化价值（同教程，讲课）。
- **AI 活动的缩放路径**（课程）：`use-ai-max-and-pmax-b2b-without-losing-lead-quality/01` 的路径：先搜索最大化转化 → 攒到一些转化 → AI Max → 再扩到 PMax。
- **PMax 的控制很弱**：`google-ads-experiments/07 "you can't exclude any of those properties, you can't really control anything"`。PMax 可以排除品牌词，也可以排除现有客户。
- **垃圾转化**：没有线下转化回传，会为垃圾转化优化：`ppc-marketing-era-ai-hyper-charged-or-overhyped/01 "they'll just keep optimizing for conversion spam"`；B2B 电商要把线下成交回传。
- **冲突**：官方帮助页说 PMax 是"最大化线上销量"的最好办法（`free/doc_googleads-shopping-onboarding/00`，官方偏向自动化）；课程讲师多说小量要先标准购物或搜索，转化够了再 PMax。按"课程优先"取后者。
- 竞品：购物广告没有课程讲的竞品查法。

### 8. 节奏（没有课）

- 课程没讲：购物广告的周节奏。借 A 章第 8 节：第 1–2 周做商品数据、追踪、关联；第 3 周起上线；14 天内不动预算；之后每周看商品层面表现。这是借来的做法，不是购物广告专门的课程依据：Claude 规则（待找课），找课关键词：Google Shopping campaign optimization cadence; ecommerce paid search weekly routine。
- 官方说学习期可能要两周（第 2 节）。

### 9. 投入（部分课程）

- 预算：**业主定**。倒推法同共用章 0.2：目标回报率 × 预算 = 收入，需要多少订单、多少点击、CPC 够不够：`plan-validate-and-scale-your-ppc-campaigns/17 "In this formula, 100% would mean you were to break even"`；ROAS 要和客单价、利润一起看：`plan-validate-and-scale-your-ppc-campaigns/17 "how much you're willing to pay to acquire the customer"`（LTV 一句）。
- Aaron Young 的例子用"目标点击数 × CPC"定起步预算（教程，免费材料）；课程的 AI 活动讲师说用目标 CPA 的 3 倍作为得出结论的花费：`use-ai-max-and-pmax-b2b-without-losing-lead-quality/01 "spending three X your CPA target to get enough data to make a decision"`。
- 工时同 A 章第 9 节（课程没讲：Claude 规则，找课关键词同 A 章）。

### 10. 衡量和过线（部分课程）

- 成功标准事先写：`strategic-analytics-framework-ga4/03 "Defining success at the end of the campaign is too late"`。
- 电商看直接收入和 ROAS，同时看有没有带来别的效果（品牌搜索、直接访问）：`plan-validate-and-scale-your-ppc-campaigns/26 "we want direct revenue, we want positive ROAS"`。
- 没有转化追踪就别判：共用章 0.3。
- 阶段基准：第 2、3 个月两个节点，同 `growth-strategy/29 "after 2 months we expect X, after 3 months Y"`。
- 统计显著性：实验工具可做对比，没达显著也可决策：`google-ads-experiments/05 "don't be afraid to make that call without stat sig"`。
- 购物广告专属的指标（商品层面表现、点击份额）课程没讲：Claude 规则（待找课），找课关键词同第 6 节。

### 11. 停线和结果处理（部分课程）

- 结果表同 A 章第 11 节。PMax 的专门一条：量不够时回退到标准购物或搜索（`use-ai-max-and-pmax-b2b-without-losing-lead-quality/01 "Pmax is if you have enough data."`）。
- 同一结果两次才算赢：`experimentation-led-gtm/03 "hit success twice before you declare a win"`。
- **怎么测**：第一招不灵换哪招：1) 缩小商品范围；2) 换出价目标；3) 回标准购物；4) 修商品数据。

### 12. 风险和红线（部分课程）

- 商品政策和广告主验证：账户可能被要求验证（`free/doc_googleads-advertiser-verification/00 "Google Ads will pause your account until you complete advertiser verification"`，免费材料）。
- 受限行业（法律、金融、健康）用 AI 活动更冒险（`use-ai-max-and-pmax-b2b-without-losing-lead-quality/01 "if you're in legal finance or health"`）。
- 地区限制：官方帮助页提到意大利因临时禁令暂时下架部分购物广告（`free/doc_googleads-shopping-ads/00`，只影响该国，业务市场含意大利时再查；免费材料）。
- 文案红线、发布和支付权限同 A 章第 12 节。

### 13. 业主要做的事（没有课）

- 课程没讲：CLAUDE.md 第 2 节硬停。业主要：开 Merchant Center 和广告账户、关联、上传或同步商品数据、批准预算（money）、点上线（publish）、给只读权限。分钟数课程没讲：Claude 规则（待找课），找课关键词同 A 章第 13 节。

### 14. 线索交接（没有课）

- 课程没讲：购物广告的"线索"是订单；售后和询价入口按第 10 步报告"线索交接"一节。B2B 电商有询价表单的，同 A 章第 14 节。Claude 规则（待找课），找课关键词：B2B ecommerce quote request follow-up; Shopping ads lead capture。

### 15. 第一批交付（没有课）

- 课程没讲：文件清单由 Claude 规则定：商品分组表、需要修的商品数据清单（标题、属性、图）、转化追踪方案、测试卡（标准购物 vs PMax）、否定词和品牌排除表。
- 草稿放 `plans/shopping_ads_drafts/`，前缀 `shop_`（同 A 章第 15 节的登记说明）。商品数据改动由业主在 Merchant Center 里做（login），我们写清单。

## E 章：Google 本地服务广告（lsa）

2026-12-14 补。本章依据偏弱：课程只有 BrightLocal 一门本地服务广告课的大纲页（没有逐字稿）和 Whitespark 排名因素报告里的一节。按线索付费，和 A 章按点击付费分开写；共用章 0.1–0.3 的红线、预算倒推、追踪照用。

### 1. 结论和角色（部分课程）

- 开头照抄第 10 步该行，角色 = 增长渠道。按真实来电付费，不按点击：`brightlocal/academy-syllabus-login-required/04 "only pay when a real customer calls"`（页面）。
- 开放了的行业里它占结果页顶部：`whitespark/local-search-ranking-factors-2026/01 "they dominate the top of the search results and steal a large share of clicks"`。
- 和 Google 商家资料共用资料和评论（第 10 步组合检查写共用）；商家资料被停用时广告也停：`whitespark/local-search-ranking-factors-2026/01 "they won’t be able to run Local Services Ads (LSAs) while it's suspended"`。

### 2. 目标和假设（部分课程）

- 测试卡前半同 A 章第 2 节，四段式：`strategic-research-experimentation/10 "There are four main parts to every hypothesis."`。假设写"因为本地结果页顶部有同行的本地服务广告 → 开本地服务广告、按线索付费 → 预期每月多少条合格来电 → 用平台线索记录和自报来源衡量"。
- 测试时长 1–3 个月：`growth-strategy/28 "Are you going to give it one, two, three months?"`。

### 3. 受众和现状（部分课程）

- 结果页顶部有几家 Google Guaranteed 或 Google Screened（第 10 步采证，带日期）；自家商家资料的评论数和近 30 天新增（`local.md` A 章第 3 节的现状表）。Guaranteed 的意思：`brightlocal/local-seo-handbook/29 "Google will back the work of the business"`。
- 资质审核要哪些材料（执照、保险、背景调查）课程没讲：Claude 规则（待找课），找课关键词：LSA verification requirements; Google Guaranteed background check。材料齐不齐是业主事实。

### 4. 选点（部分课程）

- 选服务类目和服务区域。Whitespark 报告列的四个排名因素是预算和出价、评论、服务选择、响应速度（`whitespark/local-search-ranking-factors-2026/01`，列表，无逐字）。只勾真做的服务，不勾凑数的服务（课程没讲：Claude 规则（待找课），找课关键词：LSA service selection）。

### 5. 设置清单（部分课程）

- 业主本人登录开账户、交资质材料（login、money 硬停，共用章 0.1）。
- 先把商家资料完善（`local.md` A 章第 5 节），名称、地址、电话和广告资料一致。
- 来电记录和线索回填表（第 14 节）。平台后台每一步怎么点课程没讲（只有大纲页）：Claude 规则（待找课），找课关键词：Local Services Ads setup step by step。

### 6. 内容和信息（没有课）

- 课程没讲：本地服务广告没有广告文案可写，展示内容来自资料、评论和资质徽章（Claude 规则（待找课），找课关键词：LSA profile optimization）。我们准备商家简介、服务清单、营业时间和照片，事实取第 3 步事实表编号。

### 7. 渠道内的做法（部分课程）

- 评论：评分、数量和最近有没有新评论都算：`whitespark/local-search-ranking-factors-2026/01 "Review Recency seems to be a significant factor"`；请评价的做法同 `local.md` B 章。
- 响应速度是排名因素之一：来电和消息尽快接，接不到的当天回拨。
- 出价先用平台建议值，按合格线索成本调；不合格线索按平台规则申请退回（课程没讲：Claude 规则（待找课），找课关键词：LSA lead dispute; LSA bidding strategy）。

### 8. 节奏（没有课）

- 课程没讲：借 A 章第 8 节：每天接线索，每周看线索质量和成本，每月对账。Claude 规则（待找课），找课关键词：Local Services Ads weekly optimization。

### 9. 投入（部分课程）

- 预算：业主定。倒推法同共用章 0.2，按线索付费时测试预算 = 目标线索数 × 平台给的线索单价估算。要输得起：`plan-validate-and-scale-your-ppc-campaigns/16 "be willing to lose their entire ad budget on the test"`。接电话、回线索的工时算业主或前台的。

### 10. 衡量和过线（部分课程）

- 成功标准事先写：`strategic-analytics-framework-ga4/03 "Defining success at the end of the campaign is too late"`。看合格线索数、每条合格线索成本、成交；第 2、3 个月两个节点：`growth-strategy/29 "after 2 months we expect X, after 3 months Y"`。

### 11. 停线和结果处理（部分课程）

- 结果表同 A 章第 11 节；同一结果两次才算赢：`experimentation-led-gtm/03 "hit success twice before you declare a win"`。

### 12. 风险和红线（部分课程）

- 商家资料被停用会连带停广告（第 1 节），资质和营业证明材料要备好。资料里只写 profile 允许的说法，价格只用 profile 价格短语（CLAUDE.md 第 3 节）。

### 13. 业主要做的事（没有课）

- 课程没讲：CLAUDE.md 第 2 节硬停。业主开账户、交资质、批预算、接电话、批准上线。

### 14. 线索交接（部分课程）

- 来电和表单几分钟内跟：`experimentation-led-gtm/18 "within like 2 to 5 minutes"`；字段同第 10 步报告"线索交接"一节。

### 15. 第一批交付（没有课）

- 课程没讲：Claude 规则。服务类目和区域表、资料文字（简介、服务清单）、资质材料清单、线索回填表、测试卡。草稿放 `plans/lsa_drafts/`，前缀 `lsa_`。

## F 章：展示、视频和其他平台广告（display_video_ads）

2026-12-14 补。范围见第 10 步 rubric：Google 展示广告和再营销、YouTube 视频广告、TikTok、Pinterest、Quora、Reddit 广告；搜索广告（含 Microsoft）在 A 章，Meta 平台上的再营销在 B 章。

### 1. 结论和角色（课程）

- 开头照抄第 10 步该行，角色 = 增长渠道。网站有一定流量才先做再营销，不直接打冷受众：`growing-appsumo-80m-performance-marketing/04 "minimum of 5,000 to 10,000 uniques a month"`、同课 `"I would go first to retargeting."`。
- 其他平台是主力付费渠道跑通后的扩量：`plan-validate-and-scale-your-ppc-campaigns/29 "have you considered looking at Snapchat, TikTok, Reddit, Quora."`。

### 2. 目标和假设（部分课程）

- 四段式同 A 章第 2 节：`strategic-research-experimentation/10 "There are four main parts to every hypothesis."`。
- TikTok 这类是短期渠道：`growth-strategy/29 "These can deliver quick boosts, but the results often drop off just as quickly."`，所以测试卡写第 2、3 个月有没有掉。

### 3. 受众和现状（部分课程）

- 网站月独立访客（GA4，业主给只读权限）；同行在 Google 广告透明中心、Meta 广告资料库里有没有视频或展示广告（共用章 0.4）。
- 从零起步没有暖受众：`run-efficient-organic-and-paid-b2b-campaigns/09 "you have no warm retargeting audiences"`，这时第 10 步判 wait。

### 4. 选点（课程）

- 再营销名单：网站访客、看过视频的人、填了一半表单的人。B2B 可以用展示和视频再营销：`b2b-demand-generation-fix-your-b2b-playbook/08 "retarget with display ads, but also with video content on YouTube"`。
- 冷受众先试 YouTube 前贴片：`growing-appsumo-80m-performance-marketing/04 "show YouTube ads. So pre role ads at the beginning of YouTube videos."`。

### 5. 设置清单（部分课程）

- 追踪先于花钱（共用章 0.3）。再营销要先装好标签或像素、建受众名单；名单怎么建课程没讲细节：Claude 规则（待找课），找课关键词：retargeting audience setup GA4; YouTube remarketing list。

### 6. 内容和信息（部分课程）

- 再营销的素材讲第一次没说完的话（证明、案例、引流品）；视频素材复用 `video.md`。视频开头几秒讲清是谁、给谁课程没讲：Claude 规则（待找课），找课关键词：YouTube ad hook first 5 seconds。

### 7. 渠道内的做法（部分课程）

- 展示广告点击便宜但质量低：`growing-appsumo-80m-performance-marketing/04 "This can be a very cheap method of advertising."`、同课 `"it can also lead to a lot lower source of traffic"`；只拿来再营销，不拿来冷拉新。
- 测试窗口要把渠道里的几种形式都试到：`growth-strategy/28 "we should have actually also tried display ads"`。

### 8. 节奏（没有课）

- 课程没讲：借 A 章第 8 节，14 天内不动预算，之后每周看。Claude 规则（待找课），找课关键词：display retargeting optimization cadence。

### 9. 投入（部分课程）

- 预算业主定，倒推法同共用章 0.2；要输得起：`plan-validate-and-scale-your-ppc-campaigns/16 "be willing to lose their entire ad budget on the test"`。

### 10. 衡量和过线（部分课程）

- 成功标准事先写：`strategic-analytics-framework-ga4/03 "Defining success at the end of the campaign is too late"`。再营销看回访后的线索，冷受众看每条线索成本；只看过没点的转化不算成绩（课程没讲：Claude 规则（待找课），找课关键词：view-through conversion attribution）。

### 11. 停线和结果处理（部分课程）

- 结果表同 A 章第 11 节；同一结果两次才算赢：`experimentation-led-gtm/03 "hit success twice before you declare a win"`。

### 12. 风险和红线（部分课程）

- 频次太高招人烦、平台政策和受限行业：课程没讲细节：Claude 规则（待找课），找课关键词：retargeting frequency cap。文案红线、发布和支付权限同 A 章第 12 节。

### 13. 业主要做的事（没有课）

- 课程没讲：CLAUDE.md 第 2 节硬停。业主开账户、装标签授权、批预算、点上线。

### 14. 线索交接（部分课程）

- 同 A 章第 14 节：`experimentation-led-gtm/18 "within like 2 to 5 minutes"`。

### 15. 第一批交付（没有课）

- 课程没讲：Claude 规则。再营销名单定义、素材清单（复用视频和图）、追踪方案、测试卡。草稿放 `plans/display_video_ads_drafts/`，前缀 `dva_`。
