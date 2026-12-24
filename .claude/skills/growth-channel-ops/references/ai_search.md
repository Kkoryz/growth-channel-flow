---
handbook: ai_search
channels: [geo]
written: 2026-12-13
basis_geo: [部分课程, 课程, 课程, 课程, 课程, 课程, 部分课程, 部分课程, 部分课程, 部分课程, 部分课程, 部分课程, 课程, 部分课程, 没有课]
---

# AI 搜索手册（GEO / AEO，单渠道方案用）

内部笔记，不给客户。小节按 growth-channel-ops 的 15 节骨架排，每节标题后写依据强弱（课程 / 部分课程 / 没有课），front matter 的 `basis_geo` 按 1–15 节顺序记同样的值，`plan_check.py` 读它判"依据不足"。

**和第 14 步（growth-geo）的分工**：第 14 步出"现状"——问题集 `geo_prompts.csv`、基线 `geo_baseline.csv` 和 `baseline/day0.md`、实体一致性清单 `entity_plan.md`、可被引用页面计划 `citable_pages.md`。本手册写的是"这个渠道本季怎么做"——设置清单、渠道内三种做法、90 天节奏、衡量和过线、停线。凡第 14 步已经写过的做法（问题怎么出、基线怎么抽、canonical 一套怎么写、页面怎么排序），方案里只引第 14 步的产出，不重写；本手册在对应节写"取第 14 步 S0X"。第 14 步的课程出处这里用到时重新逐字核过（2026-12-13）。

引语写法同 `tools/quote_check.py`：反引号里 `课程目录/NN "逐字引语"`；`sg/` 开头是 YouTube 字幕、`（页面）` 是只有页面文字的课。课程没讲的写"课程没讲：<做法来源>"，没有来源的写"课程没讲：Claude 规则（待找课）"加找课关键词。

AI 搜索在可行性量表里算品牌渠道（`rubric.yaml` 的 `geo.role: brand`），第 2、10、11 节用品牌版字段（**目标**、**衡量指标**、**基线**、**复查节点**、**结果怎么处理**、**预算和资源**、**怎么做**）。业主要求按增长渠道测时改用增长版字段，并在第 1 节写明。品牌渠道不套测试卡：`growth-strategy/28 "they should be tested in a different way"`。

## 1. 结论和角色（部分课程）

- 开头照抄第 10 步该行：三个计分项、总分、结论、资源参考分（顺序同第 10 步报告）、角色（品牌）。第 10 步这一行是免费信号打的，标着"待第 13、14 步复核"；本节写复核结论（用第 14 步 `day0.md` 和第 13 步的量）：买家问不问 AI、基线里本业务出不出现、AI 引用的是哪类站。和第 10 步结论冲突就写 decisions 和 owner_queue，方案标"复核：……，和第 10 步结论不一致，待业主定"，不自动改排名（课程没讲：主会话链条设计 2026-12-13）。
- 门槛依据偏弱，如实写：第 10 步默认过门槛，课程讲的是把产品页写全对哪类业务都管用，不是专讲谁该做 GEO：`sg/yt_vasco_geo_beginner_full_course/00 "works for any niche honestly"`。哪类业务不该做课程没讲：Claude 规则（待找课），找课关键词：GEO who should invest; AI search not worth it; zero-click B2B when。
- 先要有 SEO 基础和可被引用的页面：`sg/yt_ahrefs_aeo_course_full_86min/00 "SEO is the foundation of AEO"`；还没有网站或可被引用的页面，资源匹配打低（只标"资源不够"，不压排名）、先做第 13 步的页面（不判 wait）。
- 值不值得做的数据只支撑"值得"，不当门槛：`sg/yt_ahrefs_aeo_course_full_86min/00 "AI referral traffic accounts for about 0.25% of a site's total traffic"`；流量小但转化高，课程里几家的数据方向一致：`free-webinar-aeo-geo-best-practices-what-works-2026/01 "converted into leads at roughly three times the rate of traditional organic search"`。这些是厂商和咨询公司的样本，只写"方向"，客户版不写具体倍数（`build-your-aeo-research-pipeline/02 "unverified opinion, or contradicts Google's own guidance"`（页面）：圈内很多说法没验证，先验证再用）。
- 品牌渠道和增长渠道指标分开：`growth-strategy/26 "Brand and growth have their own KPIs."`。和谁共用资源：和 SEO、目录站、本地商家资料共用页面、事实表和 canonical 一套，第 1 节写一句"和 X 共用"。
- 两种说法有争议，第 1 节写明选了哪种：Google 官方称 AI 功能没有额外要求、GEO 仍是 SEO；也有人主张 GEO 是独立学科（出处 `growth-feasibility/references/search.md` 2.g，来自摘要）。本方案选"在 SEO 基础上加做提及和引用"，因为课程自己的数据显示被引页越来越多不在 Google 前十：`free-webinar-aeo-geo-best-practices-what-works-2026/01 "we went from 76% to 38%"`。

