# 搜索类渠道课程笔记（SEO / AI 搜索 / GBP / 评论站与目录站）

写于 2026-12-10。只读课程，未改项目文件。

## 0. 来源可用性与可信度说明（先看）

目录简称：
- `cxl` = `D:/korey_seo/scratch_offload/cxl_1209/courses/`
- `digest` = `D:/korey_seo/scratch_offload/seo_geo_courses_1208/digest.md`（二手摘要，含 transcripts 的整理）
- `bl` = `D:/korey_seo/scratch_offload/local_b2c_courses_1210/brightlocal/`
- `ws` = `D:/korey_seo/scratch_offload/local_b2c_courses_1210/whitespark/`

任务清单里 5 门 CXL 课目录是空的，没有任何文字，不能引用：
- aeo-vs-seo-what-focus-rank-llms-and-ai-search
- free-webinar-aeo-geo-best-practices-what-works-2026
- free-webinar-measure-and-improve-ai-visibility
- use-customer-voice-pick-topics-ai-models-will-cite
- capture-demand-identifying-content-gaps-ai

`increase-visibility-and-revenue-ai-discovery-engines-0` 只有一个反馈表单页，没有课程内容。
`build-your-aeo-research-pipeline` 讲的是"怎么搭一个验证 AEO 技巧的 n8n 流程"，不是渠道做法；它只说了一件对我们有用的事（见 2.g）。
BrightLocal Academy（24 门课）要登录，只有大纲，没正文；用的是公开的 Learning Hub 手册。

可信度标记：
- [课程原文] 我读了原文并摘引。
- [摘要] 引自 `digest`（它转述的是 YouTube/官方文档整理稿，我没逐条回查原始字幕）。需要对客户说的数字，建议先回查 `seo_geo_courses_1208/transcripts/`。
- [厂商] 数字是工具商/讲者自家数据，不是 Google 官方。
- （推断）= 课程没有逐字依据，是我的归纳。

## 1. SEO（自然搜索）

### 1.a 判断值不值得做的信号和数据

1. 先问"有没有需求"：没有现成搜索需求、要靠解释才能理解的新概念，SEO 不适合，改做社群/视频等造需求。
   - 来源 `cxl/bottom-funnel-seo-strategies-win-tough-niches/03_bottom-funnel-seo-approach.transcript.txt`
   - 引语："do you even have demand out there for the thing that you offer?"
2. 产品要先有 product-market fit，否则 SEO 只是在做受众建设，慢且费工。
   - 来源 同上 03 文件。
   - 引语："there's no point in doing SEO if you just have, like a hypothesis"（原文片段，14 词内）
3. 讲师直说不是每家公司都该做 SEO。
   - 来源 `cxl/bottom-funnel-.../01_music-production-seo-mastery.transcript.txt`
   - 引语："I definitely don't think all companies need to do SEO."
4. 可行性要看六类因素（原文列举）：市场竞争强度、结果页噪音（广告轮播、People also ask、视频）、预估可得点击（AI Overviews 还不确定）、搜索结果是不是被对方官方文档占满、受众的价格心态（想要便宜/自带功能）、竞品已经投入多少年。
   - 来源 `cxl/bottom-funnel-.../05_answer-these-seo-feasibility-questions.transcript.txt`
   - 引语："Competition level in the market, are you up against results that are impossible to conquer?"
   - 反例：为 Jira Cloud backup 排上了名，但点击不如 Atlassian 官方文档页，广告也投不动（同文件）。
5. 起点状态分六类，难度由高到低先看："自然流量为零"最难，"主要是品牌词流量"最常见且可修（有品牌词需求说明已有口碑）。
   - 来源 同 05 文件。
   - 引语："Organic traffic is primarily branded search."
6. 选题的三个硬条件：有搜索量（或有理由预计将来有）、有排名可能、你能提供大模型答不了的增量价值。
   - 来源 `cxl/seo-driven-editorial-calendar/02_criteria-good-topic-analysis-will-skyrocket-your-traffic.transcript.txt`
   - 引语："add value beyond what is found in a large language model"
7. 排名可能怎么判：看结果页里有多少站点的域名权重等于或低于你；看相关性有没有缺口；看你能不能比现有内容更好。
   - 来源 同 02 文件。
   - 引语："many, many sites that have equal or lower domain authority than your site"
8. 业务价值分四级（做/不做的标准）：高=产品正好解决该问题且买家处于选型阶段；中=可能解决、意图混合；低=只解决一小部分；零=纯定义类，"几乎没有购买意图"，建议完全避开，尤其会被 AI 直接回答的词。
   - 来源 `cxl/bottom-funnel-.../05_...transcript.txt`
   - 引语："Absolutely zero buying intent whatsoever"
9. 产品类型决定 SEO 是否合适：便宜、容易上手的产品（身份盗用保护、商务电话、CRM）SEO 效果好；企业级长销售周期的也要从底部漏斗做起，但转化多发生在品牌词/首页，不在内容页。
   - 来源 `cxl/bottom-funnel-.../03_...transcript.txt`
   - 引语："if you're selling a cheaper, easy to onboard product, that SEO is a better fit"
10. 反向估算能不能赢：看现在第一名的页面什么时候被索引、多久到顶、靠多少外链上去的（可在 archive.org 看它改了多少版）。
    - 来源 `cxl/bottom-funnel-.../05_...transcript.txt`
    - 引语："how long it took another site to get to the top ranking position"
11. 客户要不要接受这个投入：讲师把"排第一一个词"的总成本估到约 2 万美元量级（策略+写作+设计+外链人力），小站应改打长尾。
    - 来源 `cxl/bottom-funnel-.../04_how-win-your-niche.transcript.txt`
    - 引语："this is going to look like a $20,000 total effort"

### 1.b 阈值、数字、基准

