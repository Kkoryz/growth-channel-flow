# 付费渠道课程笔记（Google 搜索/PMax/AI Max、Meta、LinkedIn、其他）

说明：来源路径均省略前缀 `D:/korey_seo/scratch_offload/`，课程在 `cxl_1209/courses/` 下，简写为 `课程名/文件名`。引语为英文原文（≤15 词）。没有逐字依据的标"（推断）"。数字例子均写明是谁的例子。

## 0. 资料缺口（先看）

- `use-ai-max-and-pmax-b2b-without-losing-lead-quality`、`ppc-marketing-era-ai-hyper-charged-or-overhyped`、`why-b2b-ads-fail-and-how-make-sure-yours-dont`、`why-your-linkedin-ads-are-invisible-and-what-actually-works-now`、`use-ai-spy-your-competitors-ads-and-beat-them`：这 5 个目录写本文件时是空的（免费网络研讨会，当时没抓到逐字稿），只有 `cxl_1209/intro/free-webinar-*.explore.txt` 的介绍文字；2026-12-13 已都有第 01 课逐字稿，本文件没回改，渠道手册 `growth-channel-ops/references/paid.md` 已用前三个。所以写本文件时 **AI Max 没有任何操作细节**，只有一句介绍："They can also burn budget fast when your inputs are weak."（`intro/free-webinar-use-ai-max-and-pmax-b2b-without-losing-lead-quality.explore.txt`）。设计时不能写 AI Max 的具体设置、预算或阈值。
- `improve-campaign-performance-through-ai-competitor-ad-analysis` 与 `improve-ad-performance-ai-competitor-research` 内容重复，只读了后者。
- PPC 课 `plan-validate-and-scale-your-ppc-campaigns/14_competitive-research-demos`：只有"搜索"那段逐字稿，"社交（Meta/LinkedIn 广告库）"和"SpyFu"两段逐字稿没抓到，只有页面描述。
- `local_b2c_courses_1210/meta/`：基本是 Meta 官方的自然内容（主页、群组、Instagram 日常运营）课程。广告相关只有"推广帖子/Stories 广告在 Ads Manager 里设预算、受众、排期"这类介绍，**没有预算、时长、阈值**，不能当判断依据。

---

## 1. Google 搜索广告（含 PMax、AI Max、YouTube/Display、Bing）

来源课程：`plan-validate-and-scale-your-ppc-campaigns`（Paid Media Pros 两位讲师）、`google-ads-beginners`、`google-ads-experiments`（Susan Wenograd）。

### a) 什么条件下值得测

1. **关键词规划器有对应词**。用常识词在 Keyword Planner 里查，看有没有像样的建议词和量；一个都没有就不是好渠道。
   - 引语："you just don't see the suggestions come back"（`plan-validate-and-scale-your-ppc-campaigns/12_selecting-ad-channels.transcript.txt`）。
   - 课程例子（餐饮供应商）："restaurant meat supplier"月搜索 100~1000；过滤掉 equipment 后还有 halal meat suppliers、wholesale meat suppliers 等变体，但"量不大"。（同上）
2. **有明确意图的买家会主动搜**。新品牌/新品类没人搜，搜索抓不到需求，要靠别的渠道造需求。
   - 引语："They can't search for something that they don't know exists."（`plan-validate.../02_paid-medias-place-marketing-mix.transcript.txt`）
   - 同课：搜索广告"只会抓到此刻在找东西的人"（`plan-validate.../29_strategies-scaling`，原话大意，未逐字）。
3. **能赢竞争**：先搜自己的词，看竞品广告和落地页。比得过再投。
   - 引语："Can I compete?"（`plan-validate.../13_understand-competitive-landscape.transcript.txt`）
   - 竞争不是否决项，只是"知道对手是谁"：同课 13 说 "The goal here is not to do a deep dive on the competition."
4. **可行性八项自检**：时间、预算、专业能力、追踪、竞争、创意、测试忍耐度、行动号召（CTA）；另有"能接得住线索"（销售/客服能不能跟进）。（`plan-validate.../03_questions-assess-paid-media-feasibility.transcript.txt`）
   - 追踪是硬门槛：Tracking "non-negotiable"，"Without the performance tracking, there's going to be no way to validate"（`plan-validate.../21_getting-account-ready-testing.transcript.txt`，第二句为逐字，第一句为原词）。
5. **能算出客户价值**：设目标 CPA/ROAS 前要考虑生命周期价值（LTV）。（`google-ads-beginners/10_using-audiences-deeper-insight.transcript.txt`："consider lifetime value"）
6. **B2B 低转化量的账户要小心自动出价**：转化太少，Google 学不会。"B2B can still be a struggle for it because there are less conversions"（`google-ads-beginners/07_different-bidding-types-how-choose.transcript.txt`）。
7. 适合用付费的场景（课程列表）：做品牌、新品上市、新门店、长销售周期要持续触达、时效促销、活动、精准人群、A/B 测试。（`plan-validate.../02_paid-medias-place-marketing-mix.transcript.txt`）

### b) 预算 / 算法 / 时长 / 转化量