## 2. 目标和假设（课程）

- 品牌版：写"让谁、在问 AI 什么问题的时候、看到我们并记住什么"。先选一条主策略，其余放"暂不做"：`design-content-strategy-ai-visibility/32 "Rather than trying to execute everything at once"`、同课 `"Strategy is as much about what you don't do as what you do."`。课程给的三条：可信度（专家和客户声音）、数据（原创数据）、品牌提及（外联和合作）；按业务选，没有真实数据的不选"数据"（课程没讲：profile 红线，不编数据）。
- 四件要量的事（对应第 14 步和本节的指标）：`ai-visibility-measurement/02 "Is AI right about us?"`（说得对不对）、`ai-visibility-measurement/02 "Do we show up at all?"`（出不出现）、同课 `"How do we compare?"`（和同行比）、同课 `"What is AI worth to us?"`（值多少）。品牌题"说得对不对"最先做，因为错的事实比不出现伤害更直接（取第 14 步 S05）。
- 提及比被引重要：`free-webinar-aeo-geo-best-practices-what-works-2026/01 "focus on brand mentions more than citations"`；被引了但没点名叫"幽灵引用"，内容被用、品牌没出现：同课 `"Your content gets used, but your brand disappears from the answer."`。所以目标写"被点名"，不只写"被引用"。
- 每个目标有一个明确指标：`brand-strategy/04 "with every strategy, you need to make sure you have a very clear KPI"`。品牌渠道看得更久：`growth-strategy/26 "these channels take longer. They're not quick fixes."`。
- 增长版（业主点名按增长测时）：四段式假设"因为（第 14 步基线）→ 我们补哪几页、改哪几处档案 → 预期 AI 回答里多点名我们 → 用什么衡量"：`strategic-research-experimentation/10 "There are four main parts to every hypothesis."`。

## 3. 受众和现状（课程）

取第 14 步的基线，不重抽。方案第 3 节写：

- **买家问 AI 什么**：问题集三类（brand / category / problem）的数量和来源，problem 类来自第 4 步买家原话（编号 E）：`ai-visibility-measurement/07 "The Problem prompts are the most valuable, and the hardest."`（页面）。买家会不会问 AI 推荐服务商是相关度的证据，基线里 category 题 AI 给出的是不是服务商名单就是证据。
- **AI 现在怎么说我们**：品牌题答对、答错、没有（right / partly / wrong / missing）：`ai-visibility-measurement/05 "Verdict Meaning Right Every claim matches your fact sheet"`（页面）。答错的要写它引的是哪个站：`free-webinar-measure-and-improve-ai-visibility/01 "see which website, you know, these LLMs are citing to get this wrong answer"`。
- **AI 推荐了谁、引了哪些站**：基线里被引域名排行、被点名的同行和平台、来源类型（榜单文、软件或目录站、平台帮助页、Reddit、同行服务页）：`design-content-strategy-ai-visibility/26 "note the domains that are showing up the most regularly"`。同行挑直接竞争、规模相近的看：`free-webinar-measure-and-improve-ai-visibility/01 "choose direct medium sized competitors"`。
- **自家网站和档案现状**：被引过的自家页、排名靠后却被引的页最值得看，反推它为什么被选：`free-webinar-aeo-geo-best-practices-what-works-2026/01 "try to reverse engineer the signals that made that page citation worthy"`。自家 GA4 里 AI 来的访问现状（只读业主授权的数据；没授权写"待业主给"）。
- 基线只问一次时只看方向，如实写："每题只问 1 次，只看方向"：`ai-visibility-measurement/09 "Two mentions in five answers is 40%, give or take 43 points: direction only."`（页面）。