- 没有统一的外链数标准，要看第一页竞品：`cxl/seo-link-building/02_how-set-successful-link-building-campaign-goals.transcript.txt`，"There is no standard number of backlinks or referring domains"。做法是在 Ahrefs 的 SERP 概览里看前十页各有多少外链和引用域。
- 时间模型（讲师自己的方法，不是通用承诺）：发布日期+制作周期+到顶月数。他的例子是约 7 个月，外链每月 3-4 条左右累积。来源 `cxl/bottom-funnel-.../05_...transcript.txt`。他明确否定泛泛的"六个月"说法。
- 内容发布频率：没有硬阈值。来源 `cxl/seo-driven-editorial-calendar/04_moving-your-seo-topics-content-calendar.transcript.txt`，"If that's only two pieces per month, that's okay."（前提是质量不降。）
- 流量潜力估法：拿一个你有希望取代的前十页面，用 Semrush 看该 URL 在前十的预估月流量，只看桌面，保持口径一致。同上 02 文件，"this number is just a ballpark estimate"。
- 作者亲身语言（I/we）是 helpful content 更新后与排名改善相关性最高的因素之一（引 Cyrus Shepard 研究，讲师转述）。`cxl/bottom-funnel-.../05_...`
- SEO 测试周期：改动后请求重新索引，等 2-4 周（有时更久）再比前后数据。`cxl/growth-focused-seo-testing/06_basic-process-time-based-tests.transcript.txt`，"two to four, sometimes even more than four weeks"。
- 测试结果三类：正、负、中性；中性很常见；回滚后基本都能恢复原表现。`cxl/growth-focused-seo-testing/08_complete-process-time-based-seo-tests.transcript.txt`，"we can pretty much always recover previous performance"。
- Google 官方口径（摘要）：改动要数小时到数月，几周后再评估。[摘要] `digest` §7 与 FAQ 1；Surfer 课称 4 周能在 Search Console 看到展现量变化。[摘要][厂商]
- 外链门槛（Surfer 课）：先写 10-15 篇好内容再做外链。[摘要][厂商] `digest` Part B surfer 第 10 条。

### 1.c 起步做法与顺序（前 90 天，按课程拼出，非单一课程原文）

课程的共同顺序是：可行性判断 → 选题表 → 底部漏斗页 → 支撑内容 → 外链/引用 → 测试迭代。

第 1-2 周：可行性与选题。
1. 做可行性检查，逐条过 1.a 里的六类因素，并先看客户的 Google Ads 里哪些词在转化，照着它反推 SEO 词（`cxl/bottom-funnel-.../03_...`："what a company is spending money on in Google Ads"）。
2. 听销售通话录音或访谈产品专家，把买家真实顾虑反推成词（同 03 文件，讲师称这是"number one thing"）。
3. 建选题表：每词记录搜索量、排名可能、预估月流量、搜索意图、转化潜力、制作难度、"大模型替代性"。按预估月流量排序。`cxl/seo-driven-editorial-calendar/02_...`

第 3-6 周：先做钱页，再做一个主题集群。
4. 先做能成交的服务页/产品页（Surfer 课：先 money pages，再围绕一个相关集群向上做完整漏斗，一个做完再下一个）。[摘要][厂商] `digest` Part B surfer 第 6 条。
5. 页面类型有固定写法：列表型词（复数名词）写成列表、"X vs Y"必须有事实对比、优缺点和对比表。`cxl/seo-driven-editorial-calendar/_doc_*.txt`（课程附带的文档）。
6. 如果有已排在第 7-12 位的老页面，优先做"刷新"，比新写快；排在 60-70 名以外的页面要推倒重写。`cxl/bottom-funnel-.../05_...`

第 7-12 周：外链与迭代。
7. 外链：先建好目录/商家档案（见第 4 节），再做可被链接的资产（原创数据、免费工具）。`cxl/seo-link-building/12_how-build-free-tools-earn-quality-backlinks`、`13_...directories`、`14_...listicles`（讲了方向，我只读了 13 全文，12/14 只看了标题）。
8. 对已有页面做时间对照测试：先改 title，请求重新索引，设日历提醒，2-4 周后看排名、点击、CTR。`cxl/growth-focused-seo-testing/08_...`
9. 要有可批量复制的页面模板且流量够大，才有资格做真正的 A/B 分组测试；其余站点用前后对照。`cxl/growth-focused-seo-testing/12_important-know-your-first-seo-ab-split-test.transcript.txt`（"there's only one Google"，按 URL 分组而不是按用户）。

频率：选题表一次做完；每周发布数量看产能（2 篇/月也行）；发布时间点无关紧要。`cxl/seo-driven-editorial-calendar/04_...`

产出：可行性结论（做/不做/改做长尾）、选题表、内容日历、第一批钱页、测试记录表。

程序化 SEO（页面量大的站点）：先找"可模板化的关键词模式"（城市+服务、best+产品、A vs B、产品+模板等），再确定你有什么别人没有的数据，再做模板、中心页和内链。`cxl/page-site-programmatic-seo/10_programmatic-seo.transcript.txt`，引语："Do you happen to have a database of unique information?"。小品牌没有数据库时，每页单独写本地文案也算（讲师用 Tom James 的城市页举例）。

### 1.d 成功指标、测多久、加码/停

- 三层指标：产出质量；领先指标（目标词排名、目标页自然流量、该板块流量方向）；滞后指标（收入，要看首次接触或辅助转化）。`cxl/bottom-funnel-.../05_...`，引语："first touch attribution model"。
- 内容页本身很少直接转化，建议看"通过该内容首次接触、90 天内转化"的人数。同文件。
- 例外：便宜、易注册的产品，SEO 页可以直接转化（讲师举例对比页转化率 9%）。同文件，"have a 9% SEO conversion rate on that page itself"。
- 加码/停止（课程没有给统一阈值，以下是归纳，（推断））：测试正向就保留并迭代；中性就换变体；不确定可把 3-4 周延到 8 周（`cxl/growth-focused-seo-testing/08_...` 明说可延长）。
- 流量上升但没有成交时，课程的答案是换意图更接近购买的词，不是堆弹窗和 CRO 技巧。`cxl/bottom-funnel-.../05_...`

