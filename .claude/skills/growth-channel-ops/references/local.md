---
handbook: local
channels: [gbp, reviews]
written: 2026-12-13
basis_gbp: [课程, 课程, 课程, 课程, 课程, 课程, 课程, 部分课程, 部分课程, 部分课程, 部分课程, 课程, 部分课程, 课程, 没有课]
basis_reviews: [课程, 课程, 课程, 课程, 课程, 课程, 课程, 部分课程, 部分课程, 部分课程, 部分课程, 课程, 部分课程, 课程, 没有课]
---

# 本地搜索手册：Google 商家资料 + 评论和目录站（一本两章）

内部笔记，不给客户。A 章 = Google 商家资料（channel_id `gbp`），B 章 = 评论和目录站（`reviews`）。两者共用"请评价"流程和名称、地址、电话一致这两件事，所以放一本：B 章只写和 A 章不同的地方，相同的写"同 A 章第 N 节"。小节按 growth-channel-ops 的 15 节骨架排，标题后写依据强弱，front matter 的 `basis_<channel_id>` 按 1–15 节记同样的值。

引语写法同 `tools/quote_check.py`。来源大半搬自 `growth-feasibility/references/search.md` 第 3、4 节，引语已逐条回原文重核（2026-12-13）。BrightLocal、Whitespark 的材料是厂商手册（只有页面文字），数字多是厂商自家调查。

Google 商家资料在可行性量表里是增长渠道，评论和目录站也是增长渠道：第 2、10、11 节用增长版字段（**目标**、**假设**、**测试时长**、**成功标准**、**阶段基准**、**结果怎么处理**、**预算和资源**、**怎么测**、**粗算**）。

## A 章：Google 商家资料（gbp）

### 1. 结论和角色（课程）

- 开头照抄第 10 步该行：三个计分项、总分、结论、资源参考分（顺序同第 10 步报告）、角色。
- 资格先复核：要有当面服务的方式，纯线上不能做：`whitespark/guides/11 "serves customers virtually instead of face-to-face, it is automatically ineligible"`；虚拟办公室、邮箱地址不行：同课 `"Do not attempt to use virtual offices or P.O. boxes"`。
- 和"评论和目录站"共用请评价流程、名称地址电话；两者都在本季或下季时，第 1 节写明共用，下季新增的工时按少算（课程没讲：第 10 步 F08 组合检查的共用规则）。

### 2. 目标和假设（课程）

- 目标写"为什么测这个渠道"：`growth-strategy/28 "Why are you testing this channel?"`。
- 四段式假设：因为（地图包现状、评价数、类目）→ 我们改什么 → 预期谁的什么行为变化（来电、网站点击、预约）→ 用什么衡量：`strategic-research-experimentation/10 "There are four main parts to every hypothesis."`。
- 测试时长 1–3 个月，第 2、3 个月两个节点：`growth-strategy/28 "Are you going to give it one, two, three months?"`。

### 3. 受众和现状（课程）

- 受众：在地图和本地词里找服务的人；从买家所在位置看市场：`whitespark/guides/13 "your customer is the nexus of your market"`。
- 现状逐项记：主类目、附加类目、评价数和评分、近 30 天新评价、网站字段、照片、营业时间。评价速度要看近 30 天：`sg/yt_surfside_local_seo_course_2026/00 "How many new five-star reviews do you have in the last 30 days?"`。
- 同行：同城前三名的类目、评价数、地址位置；地址在地图城市边界外会吃亏：`whitespark/guides/01 "A business address outside Google Maps city borders hurts rankings."`。

### 4. 选点（课程）

选点 = 要进地图包的词、要补的类目、服务区域。每个都要能在第 13 步选题表、第 10 步 `collected_evidence.csv` 或 raw 里找到（plan_check 查）。

- 主类目决定和哪些词相关：`brightlocal/gbp-handbook/11 "Your primary category is visible in the local pack"`；可加附加类目：同课 `"GBP allows for one primary category and up to nine secondary categories to be selected."`。只加真实提供的。
- 本地排名不能花钱买，靠相关性、距离、知名度（Google 官方说法见 `growth-feasibility/references/search.md` 3.a 第 6 条，网页摘要，不作引语）。
- 方案第 4 节列：盯的地图包词 4–8 个（词、现在的名次、采集日期）、要补的类目、服务项清单、服务区域。