- **测试时长**：可行性课说合理范围 "anywhere on the extremely short side of two weeks, up to 3 to 4 months"（`plan-validate.../03_questions...`）。预算课说 "I don't like running anything for less than 14 days"，并且"七天是最低下限"（`plan-validate.../18_setting-campaign-goals-and-calculating-budgets.transcript.txt`）。
- **测试预算的算法（从目标倒推）**（`plan-validate.../18`、`19`，下面都是课程里的例子数字，不是普适值）：
  - 方法一，目标点击数 × 每次点击成本（CPC）。CPC 取平台估算：讲师说平台的点击和 CPC 估算"比较准"，转化和 CPA 估算"会偏"（原话大意）。所以估 CPC，不估转化。
    - Snapchat 例（讲师自编的屋顶新业务）：目标 500 次点击；CPC 取 $1 → 预算约 $500；乐观 CPC 约 $0.23 → 约 $113；折成日预算：7 天约 $71/天，30 天约 $17/天（最悲观档）。
    - LinkedIn 例（餐饮供应商）：目标 150 条线索，网站转化率 5% → 需要约 3000 次点击（引语："we need about 3000 clicks to generate 150 leads"）；平台给的 CPC 区间 $5.52~$6.49 → 总预算约 $16,500~$19,500；7 天日预算约 $2,400~$2,800，30 天约 $550~$650。
  - 方法二，已知预算反推目标值。
    - 登山鞋例：目标 ROAS 300%，客单价 $250，转化率 5%。收入 = 预算 × 300% ≈ $15,000（课里说"about $15,000"，对应预算约 $5,000，$5,000 是我按日预算 $714×7 反推的，课里没单独说，推断）；需 60 单，需 1200 次点击，CPC 约 $4。CPC 高于 $4 就拿不到目标 ROAS（除非转化率更高）。
    - HR 软件例：预算 $50,000，目标 CPL $40，线索转 MQL 25%（同课前面又说过 20%，讲师口径不一致）→ 1250 条线索 → 约 312 个 MQL；再倒推需约 31,000 次点击 → CPC 约 $1.60。讲师判断"这个 CPC 在 HR 软件搜索里不现实"，建议回头改目标、提高转化率或换受众/平台。**这就是"算出来不可行就退回去"的示范。**
- **目标要 SMART**：具体、可衡量、可达到、相关、有时限；否则无法判定成败。（`plan-validate.../18`）
- **要多少转化才算有结论**：PPC 课没给固定转化数。用的是"达到事先倒推出来的目标（如 312 个 MQL、$15,000 收入、CPC 不高于 $4）"。Google 实验工具用 95% 置信度显示显著性（`google-ads-experiments/02_experiments-interface.transcript.txt`，"95% interval"）。
- **别人给的预算上限**：最坏要接受全损："be willing to lose their entire ad budget on the test"（`plan-validate.../16_dont-play-if-youre-not-willing-lose.transcript.txt`）。
- 可行性例子里的数：测试预算 $1,000~$5,000，测成功后月预算 $10,000（讲师填表示例，不是门槛）。（`plan-validate.../03_questions...`）

### c) 起步的具体做法与顺序

顺序（`google-ads-beginners` 01~11 + PPC 课 21）：
1. 先把转化追踪做好，再花钱。两种：导入 GA 目标，或用 Google Ads 标签。区别：GA 默认最后点击；Google Ads 用数据驱动归因，窗口更长，数字和 GA 对不上。要标明**主要转化（primary，用于出价）**和**次要转化（secondary，仅观察）**。（`google-ads-beginners/02_setting-conversions`）
2. 建搜索广告系列时选 "create campaign without a goal's guidance"，不用 Google 的目标引导；取消展示网络；关掉自动生成素材（先要最大控制权）。（`google-ads-beginners/03_how-search-campaigns-are-made`）
3. 预算、出价类型、地域在系列层设；广告组放共享同一份广告文案的关键词。
4. 广告文案用响应式搜索广告（RSA）：给标题和描述，系统自己组合；别把每个位置都填满（"it's going to have trouble rotating all those versions"）。（同 03）
5. 关键词结构：按匹配类型分系列 / 分广告组 / 同一广告组混合。没有对错；混合最省事但预算分配权交给 Google。看你要多紧地管预算和花多少时间加否定词。（`google-ads-beginners/05_grouping-keywords`）
6. 出价：新账户先"最大化转化"，摸清真实成本和转化率后再换目标 CPA/ROAS。引语："For new accounts, I usually recommend you start with max conversions first."（`google-ads-beginners/07`）。品牌词用手动 CPC（同 07）。
7. 受众：全部以"观察"模式加进去，看哪些细分好、哪些差；差的排除；好的单独开系列测广泛匹配。（`google-ads-beginners/10`、`11`）
8. 账户级否定词：不提供的东西（如 free）先加进账户级否定词。（`google-ads-beginners/08_optimizing-using-search-query-reports`）
9. 落地页：PPC 课强调现有页面如果不够"转化导向"就要另做（可用 Unbounce、Instapage），CTA 要给用户价值（白皮书、报价、计算器、活动日历），不要只问成交。（`plan-validate.../03`、`21`）
10. 先读"别的广告主在写什么"再写文案（见 f）。

### d) 验证标准与放量标准