### 1.e 资源需求

- 时间：讲师口径是大量人力（策略、写作、设计、外链都要人）。`cxl/bottom-funnel-.../04_...`
- 钱：见 1.a 第 11 条，一个竞争词约 2 万美元量级（讲师估算，面向 B2B 软件，别直接套给小站）。
- 技能：需要一个懂行业的"内部百科人物"或访谈 CEO/产品专家；没有就很难。`cxl/bottom-funnel-.../04_...`
- 工具：关键词/流量估算工具（课里用 Keywords Everywhere、Semrush、Ahrefs）、Search Console。
- 客户配合：要提供销售通话、产品专家时间、能改首页和 metadata 的权限；有些品牌不愿把首页改成关键词语言（讲师举例 ABM platform）。`cxl/bottom-funnel-.../05_...`

### 1.f 不适合的业务

- 没有现成需求的新品类；结果页被竞品官方文档占满的"X 连接 Y"类词；定价或产品形态（便宜的原生替代品）与词意图不匹配。`cxl/bottom-funnel-.../05_...`
- 极短期想要订单的业务：讲师称 SEO 对大企业要几年；Surfside 课的结论是"想快速拿客户先投广告，SEO 后台持续做"。[摘要][厂商] `digest` Part B surfside H 节。
- 纯定义类、AI 可以一秒回答的词，不建议投入。`cxl/bottom-funnel-.../05_...`

### 1.g 课程之间的冲突

- "先做底部漏斗"（Gaetano）vs "为长期权威做主题集群"（Surfer 课，要从钱页往上做完整漏斗）：两者其实一致，顺序都是钱页优先。（推断）
- 外链：Google 官方反买链；Surfside 课称买链接无害，也说一般不建议买。[摘要] `digest` §8 和 Part B surfside 第 21 条。以 Google 为准。
- Surfer 课称 title 要 60 字符以内；Whitespark 2026 报告称 title 长度是 SEO 迷信。[摘要][课程原文] `ws/local-search-ranking-factors-2026/01_report.md`，"TITLE TAG LENGTH IS AN SEO MYTH"。我们项目已有 title 60 字规则（见记忆），需知道课程间有分歧。
- 发布频率：编辑日历课说频率不重要；Surfside 课建议每周 2 篇博客作支撑。[摘要]

## 2. AI 搜索（GEO / AEO）

### 2.a 判断值不值得做的信号和数据

1. 这个渠道的价值判断要看"第三方品牌提及"和"AI 引用域名"，不是看自己站排名。
   - 来源 `digest` §5/§6；`cxl/design-content-strategy-ai-visibility/26_decoding-ai-visibility-1.transcript.txt`。
   - 引语（Ahrefs，[摘要][厂商]）："branded web mentions had the strongest correlation with AI visibility"（来自 `seo_geo_courses_1208/transcripts/yt_ahrefs_aeo_course_full_86min.txt`，我已回查到这句话；相关系数 0.664）。
2. 先跑一遍：用 ChatGPT、Gemini、Perplexity 等问 5-10 个客户真会问的问题（不带品牌名），记录自己是否被提到、竞品是否被提到、引用了哪些来源。
   - 来源 `digest`，Udacity 课条目；`cxl/ai-visibility-measurement/07_choose-prompts-you-track-every-week.page.txt`（40 个提示词：12 个品牌、12 个品类、16 个问题）。
   - 引语："neutral, no brand name outside Brand, no competitors, buyer's words"（四条规则，原文）。
3. 流量占比要看自己的数据：AI 来源流量很小但转化高。
   - [摘要][厂商] Ahrefs：AI 流量占其站点约 0.5%，注册占 12.1%（约 23 倍）；平均 AI 引荐约 0.25%。
   - 课程自己的提醒：要在自己 GA4 里测。`digest` FAQ 9。
4. Google 官方口径：AI 功能没有额外要求，页面被索引、能显示摘要即可。[摘要][官方转述] `digest` §6；FAQ 2、3、5、23。
5. 业务类型信号：AI 的购物与服务推荐里，最终候选名单主要来自 AI 输出；用户是否已认识品牌与 AI 如何描述产品，是两大决定因素。[摘要][厂商] `digest` Free GEO Course #4（样本几十人，方向性）。
6. 问题越具体越容易在 AI 里被带出（材质、认证等一句话事实也会被引用）。[摘要][观点] `digest` Vasco 条目，"被 AI 引用的品牌约有 1/3 在 Google 前 100 都找不到"。

### 2.b 阈值、数字、基准

- 没有"多少提及算够"的标准阈值。课程给的是测量精度基准：
  - 来源 `cxl/ai-visibility-measurement/09_test-it-schedule-it-and-read-your-mention-rate.page.txt`
  - 引语："Two mentions in five answers is 40%, give or take 43 points"
  - 70 次提及/140 条回答 = 50% ± 8 个百分点，才算可汇报。