### 5. 设置清单（课程）

每条写谁做、事实编号或"待业主给"。业主登录改的列进 owner_queue（login）。

- 描述不超过 750 字符，最重要的放前面：`brightlocal/gbp-handbook/10 "Do not exceed 750 characters in the description field."`、同课 `"should be placed in the first 250 characters"`。
- 服务、营业时间、属性填全；营业中这一点影响排名：`whitespark/local-search-ranking-factors-2026/01 "60 minutes before you close you'll start to drop off"`。营业时间按真实填，不为排名改。
- 照片：门头、内部、团队、活动的实拍；有照片的资料更多人问路：`brightlocal/gbp-handbook/14 "Businesses with photos are more likely to receive requests for driving directions"`。
- 网站链接带来源标记，才分得清商家资料带来的访问：`brightlocal/gbp-handbook/22 "Why should I add UTM tracking to Google Business Profile?"`；来源标记小写：`google-tag-manager-beginners/26 "just make them lower case"`。
- 后台数据权限：`cro-agency-masterclass/08 "You cannot optimize if you don't have access to data."`。

### 6. 内容和信息（课程）

- 商家动态：每周一条，是常见推荐节奏：`whitespark/gbp-guide/15 "We publish them once a week for our SEO Services clients"`。栏目从第 7 步支柱、第 12 步触发词来；每条动态挂原话编号或事实编号。
- 动态的素材：活动、服务说明、常见问题的回答。问答功能已改版（`brightlocal/gbp-handbook/16 "Businesses could wait to be asked a question or write their own FAQs to answer."`，讲的是旧功能），常见问题改写进服务说明和网站，不靠问答区。
- 首批 8–12 条动态选题，格式写"标题一句 + 一张实拍"。

### 7. 渠道内的做法（课程）

- 请评价：交付后尽快问，不拖：`brightlocal/review-handbook/08 "Don't Wait Too Long Before Asking for a Review"`；问具体的问题：同课 `"If you ask for a generic review, you'll get generic responses."`。新资料先尽快拿到 5–10 条：`whitespark/local-search-ranking-factors-2026/01 "5-10 reviews ASAP"`。
- 不只找满意的人要（不筛选）：`brightlocal/review-handbook/24 "Review gating is when a business only encourages happy customers to leave a Google review"`；不送礼换评价、不互评：`brightlocal/review-handbook/25 "A review swap is basically where"`。
- 回复所有评价，好评差评都回：`brightlocal/review-handbook/13 "as likely to use a business that responds to all reviews"`；写法：同课 `"Keep your response professional, personalize your reply, and focus on solutions rather than blame."`。
- 每周查一次资料有没有被改（Google 推送的修改、地图图钉）：`brightlocal/gbp-handbook/15 "maybe check once a week to make sure everything is in order."`。
- 名称和招牌一致，不塞关键词：名称塞词是常见的违规：`brightlocal/gbp-handbook/28 "Google Business Profile (GBP) name spam is one of the most common spam tactics"`。

### 8. 节奏（部分课程）

- 每周：一条动态、回复新评价、查一次资料（第 6、7 节的出处）。
- 90 天分周（第 1 周资格和设置 → 第 2–4 周照片和请评价流程 → 第 5–12 周每周动态和回复）按 `growth-feasibility/references/search.md` 3.c 拼的顺序，课程没讲：Claude 规则（待找课）。找课关键词：Google Business Profile 90 day plan; GBP onboarding timeline。
- 交给 growth-weekly：每周动态和评价回复草稿；不接 growth-daily-social（课程没讲：现有分工）。

### 9. 投入（部分课程）

- 时间也算成本：`growth-strategy/29 "Time is money, too."`。
- 我们每周约 1–2 小时、业主每周约 15 分钟点发布：课程没讲：Claude 规则（待找课）（参照第 10 步资源匹配 7–8 档）。找课关键词：GBP management hours per month。
- 预算写估计（标依据和把握度，测完换真实花费，见 SKILL.md C11），最终金额由客户定；不买评价、不投地图广告（业主 2026-12-23：预算写估计，替换 2026-12-11"方案不定预算"）。