## 4. 选点（课程）

选点 = 具体的问题、页面、站点和档案。每个都要能在第 14 步 `geo_prompts.csv`、`geo_baseline.csv`、`citable_pages.md`、`entity_plan.md` 里找到（plan_check 查）。方案第 4 节列四张小表，第一列写原文：

1. **本季盯的问题**：从问题集里挑 10–15 个（brand 2、category 4–5、problem 6–8，和第 14 步基线抽样同比例），写题号和原文。不另造题：`ai-visibility-measurement/07 "neutral, no brand name outside Brand, no competitors, buyer's words"`（页面）。
2. **要补的页面**：基线显示 AI 引用的页面类型里自家缺的：`design-content-strategy-ai-visibility/27 "Create pages that you wish to appear as citations"`。课程列的几类：产品或服务页、用例页、案例页、榜单页、产品文档：同课 `"Do you have a listicle?"`。案例页只在 profile 允许、有真实案例时做（红线）。排序取第 14 步 `citable_pages.md`：`ai-visibility-measurement/18 "Rank each list by how many answers it affects"`（页面）。
3. **要进的第三方站**（"被收录"）：基线里 AI 引用的榜单文、目录站、评测站、行业站，按被引次数排。进去要给对方一个理由：`design-content-strategy-ai-visibility/27 "Ask what's in it for them"`。方案写站点类型和被引次数，不在客户版点名第三方站（红线）。
4. **要改的档案和旧页**：取第 14 步 `entity_plan.md`，先改 AI 最信的：`ai-visibility-measurement/18 "starting with the sites AI trusts most"`（页面）。本地有门店的商家，目录和评论站排前面（见 `local.md` B 章）。

选点不看站的规模看合不合适：`build-brand-mental-availability-zero-click-behavior/02 "Rule: ignore audience size. Choose fit and access."`（页面）。完整方案至少 5 个对象，不够就如实写"基线显示本行业被引的站很少"，不凑数。

## 5. 设置清单（课程）

每行写谁做、要不要业主登录；内容引事实编号（F 开头）或写"待业主给"。要登录的进 owner_queue（login）。

| 对象 | 做什么 | 谁做 | 业主登录 | 依据 |
|---|---|---|---|---|
| robots.txt | 搜索类爬虫放行（OpenAI、Anthropic、Perplexity 的搜索爬虫，加 Googlebot、Bingbot）；训练类爬虫开不开是业主的选择，不影响被搜索引用 | 我们出清单，业主或建站方改 | 是 | `sg/geo_freecourse_11/00 "Block it, and your site won't appear in search answers"`；各爬虫独立设置：同课 `"Each crawler setting is independent"`；Googlebot 和 Bingbot 别挡：`sg/geo_freecourse_10/00 "don't block Bing bot in robots.txt"` |
| 页面能不能被读 | 关掉 JavaScript 重开最重要的页：答案、表格、链接还在不在 | 我们 | 否 | `sg/geo_freecourse_07/00 "Turn JavaScript off in your browser and reload it."`；Bing 要普通链接、不要把主内容藏在客户端渲染后面 |
| Bing Webmaster Tools | 已验证 Search Console 的站可一键导入；看 AI 表现报告 | 业主授权，我们每月读 | 是 | `free-webinar-measure-and-improve-ai-visibility/01 "Very easy to add your website to Bing webmaster tools."` |
| Search Console | 生成式 AI 报告、品牌词筛选 | 业主授权，我们每月读 | 是 | `ai-visibility-measurement/15 "It takes about 20 minutes a month."`（页面） |
| GA4 | 建 AI 平台渠道分组；表单加"来源"字段；把询价、预约设成关键事件 | 我们出配置，业主或建站方改 | 是 | `design-content-strategy-ai-visibility/33 "Create channel grouping for AI platforms"`（页面）；`design-content-strategy-ai-visibility/33 "Add attribution fields to conversion forms"`（页面）；`ai-visibility-measurement/14 "Mark the events that matter as key events."`（页面） |
| 品牌事实表 | 每个事实对上事实表编号，价格、规模按 profile 允许的说法 | 我们 | 否 | `ai-visibility-measurement/04 "Write each answer from your source of truth"`（页面）；`ai-visibility-measurement/17 "Every number, customer name, or award comes from you."`（页面） |
| canonical 一套 | 规范句、tagline、短中长描述、About FAQ，取第 14 步 `entity_plan.md` | 我们出草稿，业主签字 | 签字 | `ai-visibility-measurement/17 "[Company] is a [category] [for audience] focused on [two or three things]."`（页面）；`ai-visibility-measurement/17 "Get the set signed off by the person who owns your company's words."`（页面） |
| 上线后 | 每改一页，到 Search Console 和 Bing 请求重新收录 | 业主或建站方 | 是 | `ai-visibility-measurement/19 "Request indexing for every page you changed"`（页面） |
| llms.txt | 可选，排最后：做了也没有证据说它带来引用 | 我们出草稿 | 否 | `sg/geo_freecourse_06/00 "cheap extra with an unproven effect"`；`free-webinar-aeo-geo-best-practices-what-works-2026/01 "97% were not even checked by AI"` |