- 回答每次不同：同一问题在课程成员那里没有改动也会有约 7 个百分点的波动，所以要测 3-5 次取平均。`cxl/ai-visibility-measurement/19_re-measure-and-know-when-expect-change.page.txt`，引语："swings of about seven points with nothing changed"。
- 提示词集：每周跑 40 个提示词×4 个 AI 工具约 600 次调用（课程自己的成本提示，要付 API 费）。`cxl/ai-visibility-measurement/07_...`
- 提示词中途增减会让数据乱，约 2-3 个月才稳。同文件，"the data takes two to three months to settle"。
- 品牌在连续两次回答间的留存只有约 30%。[摘要][厂商] `digest` Free GEO #3。
- 自家改正确认速度：一位学员改了自己的网站和 Crunchbase，一周后准确率从 53% 到 71%，错误回答 3 条到 0。`cxl/ai-visibility-measurement/19_...`，引语："53% to 71%"。
- AI 平台差异大：三个平台前 50 引用域名只有约 14% 重叠；ChatGPT 引用页与 Google 前十只重叠 8-10%，Perplexity 28.6%。[摘要][厂商] `digest` §6、Free GEO #10。
- 页面字数与被引相关性约 0.04，53.4% 被引页少于 1000 词。[摘要][厂商] `digest` §3。
- Princeton 论文：方法最高提升约 40% 可见度，且因领域而异；关键词堆砌低于基线。[摘要] `digest` Free GEO #17，课程自己定性为"值得测试的假设"。
- 局部"本地 AI"数据（BrightLocal，20 万条本地提示词）：AI 引用里 GBP 占 28.6%，Yelp 9.5%，企业网站占 42%；ChatGPT 每个回答约点名 4 家，AI Overviews 不到 3 家。`bl/local-seo-handbook/20_local-aeo-checklist.md`，引语："ChatGPT names around four businesses per answer"。

### 2.c 起步做法与顺序

CXL 的 AI 可见度课给出一套 "四个测量+一个修正" 的顺序（`cxl/ai-visibility-measurement/02_...`）：
1. 质量（AI 说的对不对）：写品牌事实表，让 AI 回答关于你的问题，逐条追到出错的来源。`03`、`04`、`05` 页。
2. 深度（出不出现）：固定 10-40 个提示词，每周自动跑，只记"出现/不出现"，每个 AI 工具分开报。`07`-`09` 页。
3. 广度（和竞品比）：约 1000 个问题（600 个来自 Search Console，400 个来自 20 个想被认识的主题），每季度冻结问题集，每月重跑。`12` 页。
4. 基线（AI 值多少钱）：GA4 里建 AI 流量渠道，把购买/表单设为关键事件，先存"第 0 天"快照，之后每月对比。`14` 页。
5. 规范描述与修源：写一份"官方唯一描述"并签字，再按三轮铺开（全站字段 → 首页/关于/定价 → 其余），再改 LinkedIn、GBP、Crunchbase、G2 等档案，并向第三方页面发更正请求。`17`、`18` 页。

内容与来源三招（Gaetano/CXL 设计课，`cxl/design-content-strategy-ai-visibility/27_three-methods-drive-your-brand-mentions-1.transcript.txt`）：
- 当来源（Be the source）：缺的页先补，产品/用例页、案例页、listicle、产品文档。引语："Do you have a listicle?"。
- 被收录（Be included）：进入 AI 已在引用的列表页、评测站，要给对方一个"对我有什么好处"。
- 替代来源（Replace）：做更好的页面取代现有被引页。

90 天节奏（`cxl/design-content-strategy-ai-visibility/33_part-3-plan-it-out-0.page.txt`）：
- 第 1 个月第 1-2 周：GA4 的 AI 平台渠道、转化表单加来源字段、基线仪表盘；每周执行 1-2 个"快速见效项"。
- 第 2 个月（第 5-8 周）：复盘数据，放大有效的，砍掉低回报的。
- 第 3 个月（第 9-12 周）：发布"招牌内容/活动"，沉淀剧本，规划下一个 90 天。
- 三种战略选一：可信度（专家访谈、客户声音）/ 数据（原创数据资产）/ 品牌提及（外联）。同文件。

技术与写法（官方+行业，[摘要]）：
- 先检查 robots.txt 是否挡了 OAI-SearchBot、Googlebot、Bingbot、Claude-SearchBot、PerplexityBot（约 5 分钟）。`digest` Free GEO #11/#12；Ahrefs 模块三第 26 条。
- 关 JS 测试页面主答案是否还在；ChatGPT 爬虫不渲染 JS。`digest` Free GEO #15。
- 每节先给答案，标题写成问题，段落自洽。`digest` Free GEO #19，官方 Bing + 行业共同支持。
- 真更新而非改日期。`digest` FAQ 10。
- 注册 Bing Webmaster Tools（行业观点认为 ChatGPT 依赖 Bing，非官方）。`digest` Free GEO #13。
- 不要做：llms.txt（官方不要求，97% 从未被请求）、为 AI 专门改写、切碎内容。`digest` §6。

### 2.d 成功指标、测多久、加码/停

- 指标：被提及率（按 AI 工具分开）、被链接率、AI 声量占比（share of voice）、被引域名、回答准确率、GA4 AI 渠道会话与转化、自报来源。`cxl/ai-visibility-measurement/12_...`（Named / Linked / Share of voice / Search rate 四列）；`14` 页。
- 补充读数：Search Console 的生成式 AI 报告（只看展示，无点击）和 Bing Webmaster Tools 的 AI 表现报告，每月约 20 分钟手工导出。`cxl/ai-visibility-measurement/15_read-what-google-and-bing-report-about-ai-search.page.txt`，引语："It takes about 20 minutes a month."
- 复测节奏（课程原表）：深度每周一自动；基线每月；质量在修复后 1-2 周、每次新模型发布后、改名或改价后；规范描述每月；广度每月同题集，每季度换新题集。`cxl/ai-visibility-measurement/19_...`
- 修复后什么时候看：自己网站改后 1-2 周；第三方档案 2-4 周；训练数据里的错误要等下一个模型发布。同文件。
- AI 流量会被低估：Direct 里有 ChatGPT 应用的流量；AI Overviews 的点击算在 Google 自然搜索里。`cxl/ai-visibility-measurement/14_...`
- 加码/停止：课程没给硬阈值；"小数点几的周变化通常是噪音"（`09` 页）。加码依据：自己 GA4 里 AI 带来的转化是否在涨，对比成本（API 费用）。（推断）