- 验证：每个目标有预先算好的数值，对着数值判。过程指标顺序：CPC 是否在预估范围 → 转化率 → CPL/CPA → 是否真变成 CRM 里的线索/成交。B2B 要接 CRM，看转化是否变线索、成交，不能只看表单数。引语（大意）："quantity doesn't always equal quality"（`plan-validate.../23_b2b-lead-gen-performance-review.transcript.txt`，原文是 "quantity doesn't always equal quality"）。
- 日常节奏（`google-ads-beginners/09`、`10`）：搜索词至少每周一次；出价和成本每周看约两次，别每天调，"Looking at it every day and trying to adjust it is just going to make it harder for Google to learn"（原词大意）；Auction Insights 每月/每季。
- 中途干预：表现"特别好或特别差"才动预算；按 PPC 课 22。
- 停：预算到顶且数值不达标；或检查"失败的常见原因"后修复再测（见 e）。课程态度是失败不等于渠道不行（`plan-validate.../27_reasons-validation-test-may-fail`）。
- 放量（`plan-validate.../29_strategies-scaling`、`30_best-practices-scaling`）：条件是"已经验证有效且没有用满预算"才加预算；其他放量方向：新 CTA、新 persona、新广告形式（展示、YouTube、Demand Gen）、扩地域、新渠道（Microsoft、Snapchat、TikTok、Reddit、Quora）。原则：慢、一次只改一个变量、有底部漏斗承接、跨渠道用一个数据源。
- Google 实验工具（`google-ads-experiments`）：用"副本系列 + 50/50 分流"测；先问一个具体问题（"Try and answer a specific question"）；最值得测的三类：出价类型、受众、广泛 vs 短语/精确。没达显著性也可以决策："don't be afraid to make that call without stat sig"（`google-ads-experiments/05_custom-experiments-bidding`）。限制：共享预算的系列、购物、App 系列不能做实验（`google-ads-experiments/01`）。

### e) 小企业 / 新品牌 / B2B 服务商的坑

- 低转化量下自动出价学不动（见 a）。先用手动或最大化转化攒数据。
- 季节：B2B 别在圣诞到新年之间测（"nobody is at work"）。（`plan-validate.../27`）
- 失败常见原因（`plan-validate.../27`）：预算/时间不够、创意或 CTA 不对、竞争力不够、评价差（讲师例子：太阳能公司只有几条差评，补好评后第二轮大幅改善）、公司主页空洞、没有独特卖点、落地页差、账户管理不专业、追踪坏了、期望不现实。
- 没人手跟进线索：讲师说见过客户因线索太多关了广告（"champagne problem"）。（`plan-validate.../03`）
- 自动化 PMax：不能排除资源位，"you can't exclude any of those properties, you can't really control anything"（`google-ads-experiments/07_performance-max-experiments.transcript.txt`）。
- 新手不要先做 PMax 或 AI Max（推断）：课程里讲 PMax 的只有实验课，且讲师说 PMax 实验"别太兴奋"，只能测 PMax 与传统方式的对比。AI Max 无资料。

### f) 竞品广告怎么查，怎么用

- 方法（`plan-validate.../13`、`14`）：把想到的对手列出来 → 在 Google 和 Bing 里搜自己的目标词 → 记录谁在投、标题主题、CTA（课例：HR 软件搜索里竞品都说 "all in one"、都用 "demo" 作 CTA）→ 点进落地页看价值主张和价格。
- 判断怎么用：如果大家 CTA 都一样，问"我能不能不一样"；如果报价明显比你低，广告里是否写价格要慎重（写出来可筛人，不写可能多付无效点击）。（`plan-validate.../14`）
- Bing 里能看到 Google 上没出现的对手，也有独有扩展（评价扩展、图片）；Bing 竞争小、人群更偏职场（讲师说"we feel it's less competitive and it's a more professional market in a lot of cases"）。（`plan-validate.../14`）
- 第三方：SpyFu（有限免费版），讲师说要"怀疑地读"：估算花费不准（`plan-validate.../14` 页面描述 "interpret the data skeptically"）。
- Auction Insights：看展示份额、重叠率、位置；对手加或减预算会在这里露出来，用作季度复盘。（`google-ads-beginners/09_optimizing-using-auction-insights`）
- 竞品研究不决定做不做，只用来预判风险："The goal here is not to do a deep dive on the competition."（`plan-validate.../13`）

### g) 本渠道内/跨课程冲突

- 测试时长：PPC 课"至少 14 天，下限 7 天" vs 可行性课"2 周到 3~4 个月" vs LinkedIn 课"3~6 个月"。口径不同：前者是数据足够做判断，后者是销售周期。
- 同课内两个 MQL 转化率（20% 与 25%）口径不一致。算例以 25% 为准（课里实际用的）。
- 出价起步：Google 课"先最大化转化再目标 CPA"；PPC 课"先靠 Keyword Planner 估 CPC"；没有冲突，是两层。

---

## 2. Meta 广告（Facebook/Instagram）

来源课程：`validate-scale-your-meta-ads`（主要是电商/B2C 视角，讲师自称做 10 年以上 Meta 广告）、`plan-validate...`（渠道选择段）、`improve-ad-performance-ai-competitor-research`。
本地 `local_b2c_courses_1210/meta/` 无可用阈值（见第 0 节）。

### a) 什么条件下值得测