- 先记一个"第 0 天"快照，之后每月对比：`ai-visibility-measurement/14 "Your first run saves a day-zero snapshot that every later run compares against."`（页面）。我们的基线用 ego lite 免登录平台，不付费，来源写在 `day0.md`。
- GA4、Search Console 的只读权限：`cro-agency-masterclass/08 "You cannot optimize if you don't have access to data."`（页面）。
- 每行"谁做、要不要业主登录"的分法课程没讲：Claude 规则（待找课）。找课关键词：GEO onboarding checklist; AI visibility client setup access。

## 6. 内容和信息（课程）

- **栏目 = 第 14 步 `citable_pages.md` 的页面类型**：服务页、用例页、比较或榜单页、FAQ、操作指南。每页挂问题编号（P 开头，指 `geo_prompts.csv`）、原话编号（E）和事实编号（F）。第 7 步的支柱落成这些页的标题和首段。
- **首段直接答案、每节能单独成立**：`sg/yt_ahrefs_aeo_course_full_86min/00 "put the answer first, then support it with context and examples"`；首段长度：`sg/yt_freeacademy_perplexity_citation/00 "Answer questions in 40 to 50 words."`；`sg/yt_ahrefs_aeo_course_full_86min/00 "every section on your page should be able to stand on its own"`；AI 按段落引用：`aeo-vs-seo-what-focus-rank-llms-and-ai-search/01 "citing passages versus trying to figure out if an entire article is relevant"`。
- **用买家的话**：页面用第 4 步原话，不只用行业词：`design-content-strategy-ai-visibility/27 "mapped to specific voice of customer phrases"`。买家"没有就不买"的条件放到显眼页（首页、服务页）：`aeo-vs-seo-what-focus-rank-llms-and-ai-search/01 "those deal breakers answered on prominent pages of your website"`。
- **比较和榜单**：课程说买家让 AI 做比较，所以"X 对 Y"、买家指南、榜单页常被引：`free-webinar-aeo-geo-best-practices-what-works-2026/01 "Own the comparison narrative."`；Ahrefs 的数据：`sg/yt_ahrefs_aeo_course_full_86min/00 "43.8% of all cited pages are listicles"`。我们写对比时不点名同行写负面（红线）：用"选服务商该问的几个问题"这类中立写法（课程没讲：growth-proposal 不负面点名规则）。
- **教育型内容比促销更容易被引**：`free-webinar-aeo-geo-best-practices-what-works-2026/01 "Educational content is the one that's getting mentioned."`（讲的是 LinkedIn 帖子，原话可迁移到自家页，推断）。
- **更新比新写重要**：已有页面先刷新、页面上显示最后更新日期：`free-webinar-aeo-geo-best-practices-what-works-2026/01 "75% of AI cited pages has been updated within the last year"`；`free-webinar-aeo-geo-best-practices-what-works-2026/01 "It's also a signal for AI like, oh, they actually updated."`；改了才写新日期，不为日期而改（课程没讲：Claude 规则（待找课），找课关键词：fake freshness date AI search; content refresh vs republish）。
- **原创数据、专家访谈**：课程把它当三条策略之一，没有真实数据就不写（红线）。有业主愿意接受访谈时，访谈稿可当可信度内容的素材：`design-content-strategy-ai-visibility/32 "Expert positioning campaign"`（页面）。
- 首批 8–12 个选题，成表；每行挂问题编号、选题编号（T）、原话编号（E）或事实编号（F）。