### 10. 衡量和过线（部分课程）

- 后台看来电、网站点击、问路、预约：`brightlocal/gbp-handbook/24 "Profile interactions by action type (calls, messages, bookings, directions, website clicks)"`。
- 主指标一个（自报来源是 Google 或地图的预约 / 询价），次要一两个（地图包名次、新评价数）；开测前写死：`strategic-analytics-framework-ga4/03 "Defining success at the end of the campaign is too late"`。
- 阶段基准写成"第 2 个月到 X，第 3 个月到 Y"：`growth-strategy/29 "after 2 months we expect X, after 3 months Y"`。
- 量小不做显著性检验，看先导指标（来电、点击）：`b2b-experimentation-overlooked-growth-lever/01 "optimize for micro conversions if you don't have enough traffic"`。
- 过线值的数字课程没讲：用第 11 步 `assumed_rates.csv` 粗算，标"估计"（Claude 规则（待找课））。找课关键词：GBP conversion benchmarks; local pack calls benchmark。

### 11. 停线和结果处理（部分课程）

- 高于、达标、低于各做什么；结论写下一步：`advanced-experimentation-masterclass/05 "Are you going to iterate? Are you going to implement"`；两次才算赢：`experimentation-led-gtm/03 "hit success twice before you declare a win"`。
- 测试期不在动态措辞上小修小补：`growth-strategy/28 "Don't get caught in optimization phase"`。
- 先导指标明显不行时不一定停，先退一步做大改再测（`growth-strategy/28 "really take a step back and make major improvements"`），大改后仍明显不行才停：`b2b-experimentation-overlooked-growth-lever/01 "also pull the plug"`。
- 低于目标时先换"统一目录站名称地址电话"这一招再看（课程没讲：Claude 规则（待找课），找课关键词：GBP not ranking next steps; local pack troubleshooting）。

### 12. 风险和红线（课程）

- 被停用的代价大：`brightlocal/gbp-handbook/29 "When a business is suspended from Google, calls can drop by as much as 90%"`。所以不塞关键词、不开多个资料、不用虚拟地址（第 1、7 节出处）。
- 不筛选评价、不换评价（第 7 节出处）；评价回复不写价格、不写个人健康或隐私细节（profile 红线）。
- 发短信请评价要先有同意：`brightlocal/review-handbook/09 "the requirement to obtain users’ express consent to send marketing communications"`。

### 13. 业主要做的事（部分课程）

- 登录一次改类目、服务、网站链接（login 硬停）；开后台只读权限：`cro-agency-masterclass/08 "Use a checklist for scope, access, tools, communication, and reporting."`（页面）。
- 员工在交付后开口请评价；每周点发布动态和回复（publish 硬停）。每周花多少分钟写数字（课程没讲：Claude 规则（待找课），找课关键词：local business owner time GBP）。

### 14. 线索交接（课程）

- 引第 10 步报告"线索交接"一节；本渠道入口是电话、网站表单、商家资料的消息或预约按钮。表单进来几分钟内联系：`experimentation-led-gtm/18 "within like 2 to 5 minutes"`。
- 自报来源开放填写：`b2b-gtm-strategy-get-10m-arr/08 "an open text field in our demo form"`。

### 15. 第一批交付（没有课）

课程没讲：growth-weekly 草稿规则。第一批：设置清单表（第 5 节）、描述草稿（≤750 字符）、首批 4 条动态草稿、请评价话术（当面一句、短信一条）、两条评价回复样稿。文件名 `gbp_` 开头，`>` 英文块 + `中文：` 行 + 依据标签，过 `check_weekly.py`。

## B 章：评论和目录站（reviews）

### 1. 结论和角色（课程）

- 开头照抄第 10 步该行。适用：买家选之前会看评论站或目录站；上门服务也能做，选支持隐藏地址的站：`brightlocal/gbp-handbook/08 "citation sites out there that are a perfect fit for service-area businesses"`。
- 和 A 章共用请评价流程（同 A 章第 1 节）。