### 2.e 资源需求

- 钱：每周约 600 次 API 调用的追踪，各 AI 供应商计费；需要付费 Claude 计划、n8n、Google Cloud 项目。`cxl/ai-visibility-measurement/02_...`、`07_...`。初期可只开 10 个提示词。
- 时间：每月基线读数约 20 分钟；10-30 分钟审站内描述；档案更新"一个下午"（`18` 页），但 Crunchbase 之类要几周生效。
- 技能：GA4 和 Search Console 权限、能改全站字段（标语、页脚、Organization schema）。
- 客户配合：品牌事实表要客户签字确认；档案登录要客户自己或授权；向第三方发更正要用客户名义。`18` 页。

### 2.f 哪类业务不适合

- 课程没有明确列出"不适合"。可推断的信号：
  - 没有可被引用的第三方来源生态的业务（（推断））；
  - 流量本来就靠品牌词、短期追求成交的业务，先把可见度基线测了再决定（（推断））。
- 注意：Kevin Indig 的可用性研究样本很小（几十人），课程自己说"方向不是普查"。`digest` Free GEO #4。

### 2.g 课程间冲突

- Google 官方：GEO 仍是 SEO，不需要额外动作；iPullRank 等主张 GEO 是独立学科。`digest` Free GEO #2、§8。
- schema：Google 说不必；Bing 文档推荐用 JSON-LD；课程判为"证据未证实但无害"。`digest` §8。
- 品牌提及：Google 要求"不要追求不真实的提及"；Ahrefs 称提及相关性最高；Vasco 称 PR 本质有效。以"真实可验证的提及"为准。`digest` §5、§8。
- 新鲜度更新频率有 30 天、季度、6 个月三种口径。`digest` Free GEO #21 的读法：以 6 个月为清理线，重要页面至少每季度复审，30 天只是观察值。
- CXL 提示：AEO 圈里很多说法是未验证的意见，有的与 Google 自己的指导冲突，所以要先验证再采用。`cxl/build-your-aeo-research-pipeline/02_aeo-research-pipeline.page.txt`，引语："unverified opinion, or contradicts Google's own guidance"。
- 引用稳定性：Ahrefs 称超过 45% 的引用会在 AI Overview 刷新时变化。[摘要][厂商]

## 3. Google 商家资料（GBP）

### 3.a 判断值不值得做的信号和数据

1. 资格是第一道门槛：必须有"当面服务公众"的方式（有店面，或上门服务）。只在线、纯线上发货的电商不能做。
   - 来源 `ws/guides/11_can-your-business-be-on-google-a-guide-to-gbp-eligibility-by-business-type.md`
   - 引语："serves customers virtually instead of face-to-face, it is automatically ineligible"
   - 同样 `bl/gbp-handbook/08_gbp-for-service-area-businesses.md`："If you don't serve businesses in your local area and only operate online, then you are not eligible"（引语 14 词内：you are not eligible for a business profile）。
2. 搜索词本身有"本地意图"才值得做：看 Google 在这个词上是否出本地 3 件套（Local Pack）、地图。（推断，课程默认本地搜索，没有给一个"测词"的方法；`bl/local-seo-handbook/05_google-local-pack.md` 讲了 Local Pack 的构成，我没逐字读。）
3. 看当地竞品：用网格排名工具模拟不同位置，看谁排前面、他们的评论数、速度、地址位置。`ws/guides/13_how-to-develop-a-local-seo-strategy-the-complete-guide-for-small-businesses.md`，引语："your customer is the nexus of your market"。
4. 看你的地址是否在 Google 地图里的城市边界内；边界外会吃亏。同文件。`ws/guides/01_how-to-rank-in-surrounding-cities-or-towns-...md`："A business address outside Google Maps city borders hurts rankings."
5. 本地需求本身够不够：同 `ws/guides/13`，建议用社群、问卷、访谈判断本地需求，别开第四家一样的烧烤店。
6. Google 官方本地排名三要素：相关性、距离、知名度，不能花钱买。`digest` §4；`seo_geo_courses_1208/transcripts/web_google_gbp_ranking_help.txt`，引语："No way to request or pay for better local ranking."

### 3.b 阈值、数字、基准

- Whitespark 2026 排名因素调查（47 位专家，187 项，打分 0-5）：本地包前几名依次为主分类、词里带关键词的商家名（不合规）、搜索时是否营业（新增，第 5）、是否显示地址（非 SAB，第 7）、原生 Google 评论数量、评论新近度。`ws/local-search-ranking-factors-2026/01_report.md`（得分 227、223、189、176、170、164）。
- "营业状态"效应：营业时排名靠前，临近关门 60 分钟开始下滑。同文件，"60 minutes before you close you'll start to drop off"。
- 服务区限制：不超过约 2 小时车程。`bl/gbp-handbook/08_...`、`ws/guides/11_...`；超过 2 小时被 Whitespark 列为负面因素（第 53 位）。
- 新 GBP 评论：专家建议尽快拿 5-10 条，之后保持稳定。`ws/local-search-ranking-factors-2026/01_report.md` 专家回答，引语："get 5-10 reviews ASAP"（我读到的原话是 "5-10 reviews ASAP"）。
- 评论速度（Surfside 讲者，[摘要][厂商]）：看最近 30 天新增 5 星评论数。原文回查 `transcripts/yt_surfside_local_seo_course_2026.txt`，引语："How many new five-star reviews do you have in the last 30 days?"
- 验证耗时：邮件验证后最多约 1 周人工审核；明信片约 1 周到达+1 周审核；批量验证超过 10 个地点要几周。`bl/gbp-handbook/04_verifying-google-business-profile.md`（我读到的是 FAQ 摘要，精确位置在 04 号文件）。
- 图片：至少 400×300 像素，推荐 1200×900。`ws/gbp-guide/14_photos-videos.md`；Google 建议每类至少 3 张。
- Posts：Whitespark 服务客户每周一次，称这是通常推荐的节奏。`ws/gbp-guide/15_google-posts-aka-updates.md`，引语："We publish them once a week for our SEO Services clients"。
- 评分与转化：转化率在 4.9 星最高；3.5 星升到 3.7 星时转化增长最快。回复至少 32% 评论的企业转化率高 80%。`bl/gbp-handbook/09_google-business-profile-conversion-factors.md`（引 Womply 数据，原文引语见该文件）。
- 隐藏地址会降排名：专家们一致认为去掉地址后排名大幅下降，唯一办法是有一个有门头、有人值守、有直接接听电话、至少接待部分当面客户的真实办公室。`ws/guides/11_...`