## 7. 渠道内的做法（部分课程）

课程把"让 AI 点名你"分成三招，先后顺序是：先当来源、再被收录、最后替换来源。

1. **当来源（我们自己的页面）**：缺什么页补什么，取第 6 节：`design-content-strategy-ai-visibility/27 "attempt to be the source"`。讲师说这是最可控、最容易下手的一招：同课 `"most controllable, lowest hanging fruit"`。
2. **被收录（第三方榜单和评测）**：AI 已经在引用的列表页和评测站，想办法进去；要给对方好处，先建关系：`design-content-strategy-ai-visibility/27 "Number two is be included."`；同课 `"the relationship game is, is is much more impactful"`。有些评测站收费：`design-content-strategy-ai-visibility/27 "some are pay to play"`，收费一律走 money 硬停，我们不自己下单（红线）。
3. **替换来源（做更好的页面取代现有被引页）**：同课 `"make a better source"`；也可以在行业站、论坛、视频上发有用的内容。

另外的做法（课程说法，各自要看有没有业主资源）：

- **canonical 一套铺开，按三轮**：第 1 轮全站字段（标语、页脚、Organization schema、共用 FAQ 块）；第 2 轮首页、关于、价格页和 AI 访客落地的页；第 3 轮其余：`ai-visibility-measurement/18 "Round 1 is sitewide"`（页面）。档案改得先快后慢，从 AI 最信的站开始，业主自己登录改：`ai-visibility-measurement/18 "You make these edits, because they need your logins."`（页面）；别人家页面的错误要发更正请求：`ai-visibility-measurement/18 "Send the update requests Claude drafts for third-party pages behind wrong answers."`（页面，我们只出草稿，业主发）；不要自己改自家的 Wikipedia 词条：`ai-visibility-measurement/18 "Never edit your own Wikipedia article"`（页面）。
- **提及靠数字公关**：被不同的人和平台提到比只有链接更重要：`free-webinar-aeo-geo-best-practices-what-works-2026/01 "double down on digital PR"`；新闻、播客、视频里被提到都算。这部分归 `borrowed.md`（借势）手册，本方案只写"和借势渠道共用"，不重复。
- **视频**：被很多视频提到，比一条爆款更有效，小创作者也算：`free-webinar-aeo-geo-best-practices-what-works-2026/01 "Being mentioned in lots of different videos is slightly more effective"`。YouTube 自己的内容归 `video.md`。
- **LinkedIn 持续发**：被引的作者多半只是持续在发：`free-webinar-aeo-geo-best-practices-what-works-2026/01 "virality here is not a major factor. Consistency is."`；归 `linkedin.md`。
- **页面结构给 AI 好抽**：定义、对比表、数据、FAQ、摘要：`free-webinar-aeo-geo-best-practices-what-works-2026/01 "Do you have a comparison table?"`。
- 课程之间的冲突（写明选了哪种）：①Google 官方说不需要额外动作，也有人称 GEO 独立，选在 SEO 之上加做（见第 1 节）；②schema：Google 说不必，Bing 文档推荐 JSON-LD，选"加但不当主要手段"（出处 `search.md` 2.g 摘要）；③更新频率口径不一（30 天、季度、半年），选"重要页面至少每季度看一次、一年内至少更新一次"，依据 `free-webinar-aeo-geo-best-practices-what-works-2026/01 "75% of AI cited pages has been updated within the last year"`，季度看一次是推断。

## 8. 节奏（部分课程）