1. **产品要"视觉化、需要解释"**。引语（大意，来自 02 文末）：产品需要展示痛点、使用方式的，选 Facebook/Instagram；搜索意图强、功能性、易懂的，选 Google。（`validate-scale-your-meta-ads/02_campaign-planning-strategy.transcript.txt`）
2. **月广告预算档位**："if you're spending under $2,000 dollars a month, you're better off just finding a SaaS tool or an app"（`validate-scale-your-meta-ads/02_campaign-planning-strategy.transcript.txt`）。$2~5k：自己管或找自由职业者；$5k 以上：内部团队或代理。
3. **客单价**：电商"品牌健康检查"，平均订单价最好 $75 以上。引语："we see a lot of success with brands that have average order values over $75"（`validate-scale-your-meta-ads/17_unit-economics-pacing.transcript.txt`）。低于 $75 要靠捆绑、提价。
4. **有复购/LTV**：成功品牌通常在首单后 4~6 个月内有第二次购买（同 17）。
5. **受众在 Meta 上有量**：用平台的定向选项测。课例：同一个"HR 总监"画像，LinkedIn 约 17 万人，Meta 只有几千到两万；登山靴则是 Meta 更合适。（`plan-validate.../12_selecting-ad-channels.transcript.txt`）
6. **B2B 要慎重**：Meta 课里 B2B 只有一句：重点放线索，用即时表单（instant forms）。（`validate-scale-your-meta-ads/03_how-set-meta-ads-campaigns-ads.transcript.txt`）；LinkedIn 课指出 Meta 线索常被销售认为质量低，因为"Meta knows a lot about who you are personally, but they don't know much about you professionally"（`validate-scale-your-linkedin-ads/02_channel-planning.transcript.txt`）。
7. **产品和客户画像先对**。引语："get the product and ideal customer avatar right"（02 末尾总结）；先做 2~3 个客户画像并测试，"you don't know what you don't know"。（02）

### b) 预算 / 算法 / 时长 / 转化量

- **创意测试最低**：5 天，花费不低于 3 倍客单价。引语："spend at least $300 over five days"（`validate-scale-your-meta-ads/06_ad-creation.transcript.txt`；"3x average order value"另见 `19_qa-1.transcript.txt`）。讲师的 $300 对应客单价约 $100 的例子。另一处说"try and hit at least three x, your average order value"（`19_qa-1`）。
- **学习期**：不需要等到平台要求的转化数。讲师说"可以更早优化"；提到平台有"50 个转化出学习期"的说法，但她说不是必须（`19_qa-1`）。学习阶段"usually a few days, a few hundred dollars in spend"（`16_budget-and-bidding-strategies.transcript.txt`）。
- **预算案例**：日预算 $100 用于一个国家；再按 2030% 给现有客户（原话 "We usually set kind of like 2,030%" 为转录错误，推断为 20~30%）。（`03_how-set-meta-ads...`）
- **单位经济**：用讲师的"单位经济/节奏表"先倒推可接受的 CPC、转化率、客单价。引语（大意）：即使追踪不 100% 准，只要点击成本、转化率、客单价达到，就能放心加预算。（`17_unit-economics-pacing`）
- **效率底线**：MER（总收入÷总广告花费，含所有渠道）增长阶段至少 3；ROAS 激进做法 2 以上，保守 4 以上。引语："make sure that you're at a minimum of a three"（`17_unit-economics-pacing`）。
- **预算平台期**："plateau usually around, let's say, the 10 or $15,000 a month mark"（`17`），要再增长就要多投顶部漏斗，ROAS 会降。
- **预算结构**：70% 拉新（prospecting）、30% 再营销，因品牌而变。小预算可以把拉新和再营销合并成一个 Advantage+ 系列，但会被"90% 花在底部"的反馈提醒。（`17`、`26_qa-2`）
- 季节：旺季多投，淡季少投，不要全年固定预算。（`19_qa-1`）

### c) 起步的具体做法与顺序

1. 先做 2~3 个客户画像表（avatar），含：痛点、兴趣、会点和不会点的原因。（`02`、`04_creating-customer-avatar`）
2. 账户结构：冷（拉新）/ 热（再营销）/ 保留三层，小预算可合并，但三层都要有。（`02`）
3. 系列类型从有转化的开始：转化（conversion）和目录销售（catalog）为首选，再做流量/互动/视频。（`16`）
4. 出价：开始用"最高量"（highest volume），先攒数据；不要一上来用 bid cap："95% of the time, you will set up a bid cap campaign ... you won't get any impressions"（`16_budget-and-bidding-strategies`，原文意为 95% 的情况下设低了拿不到展示）。小预算的 ROAS 导向：目录/最低 ROAS；中大预算：目标 ROAS/CPA。
5. 定向：先"宽"再"窄"，反过来不对。引语："start wide and then go narrow"（`22_how-validate-optimize-your-campaigns.transcript.txt`）。受众阶梯：兴趣定向（约 50 万）→ 相似受众（100~200 万）→ 数据驱动的宽定向。（`23_scaling-your-efforts.transcript.txt`）
6. 创意顺序：钩子（hook）> 创意 > 文案；钩子率目标 30~50%。（`06_ad-creation`）A/B 要"look for a 25% improvement"才算 A 优于 B（原文意）。
7. 追踪：像素 + 服务器端 Conversions API（CAPI），关注匹配率。（`21_types-tracking`、`25_server-side-tracking-metas-capi`）