### 2. 目标和假设（课程）

同 A 章第 2 节；"我们改什么"换成"在哪几个站补档案、改错、请评价"。

### 3. 受众和现状（课程）

- 低于 4 星多数人不选：`brightlocal/review-handbook/02 "55% of consumers won't use a business with fewer than four stars"`。现状记各站评分、评价数、近 30 天新评价、信息对不对。
- AI 回答引用哪些站也算现状：`whitespark/local-search-ranking-factors-2026/01 "3 of the top 5 AI Search visibility factors are citation factors."`；第 14 步基线里被引用的站直接列进来。

### 4. 选点（课程）

- 站点清单：核心档案 → 通用目录 → 行业目录和评论站。数量没有标准，至少追平同行：`brightlocal/citations-handbook/05 "there's no magic number that you should target"`。
- 看 AI 在本行业常引用哪些站：`whitespark/guides/03 "Audit which sources AI Mode cites for your industry"`。
- 非结构化提及（本地新闻、协会、榜单）也算：`whitespark/guides/04 "any mention of your local business on any online third-party publication"`。
- 方案第 4 节列：站名、现状（有没有档案、信息错在哪、评分）、动作；每个站都要能在第 4 步台账、第 5 步竞品表、第 14 步基线或 raw 里找到。

### 5. 设置清单（课程）

- 名称、地址、电话各站一致：`brightlocal/citations-handbook/03 "Inconsistent NAP Harms Voice Search Visibility"`。重复档案要清理：`brightlocal/citations-handbook/04 "A duplicate business listing occurs when a business has more than one listing"`。
- 用一张表追踪各站状态：`brightlocal/citations-handbook/15 "Having a structured system to track the status of your citations"`。

### 6. 内容和信息（课程）

- 档案描述第一句写清谁、做什么、在哪；同一套事实表编号，各站不各写各的（同 A 章第 5 节描述规则）。
- 请评价问具体问题，让评价写出买家关心的点：`brightlocal/review-handbook/08 "If you ask for a generic review, you'll get generic responses."`。

### 7. 渠道内的做法（课程）

- 请评价、回复、不筛选、不换评价：同 A 章第 7 节。
- 有的站不许商家开口要评价，按各站规则：`whitespark/guides/07 "their stringent policy forbidding business owners from asking for reviews"`（讲 Yelp）。
- 改错：目录站上的错价、旧名、旧网址逐站提交更正，记进追踪表。

### 8. 节奏（部分课程）

- 每月复查一次各站信息和新评价；请评价是每笔交付后的常规动作（课程没讲：Claude 规则（待找课），找课关键词：citation audit frequency; review monitoring cadence）。其余同 A 章第 8 节。

### 9. 投入（部分课程）

同 A 章第 9 节；建档和改错集中在前 4 周，之后每月约 1 小时（课程没讲：Claude 规则（待找课））。

### 10. 衡量和过线（部分课程）

- 指标：各站评分和评价数、近 30 天新评价、信息正确率、AI 回答里这些站出现的次数；主指标用自报来源里提到评论站的询价（同 A 章第 10 节出处）。
- 数字课程没讲：Claude 规则（待找课），用第 11 步比率粗算。

### 11. 停线和结果处理（部分课程）

同 A 章第 11 节；低于目标时先查信息正确率和评价新近度（课程没讲：Claude 规则（待找课））。

### 12. 风险和红线（课程）

- 不买评价、不互评、不筛选（同 A 章第 12 节）；有的站禁止开口要评价（第 7 节出处）。
- 方案里不负面点名目录站或同行；客户版写"其中一个目录站"（课程没讲：growth-proposal 不负面点名规则）。

### 13. 业主要做的事（部分课程）

同 A 章第 13 节；各站认领档案要业主本人注册登录（login 硬停）。

### 14. 线索交接（课程）

同 A 章第 14 节。

### 15. 第一批交付（没有课）

课程没讲：growth-weekly 草稿规则。第一批：站点追踪表、各站统一的描述草稿、改错清单、请评价话术。文件名 `reviews_` 开头，过 `check_weekly.py`。