- **90 天分月**（品牌渠道，业主人手少，数量取下限，推断）：课程的框架是第 1 月做基础和快速见效项、第 2 月放大有效的、第 3 月出一件招牌内容并总结：`design-content-strategy-ai-visibility/33 "Month 1 Target: Achieve your 30-day success metric while establishing sustainable rhythms"`（页面）；快速见效项每周做 1–2 个：`design-content-strategy-ai-visibility/33 "focus on 1-2 per week"`（页面）；少做计划、多执行：同课 `"Focus on execution over extensive planning"`。
- 第 1–2 周：设置清单（第 5 节）、canonical 签字、第一批档案改动。第 3–6 周：补缺页、刷新老页。第 7–12 周：第三方收录、更正请求、招牌内容一件。具体周的拆分是按上面两门课拼的，课程没讲：Claude 规则（待找课）。找课关键词：AEO 90 day plan small business; AI visibility roadmap first quarter。
- **重测节奏**：自家页改后 1–2 周、档案页 2–4 周再测：`ai-visibility-measurement/19 "one to two weeks out for your own site, two to four weeks for profiles"`（页面）；刚改完马上测是平的：同课 `"A rerun an hour after a fix will look flat."`（页面）；新模型发布后、改名改价后重跑品牌题：`ai-visibility-measurement/19 "after each new model release"`（页面）。按周测的话，满 3 周再读趋势：`free-webinar-measure-and-improve-ai-visibility/01 "Three weeks, you already start going in your spreadsheets"`。
- 每月：读一次基线、Search Console 生成式 AI 报告、Bing AI 表现、canonical 检查。每季度：换一组问题（题集一季度不改）：`ai-visibility-measurement/07 "Add prompts early, or expect a bumpy trend."`（页面）。
- 每周交给 growth-weekly 出页面草稿（`article_` 开头）和档案文字草稿（`entity_` 开头）；每天的事 GEO 没有，不接 growth-daily-social（课程没讲：growth-weekly、growth-daily-social 现有分工）。

## 9. 投入（部分课程）

- 课程给的是团队规模的数字：策略负责人每周 5–10 小时、内容执行 10–15 小时、分析 2–3 小时：`design-content-strategy-ai-visibility/33 "Strategy owner: 5-10 hours/week"`（页面）。这是给有市场团队的公司的，我们的客户一般没有；按第 10 步资源匹配档估：我们每周 3–5 小时、业主每周 1 小时左右（推断，Claude 规则（待找课），找课关键词：AI search small business hours per week; GEO retainer hours）。
- 单次动作的时长课程有：读两份平台报告每月约 20 分钟：`ai-visibility-measurement/15 "It takes about 20 minutes a month."`（页面）；小站审一遍描述 10–30 分钟：`ai-visibility-measurement/18 "On a small site this takes 10 to 30 minutes."`（页面）；自家档案改一遍"一个下午"：`ai-visibility-measurement/18 "Your own profiles take an afternoon."`（页面）。
- 钱：课程讲的自建追踪每周约 600 次调用要付接口费；我们的基线用免登录平台、不付费，要付费走 money 规则。课程另说平台自带的数据免费、可靠：`free-webinar-measure-and-improve-ai-visibility/01 "I'm a huge advocate of using native tools"`。
- 时间也算成本：`growth-strategy/29 "Time is money, too."`。预算写估计（标依据和把握度，测完换真实花费，见 SKILL.md C11），最终金额由客户定（业主 2026-12-23：预算写估计，替换 2026-12-11"方案不定预算"）。

## 10. 衡量和过线（部分课程）

- **品牌版指标**（按周期读）：
  - 被点名率（按平台分开，每平台一个数，不合成一个分）：`free-webinar-measure-and-improve-ai-visibility/01 "never to blend AI tools into one score"`；看比例、不看名次：同课 `"focus on rates and less on positions"`。
  - 品牌题答得对不对（right / partly / wrong / missing）：取第 14 步 S05。
  - 品牌词搜索（Search Console 品牌词筛选）：`free-webinar-measure-and-improve-ai-visibility/01 "Branded search is the secondary metric"`；原因是 AI 里被点名几乎没有点击，买家会复制名字去搜：同课 `"they will copy your brand name and go search for it"`。
  - AI 来的访问和询价（GA4 AI 渠道）：看收入或询价，不只看访问：`free-webinar-aeo-geo-best-practices-what-works-2026/01 "measure the pipeline and revenue, not just the sessions"`。注意会被低估，有的访问算在 Direct 或 Google 自然搜索里：`ai-visibility-measurement/14 "AI visits that arrive as Direct"`（页面）。
  - 自报来源：表单加开放填写"你是怎么知道我们的"：`b2b-gtm-strategy-get-10m-arr/08 "an open text field in our demo form"`。