### d) 验证标准与放量标准

- **验证**（`22_how-validate-optimize-your-campaigns`）：赢家只占测试的 20~30%（"your winners are only going to be 20 to 30% of the tests"）；每个系列里低于平均的创意至少停掉 80%（"pausing at least 80% of the ones that are under average"）；同时看 ROAS 与 MER，二者都升最好，不要只看平台自报的 ROAS（各平台会重复归因）。
- **别太早判**：看 5 天或 3 倍客单价花费再下结论；高转化事件（购买）要看更长周期。（`19_qa-1`）
- **放量**（`23_scaling-your-efforts`）：优先放"拉新里已经有效的系列"，"five, 10% every two days"逐步加预算；这个系列到平台期（例：$500/天）就开新测试，不要一次把新系列设到 $1,000/天；更看重点击转化而非浏览转化。
- **减支**：表现差就少花，不必花满预算。（`22`）

### e) 小企业 / 新品牌 / B2B 服务商的坑

- 新渠道刚开始成本最高："When you first get started on a new channel, that is usually the highest cost time for a brand"（`22_how-validate-optimize-your-campaigns`）。
- 不要追新平台："don't just jump over to the next channel"（同 22）。
- 预算不要摊太薄、同时做十个测试。（同 22）
- 成本上限设太低就不花钱（见 c）。
- 客单价太低要极高转化率才行（`17`）。
- 一单要触达多次：约 $100 的产品平均 6~8 个触点（`02`）；不要期待首击成交。
- 小预算别雇人：$2k 以下用工具（见 a）。
- B2B 服务商（推断）：Meta 课没有 B2B 服务商的验证办法；LinkedIn 课明确说 Meta 线索质量常被销售嫌弃。把 Meta 列为"补充渠道/再营销"，不当主渠道。

### f) 竞品广告怎么查，怎么用

- 免费：Meta 广告库（Ad Library）看对手在投的所有广告。"As a rule of thumb, the longer the ad has been running, the higher chances that that ad is probably working for them."（`validate-scale-your-meta-ads/26_qa-2.transcript.txt`）
- 付费工具：AdNova、Foreplay（按行业/产品类型看广告、看投放时长）；SEMrush、Ahrefs、Ubersuggest 看对手网站流量和关键词趋势。（同 26）
- AI 竞品调研（`improve-ad-performance-ai-competitor-research/03_competitor-niche-ai-review`、`08_competitive-intelligence-extraction`）：选 3~5 个对手（至少一个更大、一个同规模）；用 Facebook Ad Library 排序"Active longest first"，截取每个对手最长在投的 3~5 条，看反复用的钩子、优惠、痛点；用 AI 抽取定价、免运费门槛、承诺、评价数、弱点；成功标准是找到 5 个以上可利用的优势和 1 个对手盲点。
- 怎么用来判断能不能做（课程用法）：比较评价数/评分、免运费门槛、折扣、订阅和忠诚度项目，找可以超过对方的点作为广告钩子（例：对手 4.85 分 6,000 条评价，你有 10,000 条更高分，就写成钩子）。（`improve-ad-performance.../03`）
- 要核对：AI 数字要用多个模型交叉验证，尤其是对手价格、市场份额。（`improve-ad-performance.../10_multi-model-validation-check`）
- Manus 竞品对比案例（`validate-scale-your-meta-ads/13_use-manus-ai-powered-deep-competitor-analysis`）：用来找"别人没说的功能/价格空档"，但"don't have to rely 100% on the AI"，要人工复核（原词大意）。

### g) 冲突

- 学习期：平台说要约 50 个转化，讲师说不必等（`19_qa-1`）。
- 起步出价：Meta 课"先最高量，再做成本上限"；LinkedIn 课恰好相反，"先手动出价、压低"（见第 3 节）。两个平台机制不同，不是矛盾，但不能照搬。
- Meta 课用大受众宽定向；PPC 课教用画像和兴趣去验证渠道。后者用在"选渠道"，前者用在"放量"，两者阶段不同。
- Meta 课建议最低 5 天和 $300；PPC 课建议最低 7~14 天。Meta 看的是创意测试，PPC 看的是渠道验证。

---

## 3. LinkedIn 广告

来源课程：`validate-scale-your-linkedin-ads`（AJ Wilcox 风格的讲师，数字多为他自己账户经验，北美）、`improve-ad-efficiency-linkedin-thought-leader-ads`、`run-efficient-organic-and-paid-b2b-campaigns`。
`why-your-linkedin-ads-are-invisible...` 写本文件时为空目录（2026-12-13 已有逐字稿，还没读进本文件），当时只有介绍："company page ads ... fewer buyers see them, and even fewer engage"（`intro/free-webinar-why-your-linkedin-ads-are-invisible-and-what-actually-works-now.explore.txt`，原文是 "fewer buyers see them, and even fewer engage"）。

### a) 什么条件下值得测

