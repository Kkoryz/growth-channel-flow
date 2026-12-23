---
handbook: seo
channels: [seo]
written: 2026-12-13
basis: [课程, 课程, 部分课程, 课程, 部分课程, 部分课程, 课程, 部分课程, 部分课程, 部分课程, 课程, 部分课程, 部分课程, 课程, 没有课]
---

# SEO 手册（单渠道方案用）

内部笔记，不给客户。小节按 growth-channel-ops 的 15 节骨架排，每节标题后写依据强弱（课程 / 部分课程 / 没有课），front matter 的 `basis` 按 1–15 节顺序记同样的值，`plan_check.py` 读它判"依据不足"。

引语写法同 `tools/quote_check.py`：反引号里 `课程目录/NN "逐字引语"`。来源大半搬自 `growth-feasibility/references/search.md` 第 1 节，引语已逐条回原文重核（2026-12-13）。课程没讲的写"课程没讲：<做法来源>"，没有来源的写"课程没讲：Claude 规则（待找课）"加找课关键词。

SEO 在可行性量表里算品牌渠道（`growth-strategy/26 "social media, PR, SEO, community, e-mail, newsletter"`），第 2、10、11 节用品牌版字段；业主要求按增长渠道测时，改用增长版字段，并在第 1 节写明。

## 1. 结论和角色（课程）

- 开头照抄第 10 步该行：三个计分项、总分、结论、资源参考分（顺序同第 10 步报告）、角色（品牌）。课程说不是每家都该做 SEO：`bottom-funnel-seo-strategies-win-tough-niches/05 "I definitely don't think all companies need to do SEO."`。
- 先复核"有没有现成需求"：`bottom-funnel-seo-strategies-win-tough-niches/03 "do you even have demand out there for the thing that you offer?"`。第 10 步打分时搜索量是免费信号，这一步用第 13 步已付费查过的量和排名复核；结论和第 10 步冲突（例：第 13 步查到本季能打的成交词不到 15 个），写 decisions 和 owner_queue，方案第 1 节标"复核：和第 10 步结论不一致，待业主定"，不自动改排名（课程没讲：主会话链条设计 2026-12-13）。
- 和谁共用资源：SEO 和 AI 搜索、目录站共用页面和事实表，第 1 节写一句"和 X 共用"。品牌渠道和增长渠道指标分开：`growth-strategy/26 "Brand and growth have their own KPIs."`。

## 2. 目标和假设（课程）

- 品牌版：写"让谁、在搜什么的时候、看到我们并记住什么"。品牌渠道要单独测、看得更久：`growth-strategy/28 "they should be tested in a different way"`、`growth-strategy/26 "these channels take longer. They're not quick fixes."`。每个目标要有一个明确指标：`brand-strategy/04 "with every strategy, you need to make sure you have a very clear KPI"`。
- 增长版（业主点名按增长测时）：四段式假设"因为（第 13 步的量和排名）→ 我们做哪几页 → 预期谁会多来询价 → 用什么衡量"：`strategic-research-experimentation/10 "There are four main parts to every hypothesis."`。
- 字段：品牌版写 **目标**、**衡量指标**、**基线**、**复查节点**、**结果怎么处理**、**预算和资源**、**怎么做**；增长版写 **目标**、**假设**、**测试时长**、**成功标准**、**阶段基准**、**结果怎么处理**、**预算和资源**、**怎么测**、**粗算**（和可行性 rubric 的 `brand_plan.fields`、`test_plan.fields` 同名）。

## 3. 受众和现状（部分课程）

- 先判起点属于哪一类，最常见的是"自然流量主要来自品牌词"：`bottom-funnel-seo-strategies-win-tough-niches/05 "Organic traffic is primarily branded search."`。
- 受众写"在搜什么、想解决什么"：`sg/ahrefs_seo_course_beginners_2021_all14/00 "search intent represents the reason behind a searcher's query"`。买家原话里的说法优先于我们自己的行业词。
- 同行现状：第 5 步竞品主表里谁在这些词上有页面、结果页被谁占着。看结果页时注意意图错配很常见：`bottom-funnel-seo-strategies-win-tough-niches/05 "Misalignment to search intent is common."`。
- 自家现状（现有页面、排名、收录）课程没讲：第 13 步产出 `seo_url_map.csv`、`seo_topic_sheet.csv`，第 14 步 `citable_pages.md`。

## 4. 选点（课程）

选点 = 具体的词和页面。每个都要能在第 13 步的选题表或网址表里找到（plan_check 查）。