- **基线**：开始前记一次（第 14 步 `day0.md`），GA4 的第 0 天快照同理：`brand-strategy/04 "before we do an effort in a specific channel versus after"`。
- **复查节点**：第 3 个月看方向，第 6 个月定去留：`align-sales-marketing-and-leadership-b2b/02 "Brand recall takes three to six months of dedicated effort"`。
- **过线值**：课程没给"多少提及算够"。写法：以基线为底，看"同一批题、同一平台、连续两次复测方向向上"，不写绝对数。课程给的是测量精度：样本少只看方向，70 次提及对 140 条回答才算能汇报：`ai-visibility-measurement/09 "that one you can report"`（页面）。具体过线数字课程没讲：Claude 规则（待找课）。找课关键词：AI visibility KPI benchmark; share of voice AI target。
- **量小时的读法**：每周几个点的变化多半是噪音：`ai-visibility-measurement/09 "A change of a few points from week to week is usually noise."`（页面）；不改动也有约 7 个点的波动，所以前后对比要多问几次取平均（deep 模式）：`ai-visibility-measurement/19 "swings of about seven points with nothing changed"`（页面）。变化 20% 以上才当作是我们带来的：`cro-agency-masterclass/11 "If it's 20% or more, it's probably because because of you"`（课程讲的是 CRO 前后对比，这里借用，推断）。
- 粗算：品牌渠道不做"客户数"粗算；客户版只写"AI 来的访问很小，看询价质量"（课程没讲：Claude 规则（待找课），找课关键词：AI search lead volume estimate small business）。

## 11. 停线和结果处理（部分课程）

课程没给硬阈值，下面的"结果怎么处理"表是 Claude 规则，加了课程里的判断依据：

| 结果 | 处理 | 依据 |
|---|---|---|
| 品牌题仍答错、答案不再引用来源 | 说明在模型训练数据里，等下一个模型发布后重跑，不重复改页面 | `ai-visibility-measurement/19 "it's in the training data"`（页面） |
| 品牌题仍答错、答案引着某个站 | 去那个站发更正请求，或改自家同名页 | `free-webinar-measure-and-improve-ai-visibility/01 "see which website, you know, these LLMs are citing to get this wrong answer"` |
| 提及率方向向上、询价没动 | 看落地页和线索入口（第 14 节），不加码 | `free-webinar-aeo-geo-best-practices-what-works-2026/01 "try to reduce friction as much as possible after click"` |
| 方向向上、询价向上 | 放大有效的：同类页多做、同类站多进 | `design-content-strategy-ai-visibility/33 "Double down on top-performing tactics"`（页面） |
| 连续两个复查期都没动 | 换打法（先换第 7 节的另一招），不直接停 | `experimentation-led-gtm/03 "hit success twice before you declare a win"`（反过来用：同一结果两次才下结论，推断） |
| 第 6 个月仍在基线附近 | 写给业主定去留，建议合并进 SEO 工作（页面共用） | `align-sales-marketing-and-leadership-b2b/02 "Brand recall takes three to six months of dedicated effort"` |

- 品牌渠道边做边调，不因前几个月没询价就停：`brand-strategy/04 "test, learn and adjust your plan along the way"`。砍掉低回报的、留有效的：`design-content-strategy-ai-visibility/33 "Eliminate low-ROI activities"`（页面）。
- 一次测量定不了渠道生死：`growth-strategy/29 "One test doesn't determine whether a channel works for you."`。
- **想法清单**（第一招不灵换哪招）：①补缺页 → ②改档案和第三方更正 → ③被收录 → ④替换来源 → ⑤数据或访谈型内容。把各方面都列进去、测期内都试到（`growth-strategy/28 "you've really tried all the different areas"`）。顺序按第 7 节三招和课程的难易说法排，课程没讲：Claude 规则（待找课），找课关键词：AEO tactic prioritization small business。

## 12. 风险和红线（部分课程）