1. **生命周期价值（LTV）高于约 $10,000**。引语："a lifetime value over about $10,000"（`validate-scale-your-linkedin-ads/02_channel-planning.transcript.txt`）。低于这个值"may be successful or they may not"，需要测。
2. **目标是有职位/行业/公司特征的专业人群**：LinkedIn 有职位、职能、级别、技能、群组、公司规模、行业、公司名单等约 26 种定向。课例：HR 软件画像——"LinkedIn is an absolute must to test"；登山靴则不适合（`plan-validate.../12_selecting-ad-channels`）。
3. **其他适用场景**：招聘白领、高等教育（如 MBA）。（`validate-scale-linkedin.../02`）
4. **能等**：至少 3~6 个月。引语："set aside at least 3 to 6 months"（同 02）。
5. **有预算**：见 b。花 $500~$1000 没成单就放弃是不对的（同 02）。
6. **目标受众规模够**：20,000~100,000 最好；少于 300 人无法投放。（`08_audience-and-cost-management-part-1`）
7. **拿得出"内容/要约"**：LinkedIn 课强调三要素 AMMO：Audience、Message、Offer，Offer 最重要。B2B 的 Offer 是"此刻给对方的东西"，如内容、咨询、审计。（`02`）
8. **你能接受较高的单次点击成本**：北美点击 $10~$16（可能到 $20），平均获客成本 $1,000~$5,000（`02`）。如果你的单价撑不住，就别开。
9. **想要的是大单**：讲师称"LinkedIn always wins the award for closing the largest deal sizes"，Google 成单最快（`02`）。
10. **想先做个人品牌/思想领袖广告（TLA）**：需要有内部发言人（高管、专家）能持续发"纯教育"内容。（`improve-ad-efficiency-linkedin-thought-leader-ads/14_working-internal-influencers`、`09_workshop...`）

### b) 预算 / 算法 / 时长 / 转化量

- **统计意义门槛随指标层级变**（`validate-scale-linkedin.../03_channel-validation.transcript.txt`）：
  - 顶层指标（CTR、CPC）：约 $1,000 总花费；
  - 中层（转化率、CPL）：$5,000 或更多；
  - 底层（成交率、ROI）：$30,000 以上。
  - 引语："statistical significance after spending about $1,000 total"。
- **月预算起点**：北美"starting around $5,000 a month"（`19_cost-management-validation.transcript.txt`）；做好 3~6 个月。纯再营销+名单可能花不到这个数。
- **LTV 配比**：若一单 LTV 约 $10,000，预算至少等于甚至 2~3 倍，才有证明力（`02`，"if your lifetime value of a deal is like $10,000, you probably want to spend at least that. And if not, double or triple"）。
- **漏斗预算分配**（`19`）：第 1 个月顶部可能占 90%；第 3 个月前后约一半给顶部，另一半给中、底部；底部尽量先花满。
- **出价算法**（`16_intro-cost-management`、`17_bidding-budgeting-walkthrough`、`19`）：
  - 默认"最大投放"是按千次曝光出价，通常最贵；改手动出价 CPC（藏在"显示其他选项"里），关闭"高价值点击加价"；起始出价远低于 LinkedIn 建议值，北美起点 $7，跑 2~4 个工作日，看日花费有没有接近预算，没有就每次加 $0.10~$1，逐步逼近。
  - 链接点击率（link CTR）：低于 0.45% 暂停检查；0.45%~1% 靠出价控制量；高于 1% 才考虑改"最大投放"。（`16`）
  - 日预算 LinkedIn 可以超 50%："allow themselves to overspend your daily budget by up to 50%"（`16`、`17`）。
  - 例：某客户从约 $13/点击降到 $8.22，再降到 $5.79。（`16`，讲师自己客户案例）
- **按目标类型的出价参考**（北美，`19`）：网站访问 $10~$16 以内；互动 $1~$3（TLA 常低于 $1）；视频每 2 秒观看 $0.15~$0.30；线索生成点击 $8~$14。
- **对话/消息广告**：每封发送 $0.30~$0.80；打开率应 55% 以上；点击打开比（讲师本想叫"点击率"）应在 5% 以上；每点击约 $11~$29（见 g 冲突）。（`04_comparing-ad-formats-against-benchmarks`）
- **其它基准**（`04`）：普通信息流链接点击率 0.45%；低摩擦内容下载转化率 10~15%，高摩擦（约谈、买）1~5%；视频观看率 25%，完播率 2% 以上；文字广告 CTR 约 0.025%、CPC $3~$5；动态广告 CTR 约 0.06%、CPC $6~$8。
- **TLA 预算**：日预算 $10~$30，手动出价 $1.00，受众 20,000~100,000，至少花满 48 小时且总花费至少 $30 才评价；视频和单图两种。（`improve-ad-efficiency-linkedin-thought-leader-ads/06_sponsoring-and-boosting-your-linkedin-posts` 与 `07_bidding-and-budget-settings` 页面练习）
- **能做 TLA 的帖子**：文字、单图、视频；文档、投票、多图、文章不行。（`.../09_workshop...` 页面）

### c) 起步的具体做法与顺序