### 3.c 起步做法与顺序

课程里最完整的清单来自 Surfside（[摘要][厂商]）和 BrightLocal/Whitespark 手册（[课程原文]）。拼成顺序：

第 1 周：资格与建档。
1. 判断业务模型：单店、多店、上门服务（SAB）、混合；确认能建几个档案、有什么特殊规则。`ws/guides/11_...`
2. 创建并验证；名称与门头招牌一致，不塞关键词；主分类选对，附加分类只加真实提供的。`bl/local-seo-handbook/20_local-aeo-checklist.md` 第 1-3 条；`digest` §4。
3. 逐项添加服务（课程反复说"服务项列得越多越好"），填营业时间（含节假日）、电话、属性。`bl/local-seo-handbook/20_...` 第 4-5 条。

第 2-4 周：
4. 上传真实照片/视频（门头、内部、员工、施工、车辆标识）。`ws/guides/11_...`
5. 建评论获取流程：服务完成后立即发短信/邮件/二维码，附评论链接，问具体问题，不要等几个月；不要有偿，不要筛选式诱导（review gating）。`bl/review-handbook/08_how-to-ask-for-reviews.md`，引语："Don't Wait Too Long Before Asking for a Review"（小标题）；`bl/review-handbook/24_review-gating.md`。
6. 站内：GBP 链接的页面要有好的标题和内容，并被内外链指向。`ws/local-search-ranking-factors-2026/01_report.md`

第 5-12 周（每周）：
7. 每周 1 条 Post；回复所有评论；回答 Q&A；检查 Google 推送的"建议修改"和地图 pin；每月更新一次内容。`digest` Surfside 第 8 条；`bl/local-seo-handbook/20_...` 第 6 条。
8. 做服务页和城市+服务页（要有真实本地内容：街区名、本地案例、实拍照片），服务区域页链到各城市页。`digest` Surfside 第 16-17 条；`ws/guides/08_guide-to-the-perfect-service-area-landing-page.md`。
9. 建网格排名追踪，设基线，3-5 个月为周期汇报趋势。`digest` Surfside 第 23 条。

产出：已验证的 GBP、服务/属性/照片齐全、评论获取流程、每周 Post 与回复记录、基线网格排名。

### 3.d 成功指标、测多久、加码/停

- 指标：GBP 后台的互动、来电、网站访问、路线请求；网格排名可见度（Surfside 讲者说目标是"可见度从 20% 到 60%"）；评论数、评分、近 30 天新评论数；有效来电。`digest` Surfside 第 5、23 条；`bl/gbp-handbook/24_google-business-profile-insights.md`（标题）。
- 时间：Surfside 讲者说 3 个月看不到变化，一年两年后才有效（[摘要][厂商]）；Whitespark 专家称新近评论能让新 GBP 较快进入前列。
- 评分更新延迟：新评论后评分可能要 2 周才更新。`bl/gbp-handbook/` 评论相关页的 FAQ。
- 加码/停止没有阈值（（推断））：看网格可见度和来电是否随评论速度上升；评论速度是 Whitespark 与 Surfside 都强调的杠杆。

### 3.e 资源需求

- 时间：课程强调每周 Post+回复+评论征集是持续工作；BrightLocal 称每月只需 20 分钟排一次发帖日程（"20 minutes on one weekend per month"，`bl/gbp-handbook/15_...`）。
- 钱：GBP 本身免费；工具是可选：BrightLocal 约 44-50 美元/月、Whitespark 排名网格 10 美元/月起（Surfside 讲者报价，[摘要][厂商]，要用前查最新价）。
- 技能：基本运营；多地点要权限管理。
- 客户配合：必须有真实地址/电话/营业时间；评论靠客户的真实客户；有人接电话；提供实拍照片。

### 3.f 哪类业务不适合

- 纯线上、只发货、不当面服务的业务不能做。`ws/guides/11_...`
- 虚拟办公室、PO Box 不允许。同文件，"Do not attempt to use virtual offices or P.O. boxes"。
- 上门服务业务（SAB）可以做，但必须隐藏地址，且排名有劣势；上述劣势的唯一解法是有一个合规的真实办公室。`ws/guides/11_...`
- 服务区超过约 2 小时车程不要设。`bl/gbp-handbook/08_...`
- 想用多个 GBP 覆盖远城市（Surfside 的"再开一个 GBP"）违规风险高，课程摘要标为存疑。`digest` §4、Surfside 第 11 条；Whitespark 也把"重叠服务区"列为负面。`ws/local-search-ranking-factors-2026/01_report.md`
- 教育机构类：2019 年起评论可能被关。`ws/guides/11_...`
- 酒店/民宿等有实体物业的住宿业：课程里没有专门章节（我 grep 过 "hotel/lodging" 没有找到资格说明），应按有实体的单店处理，但具体规则需另查 Google 官方（（推断））。

### 3.g 课程间冲突