- 选词三条件：有量、有排名可能、能给出大模型答不了的东西：`seo-driven-editorial-calendar/02 "add value beyond what is found in a large language model"`。排名可能看结果页里权重不高于我们的站多不多：`seo-driven-editorial-calendar/02 "many, many sites that have equal or lower domain authority than your site"`。
- 纯定义类、没有购买意图的词不做：`bottom-funnel-seo-strategies-win-tough-niches/05 "Absolutely zero buying intent whatsoever"`。
- 小站打不过头部词时转长尾：`bottom-funnel-seo-strategies-win-tough-niches/04 "What you have to do is accept reality, and you have to go long tail."`。
- 有投广告的，先看广告里在转化的词：`bottom-funnel-seo-strategies-win-tough-niches/03 "what a company is spending money on in Google Ads"`。
- 方案第 4 节列：本季成交词 8–15 个（词、月量、意图、目标网址）、要刷新的老页面、本季不做的词一行带过。词和量照抄第 13 步，不重查、不另估。

## 5. 设置清单（部分课程）

每条写"谁做"和事实编号，没有的写"待业主给"。

- 网站分析和 Search Console 能看到数据，代理拿到只读权限：`cro-agency-masterclass/08 "You cannot optimize if you don't have access to data."`。
- 先写衡量计划再装追踪；询价感谢页记一个线索事件：`strategic-analytics-framework-ga4/11 "Make sure you fill this out before you start jumping into Google Tag Manager."`、同课 `"by using the thank you page"`。
- 来源标记一律小写：`google-tag-manager-beginners/26 "just make them lower case"`。
- 先把核心目录和商家档案建齐，算第一批外链：`seo-link-building/13 "But not all directories are bad."`（目录清单见 `local.md` B 章第 4 节）。
- 每条设置写"谁做、要不要业主登录"课程没讲：Claude 规则（待找课）。找课关键词：SEO onboarding checklist access; client SEO setup responsibilities。

## 6. 内容和信息（部分课程）

- 先做能成交的服务页、对比页，再做支撑问题页：选题表的意图列决定先后。已经排在第二页附近的老页面先刷新，比新写快：`bottom-funnel-seo-strategies-win-tough-niches/05 "Generally, refreshing is going to get you faster results than doing something net new."`。
- 选题从买家的真实顾虑来；课程讲的是听销售录音：`bottom-funnel-seo-strategies-win-tough-niches/03 "And you will know that only if you listen to sales calls."`。我们签约前没有销售录音，用第 4 步买家原话代替（课程没讲：Claude 规则（待找课），找课关键词：VoC keyword research without sales calls; customer language SEO topics）。
- 支柱落到页面：第 7 步的主标题和支柱写进成交页首屏和标题；每个选题挂选题编号或原话编号（E 开头）。
- 首批 8–12 个选题；问题页简报只在 SEO 是本季测试时出（主会话链条设计 2026-12-13）。

## 7. 渠道内的做法（课程）

- 每页先对上搜索意图：`sg/ahrefs_seo_course_beginners_2021_all14/00 "matching search intent is one of those must-do things"`。
- 刷新只给"差一点就上首页"的页：`bottom-funnel-seo-strategies-win-tough-niches/05 "Now, a refresh is when you have something that is within striking distance."`；排得很深的页不刷新，重写：同课 `"There's nothing to refresh."`。
- 外链没有统一数字，看第一页同行有多少：`seo-link-building/02 "There is no standard number of backlinks or referring domains"`。
- 改标题这类改动做前后对照，2–4 周再看：`growth-focused-seo-testing/06 "two to four, sometimes even more than four weeks"`；结果看不懂可以延长：`growth-focused-seo-testing/08 "Then we can extend the duration of the experiment as well."`。
- 城市页、服务页批量做的前提是有独有的数据：`page-site-programmatic-seo/10 "Do you happen to have a database of unique information?"`；没有就每页单独写本地内容，不套模板批量出。
- 专业内容找懂行的人访谈：`bottom-funnel-seo-strategies-win-tough-niches/04 "the CEO or I interview the product experts themselves"`。

## 8. 节奏（部分课程）

- 发布频率按产能，质量不降为前提：`seo-driven-editorial-calendar/04 "If that's only two pieces per month, that's okay."`、同课 `"If it's two per week, that's great as long as the quality does not suffer."`。
- 90 天顺序：第 1–2 周设置和选点 → 第 3–6 周成交页和刷新 → 第 7–12 周支撑页、目录外链、标题测试。顺序是 `growth-feasibility/references/search.md` 1.c 按几门课拼的，课程没讲：Claude 规则（待找课）（单一课程没给 90 天分周）。找课关键词：SEO 90 day plan; SEO roadmap first quarter。
- 每周交给 growth-weekly 出页面草稿（`article_` 开头），每天的事 SEO 没有，不接 growth-daily-social（课程没讲：growth-weekly、growth-daily-social 现有分工）。