顺序（`11_building-3-stage-funnel`、`12`、`14_audience-validation`、`33_real-life-example-campaign-structure`）：
1. 装 Insight Tag，建转化；有条件加 Conversions API（CAPI）。（`02`、`28`）
2. 受众先用窄而准的定向：职能+级别+公司规模+行业，把规模压到 2 万~10 万；每次都取消"受众扩展"、取消 LinkedIn 受众网络（LAN）。（`17`、`11`）课例：IT 的 VP 以上 → 41 万，加公司超 500 人 → 20 万，再加科技行业 → 4.5 万。
3. 三阶段漏斗：阶段 1 冷受众（视频、思想领袖广告、文档广告）；阶段 2 对阶段 1 的互动者再营销（文档、单图）；阶段 3 对阶段 2 互动者再营销（单图、对话广告，CTA 如约演示、免费审计、免费咨询）。必须互相排除，让人"毕业"到下一阶段。（`11`、`12`）
4. 目标类型首选"网站访问"（只按链接点击付费，文档广告的其它互动免费）。（`06_evaluating-active-linkedin-campaigns`）
5. 出价用手动 CPC（见 b）。
6. 测试顺序（`14`）：广告类型 → 目标类型 → 要约 → 创意 → 文案 → 落地页。讲师称文案可影响约 15%。
7. 预算和结构按量级：月预算 $5,000 左右只做 2~5 个系列；$20,000 以上才拆很多小细分。（`33`）
8. 用测试日志、详细命名（含 A/B 标记、日期）。（`31_ongoing-management-validation`）
9. TLA 起步：先做"资格和内容审计"（格式合规、"销售味"1~5 分、开头钩子），视频按七项公式打分，5 分以上才作首个 TLA。（`improve-ad-efficiency...tla.../03`、`09`）

### d) 验证标准与放量标准

- **验证对照**（`04`）：CTR 0.45% / 视频观看率 25% / 视频每 50% 观看成本 $2 以下 / 完播率 2% / 消息打开率 55% 等；低于基准先查创意/主题行。
- **质量比成本更重要**：LinkedIn 点击和线索成本更高，要看到后端：到会率（无故缺席率）、每合格线索成本。讲师客户案例：Meta/Google 每点击约 $5.50，LinkedIn 超过 $9，每线索贵 3 倍，但每个销售接受线索（SAL）成本不到对方的一半。（`03_channel-validation`）
- **TLA 判断**（`improve-ad-efficiency...tla.../04`、`07` 页面）：静态 TLA：互动率 > 4%，每次互动成本 < $1.50；视频 TLA：每 50% 观看成本 < $2.00，互动率 > 3%；CTR 区间：< 3% 暂停换帖，3~7% 调出价，> 7% 测"最大投放"。对比：公司帖约 1%，强 TLA 4%~8%+。
- **放量顺序**（`05_channel-scaling`、`18_scale-your-audience`）：新受众 → 同一受众换定向类型（据称可新触达约 40% 新受众）→ 加不同库存的广告类型（文字/动态、消息）→ 最后才加预算和出价（效率会降）。每次改一项，表现下降就退回。（`32_ongoing-management-scaling`）
- **新增重要信号**：留意展示频次和受众渗透率（`run-efficient-organic-and-paid-b2b-campaigns/10_budget-allocation-science`）。再营销受众太小：达不到 300 人就无法投放（`improve-ad-efficiency...tla.../08` 页面）。
- 停：创意低于 0.45% 链接 CTR；"If your CTR is under 3%"的 TLA 帖暂停（`.../07`）。

### e) 坑

- 默认设置会多花钱：最大投放、受众扩展、LAN、高价值点击加价、日预算超 50%。（`16`、`17`）
- LinkedIn 销售代表建议受众 30 万以上、出价高，讲师不同意："I think if you have audiences that are between about 20,000 to 100,000, you're doing great."（`08_audience-and-cost-management-part-1.transcript.txt`）；讲师说低出价不会招来低质量用户，并称自己测了 $100,000 以上。（`19`）
- 评估指标要统一用"链接点击率"，因为不同目标类型对"点击"的定义不同。（`04`）
- 成本高、周期长、互动率低，用户一个月只登录几次。（`02`）
- 对话广告每封要付费，点击成本很高（讲师例：$63 一次点击，线索转化 48%，CPL $271，客户能接受）。（`04`）
- 代理商：别交给"随便什么说自己会 LinkedIn 的代理"，要问对方怎么保持更新、每周多少时间、做哪些步骤。（`31`）
- 公司页广告覆盖越来越差，TLA 更受推荐（`intro/free-webinar-why-your-linkedin-ads-are-invisible...`；TLA 课 `02_case-linkedin-thought-leader-ads` 页面）。
- 零基础的小企业：没有任何客户名单、受众池，要先从 SEO/搜索和自然内容起步（`run-efficient-organic-and-paid-b2b-campaigns/09_marketing-maturity-roadmap`）。

### f) 竞品广告怎么查

- LinkedIn 广告库（Ad Library）：PPC 课列在资源里（`plan-validate.../14` 页面 "Website - LinkedIn Ad Library"），但对应逐字稿没抓到，**不能写具体步骤**。
- 通过竞品落地页和 CTA 判断，用于 LinkedIn 同样适用（推断）。
- 用 LinkedIn 预估受众规模和分布做可行性：类似 PPC 课建议"先建占位广告系列看定向选项"（`plan-validate.../12`）。

### g) 冲突