- 名称加关键词：Whitespark 排名因素把"商家名含关键词"排第 2，但同时说这违规、有停用风险；Google 与 BrightLocal 要求与招牌一致。`ws/local-search-ranking-factors-2026/01_report.md`、`digest` FAQ 12。
- 营业时间：专家说营业状态是第 5 大因素，有人延长营业时间或雇答录服务；Whitespark 同时警告实体店不要谎报时间。同文件。
- 地址：专家认为隐藏地址会掉光排名；Google 要求 SAB 隐藏地址。`ws/guides/11_...`
- 开业日期：Surfside 讲者说可以往前填，但自己说不知影响；其他课程要求信息真实。`digest` Surfside 第 6 条，存疑。
- 城市页规模（372 页）：Surfside 讲者称正常，Google 官方称批量生成有 scaled content abuse 风险。`digest` Surfside 第 17 条与 §4。

## 4. 评论站与目录站（citations、reviews）

### 4.a 判断值不值得做的信号和数据

1. 本地商家和有实体的业务都该做；没有门店的上门服务商也可以做，只是要选支持隐藏地址的站。`bl/citations-handbook/16_local-citation-faqs.md`，引语："there are plenty of citation sites out there that are a perfect fit for service-area businesses"（原文在 `bl/gbp-handbook/08_...`）。
2. 看 AI 最常引用哪些目录和评论站：GBP、Yelp、Facebook、Tripadvisor、OpenTable（酒店餐饮）。`bl/local-seo-handbook/20_local-aeo-checklist.md`，引语："Yelp shows up in 80% of ChatGPT's local answers."
3. 看你的品类里最常被引用的行业目录和榜单：Whitespark 让客户问 ChatGPT/Gemini 它们认为哪些站重要。`ws/local-search-ranking-factors-2026/01_report.md`，引语："you can ask ChatGPT and Gemini which sites"（片段）。
4. 竞品基准：引用数量至少追平最大的竞品。`bl/citations-handbook/05_what-is-local-citation-building.md`，引语："there's no magic number that you should target"。
5. Whitespark 2026 AI 搜索因素排名前 4：进入专家榜单（best-of 列表）、每个服务一页、在行业相关站点上有存在感、高质量非结构化引用（新闻、博客、政府、协会）。`ws/local-search-ranking-factors-2026/01_report.md`，引语："3 of the top 5 AI Search visibility factors are citation factors."
6. 评论方面：看评分是否低于对手（55% 的消费者不会选低于 4 星的）、评论是否新近。`bl/review-handbook/02_benefits-of-online-reviews.md`，引语："55% of consumers won't use a business with fewer than four stars"。

### 4.b 阈值、数字、基准

- 评论：55% 消费者不选低于 4 星；85% 不考虑低于 3 星。`bl/review-handbook/02_...`
- 新近度：49% 的人认为一个月内的评论让他们更有好感。`bl/review-handbook/07_what-matters-in-online-reviews.md`
- 回复：55% 的消费者在意商家是否回复。同文件。
- 评论照片：40% 的人认为图片是评论的重要部分。同文件。
- 信任度下滑：相信评论像个人推荐的人从 2020 年的 79% 降到 48%。同文件，说明评论真实性在被质疑。
- Google Ads 商店评分扩展需要至少 100 条评论和 3.5 星。`bl/review-handbook/02_...`
- 评论多平台分散：78% 的消费者每周至少上网查一次本地商家信息，所以多个评论站更好。`bl/review-handbook/07_...`
- 引用数量：没有魔法数字。`bl/citations-handbook/05_...`
- 引用地位：Whitespark 的权重表里引用组 2026 年又掉了约半个百分点，但在 AI 可见度里反而上升。`ws/local-search-ranking-factors-2026/01_report.md`
- 回复评论比例：回复至少 32% 的评论转化高 80%（见 3.b）。

### 4.c 起步做法与顺序

结构化引用（目录/商家档案）：
1. 先做核心：Google Business Profile、Apple Maps、Bing Places、Facebook、Yelp、Nextdoor、BBB（BBB 要付费会员）；再免费通用目录，再行业目录。[摘要][厂商] `digest` Surfside 第 19 条；CXL 链接课也列了 Facebook Business、Apple Maps、Google My Business、LinkedIn、Bing、Yelp、Tripadvisor。`cxl/seo-link-building/13_how-build-quality-backlinks-using-directories.transcript.txt`
2. 每条都填满字段，NAP 一致，描述第一句写清"谁、做什么、在哪里"（Whitespark 建议用 semantic triple）。`ws/local-search-ranking-factors-2026/01_report.md`
3. 建完等几周让 Google 收录；用工具或表格追踪状态。`bl/citations-handbook/15_tracking-status.md`
4. 重复档案要清理；搬迁要更新。`bl/citations-handbook/04`、`14`（标题）。

避免：书签站、Tumblr/Reddit 之类不算引用；付费软文、PBN 链接不算好引用；信息不全的引用。`bl/citations-handbook/11_local-citation-bad-practice.md`

评论：
5. 每笔交易后立即请求，问具体问题（比如最喜欢哪一项），用邮件/当面/社媒/短信。`bl/review-handbook/08_how-to-ask-for-reviews.md`，"If you ask for a generic review, you'll get generic responses."
6. 对耗时的平台（如 Tripadvisor）同时给一个更快的平台选项（如 Yelp）。同文件。
7. 回复所有评论（含差评），按法规处理联系方式授权。`bl/review-handbook/13`、`14`、`09`（标题）。
8. 不做评论筛选（review gating）和评论交换，不买评论。`bl/review-handbook/24_review-gating.md`、`25_review-schemes-to-avoid.md`。
9. 站内放一个评论/证言页并放进主导航。`ws/local-search-ranking-factors-2026/01_report.md`