- profile 红线整节照用：不写客户数、年限、案例、成果；价格只用 profile 允许的说法；联系方式按 `contact_channels`。
- 不用"leading""best"这类 AI 核查不了的词，类目写平白：`ai-visibility-measurement/17 "Keep the category plain"`（页面）。
- **说法要先验证**：AEO 圈很多说法是意见，不是证据；我们写进方案的做法一律有课程出处，没有的标"推断"：`build-your-aeo-research-pipeline/02 "unverified opinion, or contradicts Google's own guidance"`（页面）。
- **不买、不换提及**：要钱的评测站走 money 硬停；互换榜单位置（课程讲过一个互换的例子）我们不做，因为会变成点名同行，也容易被当成不真实的提及（Google 要求别追不真实的提及，出处 `search.md` 2.g 摘要）；课程没讲：Claude 规则（待找课），找课关键词：reciprocal listicle placement risk; AI citation manipulation penalty。
- **不绕平台**：基线只用免登录平台，碰到登录、验证码就停该平台，不绕（CLAUDE.md 第 3 节红线 3）。不批量给 AI 平台灌问题，每题每平台按深浅开关的次数问。
- **事实对账**：页面和档案文字里每个事实对上事实表编号；假设项（带星号）不进页面：`ai-visibility-measurement/17 "Every number, customer name, or award comes from you."`（页面）。
- **不自己改维基类词条**：`ai-visibility-measurement/18 "Never edit your own Wikipedia article"`（页面）。
- **别以为自家排前就会被引**：被引页多数不在 Google 前十，也不要为了 AI 把内容切碎或专门改写（出处 `search.md` 2.c 摘要，课程没讲：只有转述）。
- 改网站、改档案、发更正都由业主或建站方动手，我们不拿发布权限（业主红线 publish 硬停）；第三方只写职务、不写姓名；客户版不点名第三方站。

## 13. 业主要做的事（课程）

每条写每周花多少分钟；要登录的进 owner_queue（login）。

- 签字：canonical 一套由"管公司说法"的人定稿，之后只有这个人改措辞：`ai-visibility-measurement/17 "Get the set signed off by the person who owns your company's words."`（页面）。一次约 30 分钟。
- 自己登录改档案（LinkedIn、Google 商家、目录站），因为要用他们的账号：`ai-visibility-measurement/18 "You make these edits, because they need your logins."`（页面）。一个下午，之后每月 10 分钟看一眼。
- 开数据权限：Search Console、Bing Webmaster Tools 加我们为只读；GA4 同理：`cro-agency-masterclass/08 "You cannot optimize if you don't have access to data."`（页面）。
- 给事实：价格说法、服务范围、改名史、同名易混淆的公司：`ai-visibility-measurement/17 "Every number, customer name, or award comes from you."`（页面）。
- 批准页面上线、批准更正请求的措辞。
- 每周的分钟数课程没讲：Claude 规则（待找课），找课关键词：client time commitment AI visibility retainer; AEO client onboarding responsibilities。

## 14. 线索交接（部分课程）

- 引第 10 步报告"线索交接"一节；本渠道只写入口差别：AI 带来的访问多落在服务页、产品页，不是首页：`free-webinar-aeo-geo-best-practices-what-works-2026/01 "landed directly on the product pages, not the homepages"`；他们已经被 AI 比较过，意图高，所以落地页要少摩擦：同课 `"try to reduce friction as much as possible after click"`（取第 15 步落地页）。
- 买家的"没有就不买"条件放到首页和服务页：`aeo-vs-seo-what-focus-rank-llms-and-ai-search/01 "those deal breakers answered on prominent pages of your website"`。
- 表单加"你是怎么知道我们的"开放填写，GA4 加来源字段（第 5 节）：`b2b-gtm-strategy-get-10m-arr/08 "an open text field in our demo form"`。
- 表单进来几分钟内联系：`experimentation-led-gtm/18 "within like 2 to 5 minutes"`。
- 有人在 AI 里看到名字后会直接搜品牌词再进站，所以品牌词搜索进来的询价也要问来源：`free-webinar-measure-and-improve-ai-visibility/01 "they will copy your brand name and go search for it"`。

## 15. 第一批交付（没有课）

课程没讲：growth-weekly 草稿规则。第一批交付：

- 设置清单（第 5 节表）、robots 和页面可读性检查结果、GA4 和 Search Console 配置清单；
- canonical 一套草稿（取第 14 步 `entity_plan.md`，英文，待业主签字）；
- 实体位改动清单（档案和旧页，每行"现状 → 改成什么 → 谁动手"）；
- 2–3 页缺页的草稿或第 14 步 `citable_pages.md` 里排前面页的改写（`article_` 开头，`>` 英文块 + `中文：` 行 + 依据标签，过 `check_weekly.py`）；
- 1–2 封第三方更正请求草稿（`entity_` 开头，业主发）；
- 复测日历：第一批改动后 1–2 周、2–4 周的重测日期。

找课关键词（第 15 节没有课）：AI visibility first deliverables checklist; AEO quick wins first 30 days。