- 消息广告每点击成本：同一课里基准写"约 $11~$29"，讲师示例又说"hover between about like 20 to 40"。取区间并注明。
- 消息广告点击打开比：说"平均约 3.2%"，也说"over about 5%"算好。
- TLA 课与前一门课：前者主张 TLA 替代公司页广告；前课在阶段 1 也推荐"思想领袖广告和视频"，一致。
- 起步预算：PPC 课示例"$1,000~$5,000 测试"；LinkedIn 课说顶层信号需 $1,000，中层 $5,000，底层 $30,000，且月预算 $5,000 以上、持续 3~6 个月。对 B2B 服务商，应以 LinkedIn 课为准（推断）。
- 受众大小：LinkedIn 官方建议 30 万以上 vs 讲师 2~10 万。课程取讲师。

---

## 4. 其他付费渠道（课程里提到的）

- **Microsoft/Bing 搜索**：PPC 课（`plan-validate.../14`）：对手可能只在 Bing 出现；竞争更小、职场人群；有评价扩展、图片。放量时可测（`29_strategies-scaling`："Maybe test out Microsoft ads"）。
- **YouTube / 展示 / Demand Gen**：偏上层漏斗。放量时测；YouTube 看浏览量、观看百分比、赢得的互动（点赞、订阅等免费）；用观看者建再营销受众；用 Google Trends 看品牌词是否上升。（`plan-validate.../24_b2c-lead-gen-performance-review`、`29`）
- **Snapchat**：位置类定向特别（去过 Home Depot 等）："some of the most unique targeting when it comes to actual locations"（`plan-validate.../12`）。课例用 Snapchat 做屋顶新业务的品牌认知。
- **TikTok / Reddit / Quora / Pinterest**：放量或"新品牌、愿意冒险"时测，画像必须对得上。引语（大意）：如果你的画像主要在 Reddit 或 Pinterest，可以小众平台；"you really need to make sure your avatar aligns"（`validate-scale-your-meta-ads/02_campaign-planning-strategy`）。Meta 课案例：Reddit 流量跳出率 95%，对比网站平均 60%，判断流量质量差。（`22`）
- **联盟/推荐（affiliate/referral）**：AppSumo 的主渠道。客单价低（约 $50~$60、一次性）、直接响应型产品适合；回本期联盟 2~3 个月，Facebook 这类上层渠道 5~6 个月，每一块钱要在 6 个月内回；新渠道可以放宽到 8~9 个月。引语："Top of funnel channels like Facebook will return at a longer break even point"（`growing-appsumo-80m-performance-marketing/03_profit-first-methodology.transcript.txt`）。
  - 价格带决定打法：低价（< $100）直接响应；> $1,000 到企业级，要做长漏斗（教育、再营销、混合有机/付费，周期 3~6 个月）。（`growing-appsumo.../01_finding-your-primary-growth-channel`）
  - 提醒平台自报 ROAS 往往"over inflated"（03），要有自己的数据仓库来对账。
- **程序化/Facebook 再营销（B2B）**：访问者约 300 人以上就可以加再营销；30 天高意向页面（定价、约演示）再营销；视频高观看率作为底部触发。（`run-efficient-organic-and-paid-b2b-campaigns/09_marketing-maturity-roadmap`）
- **选一个主渠道**：AppSumo 总结："one channel, especially in early stages"；再加 2~3 个互补渠道到 5000 万，再加 1~2 个到 1 亿（`growing-appsumo.../01`，原文大意）。

---

## 5. 竞品广告查法（跨渠道汇总）

| 渠道 | 查法（课程来源） | 怎么用来判断 |
|---|---|---|
| Google/Bing 搜索 | 手动搜目标词，记广告主题、CTA、落地页、价格；Auction Insights；SpyFu（付费/有限免费，估算要怀疑） | 能不能赢（Can I compete）；CTA 是否雷同可否差异化；价格是否要写进文案 |
| Meta | Facebook Ad Library，按"最长在投"排序；AdNova、Foreplay；SEMrush/Ahrefs/Ubersuggest 看网站趋势 | 在投越久越可能有效；找钩子、优惠、评价数、免运费门槛的差距 |
| LinkedIn | 课程列了 LinkedIn Ad Library，无逐字稿 | 无依据，不要写步骤 |
| AI 辅助 | Manus、Perplexity、ChatGPT 抽取竞品定价/定位/评价；多模型交叉核对 | 只作线索，数字要人工或多模型核对 |

---

## 6. 小结：对"渠道可行性研究"可直接用的判断信号（课程原话为准，未标"推断"者均有来源）

- Google 搜索：Keyword Planner 有词有量、意图强、能赢竞争、追踪能装、LTV 或客单价能支撑 CPC。小量 B2B 慎用自动出价。
- Meta：视觉化产品、客单价 $75 以上、月预算 $2,000 以上才值得自己管、画像在 Meta 有规模；B2B 服务商只做补充（推断）。
- LinkedIn：LTV $10,000 以上、受众有可定向的职位/公司特征且 2 万~10 万规模、月预算 $5,000 以上能撑 3~6 个月、能拿出有价值的要约和发言人。
- 起步 90 天（课程依据）：第 1~2 周做追踪、受众、素材；LinkedIn 北美起始手动出价 $7；Google 先最大化转化；Meta 创意测试最少 5 天 $300（按客单价 $100）；各渠道至少 14 天才能判；LinkedIn 需 3~6 个月看到后端质量。