非结构化引用（AI 时代重点）：
10. 争取本地新闻、行业博客、播客、协会、榜单/best-of 列表的提及。`ws/guides/04_whitesparks-guide-to-unstructured-citations-for-ai-visibility.md`，引语："any mention of your local business on any online third-party publication"。
11. 本地外链：赞助本地活动（要确认对方网站真的列出赞助商并链接）、商会/协会会员、本地合作伙伴互链、本地媒体客座稿。[摘要][厂商] `digest` Surfside 第 20 条。
12. 英语/多平台：AI 用的来源和 Google 不同，要测每个 AI 平台实际引用哪些站，再决定去哪里拿评论。`ws/guides/03_whitesparks-guide-to-googles-ai-mode-for-local-businesses.md`："Audit which sources AI Mode cites for your industry"（原文要点之一）。

频率：每月复查引用与评论一次（BrightLocal AEO 清单要求设月度提醒）；评论获取是持续流程。`bl/local-seo-handbook/20_...`

产出：引用清单表（站点、状态、NAP 是否一致、链接）、评论获取流程、回复规则、非结构化提及目标清单。

### 4.d 成功指标、测多久、加码/停

- 指标：引用数 vs 最大竞品；NAP 一致率；评论数、评分、近 30 天新增、回复率；AI 提及里这些站出现的比例（前面 2.d 的广度测量里"被引最多的站"）。`cxl/ai-visibility-measurement/12_...`
- 时间：引用建完要等几周；Crunchbase 等站更新后 AI 工具"可能要几周"才跟上。`cxl/ai-visibility-measurement/18_...`
- 加码/停止：课程没给硬阈值。依据是 AI 广度报告里"最常被引用的站"，去其中没有你的地方（`cxl/ai-visibility-measurement/12_...` 的原话方向）。（推断）

### 4.e 资源需求

- 钱：引用工具可选，BrightLocal Citation Builder 按条一次性付费；Whitespark/Semrush Local 各有月费（[摘要][厂商]，Surfside 讲者报价，用前核实）。BBB 要会员费。
- 时间：引用手建很耗时；评论征集要成为日常流程；回复评论持续。
- 技能：NAP 管理、基本沟通。
- 客户配合：要提供稳定的 NAP、业务描述、照片；评论要靠真实客户；要有人回复。

### 4.f 哪类业务不适合

- 没有任何当面服务或本地服务属性的纯线上业务，本地引用价值有限；Whitespark 指出这类业务本来就不符合 GBP 资格。`ws/guides/11_...`（（推断）延伸到引用）
- 住宿/餐饮类反而更依赖行业评论站（Tripadvisor、OpenTable）。`bl/local-seo-handbook/20_...`
- 教育机构的 Google 评论受限。`ws/guides/11_...`
- 想靠买评论、互换评论、筛选评论的做法不适合任何业务（平台政策）。`bl/review-handbook/24`、`25`、`23_review-platform-guidelines.md`。

### 4.g 课程间冲突

- 引用权重：Whitespark 的排名权重里引用在下降，但 AI 可见度里升高；BrightLocal 引用手册仍把它当本地排名基础。`ws/local-search-ranking-factors-2026/01_report.md`；`bl/citations-handbook/02_local-seo-and-citations.md`
- 老式目录：Whitespark 专家称"纸质目录类越来越不相关"，行业专属站和评论站在上升；CXL 链接课仍推荐 Yellow Pages 之类通用目录。`ws/.../01_report.md` 专家回答；`cxl/seo-link-building/13_...`
- 目录是否有 SEO 价值：CXL 链接课说好目录不伤 SEO 且带来信任；坏目录（只为外链而生）不建议。同 13 文件。
- 评论要求：BrightLocal 称不能只向 Google 发评论请求，要分布在行业评论站（Whitespark 同）；Surfside 讲者专注于 Google 评论。`ws/.../01_report.md`；`digest` Surfside 第 12 条。
- 数字注意：AI 引用 GBP 占 28.6% 来自 BrightLocal 自家 20 万提示词研究，是厂商数据。`bl/local-seo-handbook/20_...`

## 5. 跨渠道速查（给评分表用）

| 渠道 | 最关键的判断信号 | 起步第一步 |
|---|---|---|
| SEO | 有现成搜索需求；结果页能否打赢（域名权重差距、结果被官方文档占满）；词是否有购买意图（高/中/低/零四级） | 可行性检查 + 选题表（搜索量、排名可能、预估月流量、意图、增量价值），先做钱页 |
| AI 搜索 | 品牌被第三方提及与引用的情况；用中性提示词跑出的"被提及率"（需 ±误差范围）；robots 是否放行 | 先放行爬虫、写品牌事实表、跑固定提示词集定基线，再补缺页并进入榜单/评测 |
| GBP | 是否有当面服务（有店面或上门）；地址是否在城市边界内；本地竞品评论和排名 | 验证资料、主分类和服务项填满、实拍照片、建评论获取流程 |
| 引用与评论 | AI 与 Google 在你品类里最常引用哪些站；评分与近 30 天评论量对比竞品 | 核心档案 NAP 一致 + 每笔交易后即时索评 + 回复所有评论 |

## 6. 我没读到或没核实的部分

- 5 门空 CXL 课程和 increase-visibility 课程没有内容，无法给出它们的立场。
- CXL SEO 链接课我只读了 02 和 13 的全文、05/06 的摘句，其余只看标题。
- BrightLocal Academy（含"Create winning local SEO strategy"等）只有大纲。
- Whitespark 2026 排名因素报告 24 万字，我只读了概览、新增因素、前几名和 AI 因素排行，没读专家问答全文。
- `digest` 里 Surfside、Surfer、Ahrefs 的数字我只抽查了 0.664 和"30 天评论速度"两处原文，其余是摘要转述。
- 课程中没有找到"酒店/住宿业 GBP 资格"、"B2B 制造业该不该做 GBP"的专门章节。