## 9. 投入（部分课程）

- 时间也算成本：`growth-strategy/29 "Time is money, too."`。竞争词的总投入课程估得很高（`bottom-funnel-seo-strategies-win-tough-niches/04 "this is going to look like a $20,000 total effort"`），所以小业务只打长尾和成交词；这个金额只进内部版，客户版不写。
- 我们和业主各自每周几小时：课程没讲：Claude 规则（待找课）（参照第 10 步资源匹配档：每周 2–4 小时为 7–8 档）。找课关键词：SEO hours per month small business; SEO resourcing。
- 预算写估计（标依据和把握度，测完换真实花费，见 SKILL.md C11），最终金额由客户定（业主 2026-12-23：预算写估计，替换 2026-12-11"方案不定预算"）。

## 10. 衡量和过线（部分课程）

- 三层指标：产出、先导（目标词排名、目标页自然访问）、结果（询价）。内容页很少直接成交，看首次接触：`bottom-funnel-seo-strategies-win-tough-niches/05 "first touch attribution model"`。
- 品牌版主指标看非品牌词的展示和点击、品牌搜索随时间的变化：`growth-strategy/26 "such as brand searches over time"`；做前记基线、做后比：`brand-strategy/04 "before we do an effort in a specific channel versus after"`。
- 第 3 个月看方向、第 6 个月定去留：`align-sales-marketing-and-leadership-b2b/02 "Brand recall takes three to six months of dedicated effort"`。
- 过线值的具体数字课程没讲：用第 11 步 `assumed_rates.csv` 和第 13 步的量粗算，标"估计，第一个月数据出来后替换"（Claude 规则（待找课））。找课关键词：SEO KPI benchmarks small business; organic leads target。

## 11. 停线和结果处理（课程）

- SEO 改动的结果有正、负、中性三种，中性很常见：`growth-focused-seo-testing/08 "It's very common as well to just have neutral results."`；负的改回去基本能恢复：同课 `"we can pretty much always recover previous performance"`。
- 一次测试定不了渠道生死：`growth-strategy/29 "One test doesn't determine whether a channel works for you."`。品牌渠道边做边调：`brand-strategy/04 "test, learn and adjust your plan along the way"`。
- 有访问没询价时，换更接近购买的词，不靠弹窗：`bottom-funnel-seo-strategies-win-tough-niches/05 "Misalignment to search intent is common."`（讲意图错配）。
- 高于、达标、低于各做什么写成表；同一结果两次才算赢：`experimentation-led-gtm/03 "hit success twice before you declare a win"`。

## 12. 风险和红线（部分课程）

- 不买链接、不批量生成没有独有内容的城市页（见第 7 节，`page-site-programmatic-seo/10 "Do you happen to have a database of unique information?"`）。
- 页面里不编案例、客户数、年限；价格只写 profile 允许的说法（课程没讲：CLAUDE.md 第 3 节通用红线 1、2）。
- 改网站要业主批准、业主或其建站方上线；我们不拿后台发布权限（课程没讲：业主红线 publish 硬停）。

## 13. 业主要做的事（部分课程）

- 开数据权限：`cro-agency-masterclass/08 "Use a checklist for scope, access, tools, communication, and reporting."`（页面）。
- 给专业事实、接受一次访谈：`bottom-funnel-seo-strategies-win-tough-niches/04 "the CEO or I interview the product experts themselves"`。
- 批准每页上线、每月看一次报表；每周时间写数字（课程没讲：Claude 规则（待找课），找课关键词：client time commitment SEO retainer）。

## 14. 线索交接（课程）

- 引第 10 步报告"线索交接"一节；本渠道只写入口差别：SEO 的询价从网站表单和电话来，表单进来几分钟内联系：`experimentation-led-gtm/18 "within like 2 to 5 minutes"`。
- 表单加"你是怎么知道我们的"开放填写：`b2b-gtm-strategy-get-10m-arr/08 "an open text field in our demo form"`。

## 15. 第一批交付（没有课）

课程没讲：growth-weekly 草稿规则。第一批：设置清单（第 5 节表）、首批 2–3 页成交页草稿或第 13 步已有简报的改写（`article_` 开头，`>` 英文块 + `中文：` 行 + 依据标签，过 `check_weekly.py`）、要刷新页面的标题和描述改写草稿。
