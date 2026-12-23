---
handbook: video
channels: [youtube, instagram, tiktok]
written: 2026-12-13
basis_youtube: [课程, 课程, 部分课程, 部分课程, 部分课程, 课程, 课程, 部分课程, 部分课程, 部分课程, 部分课程, 部分课程, 部分课程, 课程, 没有课]
basis_instagram: [部分课程, 课程, 部分课程, 部分课程, 课程, 课程, 课程, 部分课程, 部分课程, 部分课程, 部分课程, 部分课程, 部分课程, 课程, 没有课]
basis_tiktok: [部分课程, 课程, 部分课程, 部分课程, 课程, 课程, 课程, 部分课程, 部分课程, 部分课程, 部分课程, 课程, 部分课程, 部分课程, 没有课]
---

# 视频渠道手册：YouTube + Instagram + TikTok（一本三章）

内部笔记，不给客户。A 章 = YouTube（channel_id `youtube`），B 章 = Instagram（`instagram`），C 章 = TikTok（`tiktok`）。三个渠道在第 10 步的量表里都是品牌渠道，所以第 2、10、11 节用品牌版字段（**目标**、**衡量指标**、**基线**、**复查节点**、**结果怎么处理**、**预算和资源**、**怎么做**），不套增长测试卡；业主点名按增长测时才改用增长版字段（四段式假设、成功标准、阶段基准）。小节按 growth-channel-ops 的 15 节骨架排，标题后写依据强弱，front matter 的 `basis_<channel_id>` 按 1–15 节记同样的值。

**选题和脚本不在这里重写**，一律走 `growth-content-pipeline`：YouTube 长视频走它的搜索型线（C1s 选题、C4b 拆对标、C5 制作包、C7 发后看数据），Instagram Reels 和 TikTok 走爆款线（C1–C3 研究和聚合、C4 综合选题、C4b、C5 按平台分版：TikTok 61–90 秒，Reels 15 秒内）。本手册只补每个平台自己的设置、规则、衡量和红线。

红线：录制是 record 硬停，只写脚本，不拍；发布是 publish 硬停，只到草稿；开账号、登录、认领、验证是 login 硬停，业主本人做。不编公司的规模、年限、客户数、案例；价格只用 profile 允许的说法。

材料说明：
- 这批课程里没有任何一门专讲 B2B 视频，也没有 B2B 视频回报周期的数据（`growth-feasibility/references/video.md` 第 5 节已列缺口）。YouTube 的课程依据来自 Ahrefs 的 AEO 课、Surfside 本地 SEO 课和免费材料（Ahrefs 的 YouTube 文章和视频、YouTube 官方帮助页，厂商自家做法，不是对照实验）；Instagram 来自 Meta Blueprint 的企业课（只有页面文字，平台方建议）；TikTok 来自 TikTok Creator Academy（平台方自己的话，页面和视频转写）。凡"B2B 是否适合"一律标"课程没讲"。
- 剪辑和口播的做法（影视飓风课）在 A 章第 7 节集中写，B、C 章写"同 A 章第 7 节"。
- 引语写法同 `tools/quote_check.py`；"（页面）"= 只有页面文字没有视频文字稿。三个平台的界面和功能会变，设置步骤以业主登录后看到的为准。

## A 章：YouTube（youtube）

### 1. 结论和角色（课程）

- 开头照抄第 10 步该行：三个计分项、总分、结论、资源参考分（顺序同第 10 步报告）、角色（品牌渠道，长期）。品牌和增长各有各的指标：`growth-strategy/26 "Brand and growth have their own KPIs."`。
- 做的前提（来自第 10 步门槛）：买家会搜"怎么做"类问题，做搜索型而不是爆款型：`sg/yt_ahrefs_aeo_course_full_86min/00 "you want to target what I call search hits, rather than viral hits"`；能每月出一条并配一篇文章：`sg/yt_surfside_local_seo_course_2026/00 "publish one YouTube video a month that goes along with our blog article"`。没人出声讲、也没人录屏时选 wait（第 10 步门槛）。
- 为什么值得：YouTube 是 AI 回答里被引用最多的域名之一（Ahrefs 自家数据）：`sg/yt_ahrefs_aeo_course_full_86min/00 "YouTube is the most cited domain in Google's AI overviews"`；被提到比品牌提到更管用：`free-webinar-aeo-geo-best-practices-what-works-2026/01 "what was able to beat brand mentions was actually YouTube mentions"`。本地社区里视频可能是最强的触点：`whitespark/guides/05 "YouTube might be your strongest connector to the local community"`。
- 老实写的缺口：B2B 自然流量的回报周期没有课程依据，唯一的 B2B 数字是讲师自述的付费 YouTube：`experimentation-led-gtm/19 "I'm not an organic YouTube marketer."`。第 1 节要写"不承诺前 90 天有商机"。
- 共用资源：和文章（第 13 步 SEO 简报）互相链接，剪辑和脚本能力和 B、C 章共用；视频原片可上传到 LinkedIn（见 `kb/cards/dm-linkedin/li-post-no-external-link.md`：LinkedIn 帖里不贴 YouTube 链接，视频直接传），第 10 步组合检查看是否同时在做（课程没讲：第 10 步组合检查的共用规则）。

### 2. 目标和假设（课程）

- 品牌版 **目标**：让买家搜"怎么做"类问题时看到我们的视频，让 AI 回答引用到我们的视频；转化只作参考：`growth-strategy/28 "they should be tested in a different way"`。每项策略一个明确指标：`brand-strategy/04 "with every strategy, you need to make sure you have a very clear KPI"`。
- 搜索型的效果是越积越多，不是爆发：`free/yt_ahrefs-youtube-seo-millions-views/00 "consistent views that compound over time"`；搜索型能长期来流量：`sg/yt_ahrefs_aeo_course_full_86min/00 "consistent traffic from both Google and YouTube search month after month"`。
- 业主点名按增长测时：四段式假设（因为 → 试什么 → 谁的什么行为变化 → 怎么衡量）：`strategic-research-experimentation/10 "There are four main parts to every hypothesis."`，测试时长 1–3 个月不够：搜索型要看 30、90 天（见第 10 节）。

### 3. 受众和现状（部分课程）

- 买家在不在 YouTube：课程没有 B2B 买家的 YouTube 行为数据。看实际行为不靠自述：`borrowed-attention-winning-pipeline-zero-click-environment/01 "it's important to look at the reality of where people spend their time"`。做法：用第 4 步台账里买家提到视频或 YouTube 的原话（E 编号），不够再问 5 位现有或潜在客户（`growth-feasibility/references/video.md` 2.3 取证点 C，推断）。
- 结果页现状：搜买家问题，看 Google 前列有没有视频轮播：`free/art_ahrefs-youtube-seo/00 "hope to see a video carousel or dedicated video SERP feature"`；前 3 名视频的格式和频道大小：`free/yt_ahrefs-youtube-seo-rank-videos/00 "look at the size of the channel and their topical authority"`。
- 自家频道现状（订阅数、近 10 条播放）和同行频道（第 5 步）照抄第 10 步采证，写采集日期（课程没讲：第 10 步 `collected_evidence.csv`）。

### 4. 选点（部分课程）

选点 = 要做的搜索词、对标的频道和视频。每个都要能在第 13 步选题表、第 14 步 AI 问题、第 5 步竞品表或 raw 里找到。

- 选题门槛照 `growth-content-pipeline` C1s 的四条（有搜索需求、结果页已有 YouTube 视频、买家会搜、一句话说得出价值）；没有搜索量的题没有搜索流量：`free/art_ahrefs-youtube-seo/00 "If you're not targeting keywords with search volume"`。
- 只找词在 Google 前三名里已有 YouTube 视频的：`sg/yt_ahrefs_aeo_course_full_86min/00 "filter for keyword rankings in the top three"`。小频道别碰前几名全是大频道的词：`free/yt_ahrefs-youtube-seo-rank-videos/00 "it'll be a David and Goliath story"`。
- YouTube 自己不给搜索量：`free/yt_ahrefs-youtube-seo-rank-videos/00 "YouTube doesn't show you any search volume data"`。付费工具（Ahrefs 等）是 money 硬停，本步改用第 13、14 步已有数据，读不到的标"未核"。
- 方案第 4 节列：本季 6–10 个搜索词（词、Google 前三有无视频、前三频道大小、数据来源编号）、3–5 个对标视频、2–3 个要避开的大频道词。完整方案至少 5 个对象。

### 5. 设置清单（部分课程）

每条写谁做、事实编号或"待业主给"。新建或认领频道、验证身份是业主本人做（login 硬停，进 owner_queue）。

- 单条视频的页面设置：标题、描述、标签、封面四项：`free/art_ahrefs-youtube-seo/00 "On-page optimizations for YouTube videos boils down to 4 things"`；描述里放网站链接，网站里嵌视频：`sg/yt_surfside_local_seo_course_2026/00 "we link our website in the YouTube video description"`。
- 字幕：平台会自动生成，但要对照脚本校：`free/art_ahrefs-youtube-seo/00 "YouTube automatically creates a transcription file"`（原文接着讲上传脚本自动对齐）。AI 读的是字幕、标题、描述：`free-webinar-aeo-geo-best-practices-what-works-2026/01 "for AI, it sees transcripts, titles, descriptions, captions, comments"`。
- 看数据权限：给我们 YouTube Studio 的只读或分析权限，没数据没法调：`cro-agency-masterclass/08 "You cannot optimize if you don't have access to data."`。
- 描述里链接带来源标记，写小写：`google-tag-manager-beginners/26 "just make them lower case"`（同 `local.md` A 章第 5 节）。
- 频道名、频道简介、横幅、频道预告片、播放列表怎么设：课程没讲：Claude 规则（待找课）。找课关键词：YouTube channel setup checklist; channel trailer; YouTube channel branding for business。草稿里按"频道名与品牌名一致、简介第一句写谁、做什么、给谁、链接官网"写（推断）。

### 6. 内容和信息（课程）

- 栏目按第 7 步支柱定，选题池和脚本全部从 `growth-content-pipeline` 来，不在这里另起。买家反复问的问题变内容：`content-strategy-demand-generation/17 "What questions are you just sick and tired of answering?"`；本地服务的写法：把客户最常问的 10 个问题做成视频：`sg/yt_surfside_local_seo_course_2026/00 "come up with the 10 biggest questions that customers have"`。
- 视频格式照结果页已排上的那类（教程就做教程，清单就做清单）：`sg/yt_ahrefs_aeo_course_full_86min/00 "match the format to what's already ranking"`。
- 视频要配一篇同题文章，视频嵌进文章（第 13 步简报），一份文字稿同时出文章选题和短视频切点：`content-strategy-demand-generation/05 "Which soundbite would make the best video clip for social media?"`。
- 首批 8–12 个选题成表，每行挂选题编号（T）、原话编号（E）或事实编号（F）；先排 3 个做完（90 天只出 3 条，见第 8 节）。

### 7. 渠道内的做法（课程）

这一节是视频剪辑和口播的共用做法，B、C 章引用。

**搜索型视频的五项检查**（`growth-content-pipeline` C5 的搜索型三项在这里补全）：
- 标题含搜索词原话，创意放封面：`sg/yt_ahrefs_aeo_course_full_86min/00 "your title needs to contain the keyword people are searching for"、"Save the creativity for the thumbnail."`；标题管关键词、封面管点击，两者互补不重复：`free/yt_ahrefs-youtube-seo-millions-views/00 "let the title handle the keyword and let the thumbnail sell the click"`。
- 描述是视频摘要，搜索词放前两行：`sg/yt_ahrefs_aeo_course_full_86min/00 "add your target keyword in the first couple of lines"`；加时间戳章节：同课 `"add timestamps"`；口播里说出搜索词：同课 `"say the keyword in your video"`；格式照已排上的：同课 `"match the format to what's already ranking"`。

**脚本和开头**：
- 教程类视频先写脚本，不临场讲：`free/art_ahrefs-youtube-seo/00 "All of our weekly tutorials are scripted."`；前 10–15 秒决定留不留人：`free/art_ahrefs-youtube-seo/00 "The first 10-15 seconds are critical for your video's success."`；开头三步（对上观众的处境 → 点明问题 → 给出继续看的理由）：`free/art_ahrefs-youtube-seo/00 "3 key components called the RIP formula"`。
- 国内课的说法：开头的头十几秒要有设计、按时钟理论排节奏、结尾快：`MS/14 "不要小看这开头的短短的十几秒钟"、"叫做时钟理论"、"所以一定要很快速的结束视频"`。
- 口播用词要浅：`free/yt_bryanng-youtube-scriptwriting-course/00 "below a fifth grade reading level"`。

**录和剪**（只写给业主或出声的人的要求，我们不拍）：
- 收音优先，前期解决：`MS/03 "最好接一个简单的麦克风"、"都比后期费劲去降噪要强得多"`；先剪气口和重复：`MS/03 "我们得知道什么是好的气口"`；加文字包装：`MS/11 "在剪辑中添加这些文字包装"`；封面和导出：`MS/06 "看看最显眼的部分就是封面的选择"`。
- 只有屏幕录制和口播，容易闷：`free/art_ahrefs-youtube-seo/00 "Screencasts alone are boring."`，所以加跳切、文字、示意图、重点圈出（同文章第 3 步 d 条）。
- 小团队用 AI 剪辑时仍要人把关：`MS/03 "AI识别出来的内容不一定是完美的"`。
- 屏幕录制的光标、分辨率、不露脸配音：课程没讲：Claude 规则（待找课）。找课关键词：screen recording tutorial video best practices; faceless YouTube channel; voiceover recording setup。

**时长**：YouTube 长视频时长照 C4b 对标中位数（`target_words`）；时长跟内容走：`free/yt_youtube-creators-video-length/00 "时长应该与内容相呼应"`（平台官方说法，不凑长度）。长视频另切 Shorts：平台上限是 3 分钟：`free/doc_youtube-shorts-length/00 "You can now create YouTube Shorts up to three minutes in length."`，超过 1 分钟又有版权声明的会被屏蔽，所以超 1 分钟的版本不用商用音乐：同课 `"Any Short that is over one minute in duration with an active copyright claim"`。Shorts 的 61–90 秒沿用 `growth-content-pipeline` C5 的设定（课程没讲：Claude 规则（待找课）；找课关键词：Shorts optimal length; short-form video duration）。

**发布后**：
- 头 24–48 小时是关键：`free/art_ahrefs-youtube-seo/00 "The first 24-48 hours from publishing can make or break your video."`；第一周回复所有新评论：`free/art_ahrefs-youtube-seo/00 "try and respond to all new comments that people leave"`；对现有订阅者和客户推：`free/art_ahrefs-youtube-seo/00 "In the first 48-hours, send your subscribers an email telling them about your new video."`。
- 卡片放在想让人深入的子话题处、结束画面放订阅和下一条：`free/art_ahrefs-youtube-seo/00 "add relevant cards where a user may want to learn more about a subtopic"`。
- 邮件和推送是业主发（publish 硬停），我们只写草稿。

**课程之间不一致，已选边**：
- 发布频率：Ahrefs 自家每周一条（`free/art_ahrefs-youtube-seo/00 "we publish one video per week"`，有专职剪辑），Surfside 本地课每月一条配文章。选每月一条（业主 2026-12-12 定"以课程为主"，见 `growth-feasibility/references/channel_conditions.md` 第 7 节）。
- 爆款还是搜索：短视频平台课程教爆款套路，YouTube 课程教搜索型。YouTube 长视频只走搜索型线，不追爆款：`free-webinar-aeo-geo-best-practices-what-works-2026/01 "it doesn't matter if you are in a viral video or not"`（讲 AI 引用，不看爆没爆）。

### 8. 节奏（部分课程）

- 频率：每月一条长视频 + 一篇配套文章（第 1 节出处）；90 天出 3 条。能稳定产出比勤更重要：`tiktok/how-to-increase-engagement-on-tiktok/04 "Think recognizable and sustainable, not simply frequent."`（页面，TikTok 说法，借作"可持续"参考）。
- 90 天分周（第 1–2 周选 3 个题、查结果页和对标；第 3–4 周写第 1 条脚本、业主录制、第 1 条发布；第 5–8 周第 2 条；第 9–13 周第 3 条，其中一条切 1–2 个 Shorts）。这个排法是我按"每月一条"拼的：课程没讲：Claude 规则（待找课）。找课关键词：YouTube 90 day launch plan; B2B video content calendar。
- 批量写好、存草稿：`meta/meta-business-suite/01 "create posts and stories in batches and save them as drafts"`（页面）。
- 发布时间看自己观众什么时候在看，不套通用时段：`free/art_ahrefs-youtube-seo/00 "The best time is when your target audience is watching videos."`。
- 交给 growth-weekly：每周的视频脚本草稿（W06）；评论回复草稿；不接 growth-daily-social（课程没讲：现有分工）。

### 9. 投入（部分课程）

- 时间也算成本：`growth-strategy/29 "Time is money, too."`。
- 每条视频要几小时、要什么设备：课程没讲：Claude 规则（待找课）。找课关键词：hours per YouTube video production; small team video production cost。做法：前两条计时，作为之后的实测（`growth-feasibility/references/video.md` 2.4 取证点 D，推断）。我们每周约 1–2 小时（选题、脚本、字幕、文章），业主每条录制和审稿约 2–3 小时（推断）。
- 预算写估计（标依据和把握度，测完换真实花费，见 SKILL.md C11），最终金额由客户定；不买频道推广，YouTube 广告在 `paid.md`，需要时另评（业主 2026-12-23：预算写估计，替换 2026-12-11"方案不定预算"）。

### 10. 衡量和过线（部分课程）

品牌版字段：**衡量指标**、**基线**、**复查节点**。怎么记引第 10 步报告"衡量方案"一节，只写本渠道的差别。
- 看哪里：后台 Reach 里有流量来源和搜索词报表：`free/doc_youtube-analytics-reach/00 "what terms viewers searched when they found your content"`；留存曲线：`free/art_ahrefs-youtube-seo/00 "This graph captures all views for every second watched in the video."`；某个搜索词带来的平均观看时长和视频整体比：同文章第 7 步（页面）。
- 指标（推断，按品牌渠道的口径）：YouTube 搜索来源的播放逐月累计、曝光点击率、平均观看时长、被 AI 回答引用的次数（第 14 步复测）、自报来源提到视频或 YouTube 的询价、销售通话里"看过你们的视频"的次数（`growth-feasibility/references/video.md` 4.3，推断）。
- **基线**：开拍前记一次（订阅数、近 30 天 YouTube 搜索播放、AI 基线里是否被引用）。品牌指标：`growth-strategy/26 "looking at more awareness and engagement KPIs"`、同课 `"such as brand searches over time"`；替代指标：`borrowed-attention-winning-pipeline-zero-click-environment/01 "track proxies such as direct traffic branded search number of mentions"`。
- **复查节点**：每条视频发后第 3、14 天看开头掉在哪（`growth-content-pipeline` C7）；搜索型另看第 30、90 天的累计（同 C7，第 30、90 天两个点课程没讲：Claude 规则（待找课））；第 3 个月看方向、第 6 个月定去留：`align-sales-marketing-and-leadership-b2b/02 "Brand recall takes three to six months of dedicated effort"`；做前做后对比：`brand-strategy/04 "before we do an effort in a specific channel versus after"`。
- 过线值的数字：课程没讲（B2B 视频没有数据）：Claude 规则（待找课），找课关键词：YouTube B2B benchmarks watch time; video marketing KPIs for lead generation。方案里只写"第 3 个月搜索来源有播放且在涨、第 6 个月至少一个自报来源"这类方向，标"估计"。
- 量小不做显著性检验，看先导指标、业主反馈、前后对比互证：`b2b-experimentation-overlooked-growth-lever/01 "optimize for micro conversions if you don't have enough traffic"`。

### 11. 停线和结果处理（部分课程）

- **结果怎么处理**写成表：高于、达标、低于各做什么；结论写下一步：`advanced-experimentation-masterclass/05 "Are you going to iterate? Are you going to implement"`。品牌渠道边做边调，不因前几个月没询价就停：`brand-strategy/04 "test, learn and adjust your plan along the way"`；敢试更大胆的想法：`growth-strategy/26 "we'll be scared to do these bigger and riskier ideas"`。
- 低于目标先查：题有没有搜索量（`free/art_ahrefs-youtube-seo/00 "If you're not targeting keywords with search volume"`）、开头有没有掉人（`free/art_ahrefs-youtube-seo/00 "You can also look for strong drop-off points."`）、点击率低先换封面不换标题（标题管关键词，第 7 节出处；"先换封面"是推断）。
- 停线：连续 3 条做不出时间（节奏撑不住）、或第 6 个月没有任何先导指标，停并改写成"只保留文章内嵌视频"（课程没讲：Claude 规则（待找课），找课关键词：when to stop a video channel; content channel sunset criteria）。
- 一次不定生死：`growth-strategy/29 "One test doesn't determine whether a channel works for you."`。

### 12. 风险和红线（部分课程）

- 看平台规则：`whitespark/guides/05 "Read YouTube’s community guidelines to understand the types of content that are allowable"`。版权：超 1 分钟的 Shorts 有版权声明会被屏蔽（第 7 节出处）；对标视频的句子自己写，和原片连续 8 个英文词相同算抄（`growth-content-pipeline` C5，`pack_check --src`）。
- 不编规模、年限、客户数、案例；第一人称经历不套到公司或代言人身上；价格只用 profile 允许的说法（profile 红线）。出声的人按 profile `spokesperson`。
- 不露脸的做法：用示意页和屏幕录制，不用生成的人像冒充真人（课程没讲：Claude 规则（待找课），找课关键词：YouTube altered synthetic content disclosure; AI avatar video policy）。
- 评论区不报价、不谈具体项目细节，引到表单（profile 价格红线）；不负面点名同行和第三方（课程没讲：growth-proposal 不负面点名规则）。

### 13. 业主要做的事（部分课程）

- 开或认领品牌频道、给我们分析权限（login 硬停）；出声讲解和录制（record 硬停，我们只给脚本和拍摄清单）；批准脚本里的事实；点发布、发邮件（publish 硬停）：`cro-agency-masterclass/08 "Use a checklist for scope, access, tools, communication, and reporting."`（页面）。
- 每周几分钟：课程没讲：Claude 规则（待找课），找课关键词：client time commitment agency retainer; subject matter expert recording time。

### 14. 线索交接（课程）

- 引第 10 步报告"线索交接"一节；本渠道入口是视频描述里的网站链接和置顶评论里的链接，落到第 15 步指定的页面（`landing_spec.md`）。
- 评论里有人问价或问项目：几分钟到半天内由谁回、怎么引到表单：`experimentation-led-gtm/18 "within like 2 to 5 minutes"`（表单进来的跟进时限，评论的时限放宽，推断）；两三个筛选问题：`experimentation-led-gtm/18 "What are the 2 or 3 questions I could ask"`。
- 自报来源开放填写，选项里写上"YouTube 视频"：`b2b-gtm-strategy-get-10m-arr/08 "an open text field in our demo form"`。

### 15. 第一批交付（没有课）

课程没讲：growth-weekly 草稿规则 + `growth-content-pipeline` C5。第一批：设置清单表（第 5 节）、频道简介和描述模板草稿（前两行带搜索词、时间戳占位）、第 1 条搜索型视频的制作包（内部版 + 团队版脚本、拍摄清单、剪辑要点，由选题流水线出，我们不录）、3 个标题和 3 个封面文字备选、置顶评论、配套文章简报（第 13 步）。文件名 `yt_` 开头，`>` 英文块 + `中文：` 行 + 依据标签，过 `check_weekly.py`。（`yt_` 前缀要让 `plan_check.py` 认，待主会话确认。）

## B 章：Instagram（instagram）

材料全部是 Meta 的企业课（页面文字，平台方建议）和 Whitespark 的本地社媒指南。课程讲的主要是消费品、本地商家，B2B 或专业服务适不适合课程没讲。

### 1. 结论和角色（部分课程）

- 开头照抄第 10 步该行（品牌渠道，中期）。做的前提：每周至少 3 次的节奏能长期维持：`meta/instagram-organic/03 "Post at least 3 times a week to maintain an active online presence."`；节奏要自己维持得住：`meta/instagram-organic/01 "Set a schedule you can maintain."`。
- 当地买家不在 Instagram 时选别的平台：`whitespark/guides/05 "Instagram just isn’t the best fit"`；用消费者数据看，用 Instagram 找推荐的本地商家的占四成多：`whitespark/guides/05 "43% are using Instagram."`（C 端消费者数据，不等于 B2B 买家）。
- B2B 或专业服务适不适合：课程没讲：待找课（同 `channel_conditions.md` 第 8 节）。找课关键词：Instagram B2B services; Instagram for professional services; Instagram ROI local business。第 1 节写"适合 C 端或本地，B2B 的证据靠第 4 步原话"。
- 共用资源：Reels 的脚本和剪辑和 TikTok、YouTube Shorts 共用，同一条短视频改版发多个平台（见 C 章第 7 节）。

### 2. 目标和假设（课程）

- 品牌版 **目标**：写一个主目标加一个辅助目标：`meta/instagram-organic/01 "Start your plan with one primary goal and one supporting goal."`；目标类型有提高知名度、促成销售、获取线索三类：同课 `"Increase awareness"、"Encourage sales"、"Generate leads"`。
- 内容策略要写下来：谁看、讲什么、什么格式、多久发一次、怎么复查（同课"五个问题"）。品牌渠道另测：`growth-strategy/28 "they should be tested in a different way"`。

### 3. 受众和现状（部分课程）

- 受众：写他们关心什么、遇到什么困难、什么促使购买：`meta/instagram-organic/01 "what they struggle with and what motivates them to purchase"`；用第 4 步原话编号落实，不靠想象。
- 现状：用专业仪表盘看，覆盖的账号里粉丝和非粉丝各占多少：`meta/instagram-organic/09 "Followers and non-followers"`（页面）；自家账号发帖数、互动、近 30 天变化照抄第 10 步采证。
- 同行：同行账号的发帖频率和互动（第 5 步）。

### 4. 选点（部分课程）

选点 = 内容主题、话题标签、要互动的账号、位置标签，每个能在第 4 步台账、第 5 步竞品表或 raw 里找到。

- 3–5 个内容主题：`meta/instagram-organic/01 "Pick 3–5 themes you can post about often."`。
- 话题标签：每帖用 3–5 个相关的，混用大词和具体词：`meta/instagram-organic/03 "it’s a best practice to use 3-5 relevant hashtags for each post"`；本地商家加位置标签：`meta/instagram-organic/02 "Location tags to help people discover your business locally."`。
- 同行业或本地的商家、社区带头人、创作者：`meta/instagram-organic/03 "Look for other businesses, community leaders and creators in your industry or local area."`。我们只列名单，不替业主关注、点赞、评论（CLAUDE.md 第 3 节红线 3、4）；业主自己互动。
- 方案第 4 节列：内容主题 3–5 个、话题标签 8–12 个（词、含义、用在哪类帖）、互动账号 5–10 个（公开页）、位置标签。

### 5. 设置清单（课程）

每条写谁做、事实编号或"待业主给"；开账号、切专业账号是业主本人做（login 硬停）。

- 切成专业（企业）账号免费：`meta/instagram-organic/08 "Business accounts on Instagram are free to use."`；头像、网站链接、简介、类别、联系方式和行动按钮：`meta/instagram-organic/08 "Add contact details and an action button"`。
- 简介不超过 150 字符：`meta/instagram-organic/08 "Bios can’t exceed 150 characters, so keep it short and useful."`；简介写做什么、营业时间。
- 私信收件箱分三栏、能设快捷回复：`meta/instagram-organic/08 "Organize your messages and use quick responses"`。
- 帖子的说明文字里的网址点不开，要把链接放简介或用故事链接贴纸：`meta/instagram-organic/02 "You can't add clickable links directly in captions."`。
- 谁有什么权限，给够不给多：`meta/meta-business-suite/01 "Ensure people have the appropriate permissions to perform their tasks."`（页面）。链接加来源标记小写（同 A 章第 5 节）。

### 6. 内容和信息（课程）

- 把第 7 步支柱落成 3–5 个栏目；每个栏目有固定格式，便于做成系列。课程给的四类例子：教育、灵感、社会证明、幕后：`meta/instagram-organic/01 "Education: Tips, plant care guides, common mistakes, simple checklists"`（零售例子，B2B 换成流程说明、常见错误清单、行业知识，换用是推断）。社会证明只用真实的、业主给的（不编案例）。
- 格式选择：常青的教育内容用图文帖：`meta/instagram-organic/01 "Use posts for evergreen educational content that people can return to later"`；Reels 能触达还没关注你的人：`meta/instagram-organic/01 "Reels can reach people who don't follow you yet"`；故事（Stories）放快速更新。
- 重要信息放开头：`meta/instagram-organic/01 "Place important announcements and messages at the beginning so people can get context quickly."`；说明文字不超过 125 字符就不被折叠：`meta/instagram-organic/02 "Limit your captions to 125 characters or less"`。
- 首批 8–12 条选题成表，每行挂 T、E、F 编号；Reels 选题从 `growth-content-pipeline` 爆款线取。

### 7. 渠道内的做法（课程）

- Reels 的做法（短视频分版照 `growth-content-pipeline` C5：15 秒内）：logo 前 3 秒出、主信息放开头、控制在 15 秒：`meta/instagram-organic/02 "Introduce your logo within the first 3 seconds"、"Share the main message or benefit at the beginning."、"Limit the video to 15 seconds."`；静音也能看懂：`meta/instagram-organic/02 "Create a video that people can watch and understand without any sound"`；竖屏：`meta/instagram-organic/02 "Shoot your video vertically"`。
- 一条 Reels 的素材类型：行业知识、技巧、幕后：`meta/instagram-organic/04 "Share industry knowledge or product tips"`（页面）、同课 `"Go behind the scenes with your brand"`；故事结构（问题 → 过程 → 结果）：`meta/instagram-organic/01 "Build a narrative structure that helps people connect your products or services to real needs."`。
- 互动：回复评论和消息，把常用答案存成快捷回复：`meta/instagram-organic/01 "Save common answers so you can reply faster."`；用私信做个性化支持：`meta/instagram-organic/03 "Use direct messages for private chats and personalized support"`。
- 剪辑、字幕、封面、配音同 A 章第 7 节（影视飓风课、TikTok 课）；竖屏安全区：`meta/video-tutorials/05 "build your ad creative within the safe zones"`（视频转写，讲广告素材）。
- **课程之间不一致**：Reels 长度，同一套课里一处说"Reels 是最长 30 秒"（`meta/instagram-organic/01 "Reels are short videos up to 30 seconds long"`），另一处建议品牌 Reels 限 15 秒（上面）。选 15 秒内：15 秒那条讲的是"让品牌好认"，更对我们的目的；30 秒是平台上限，不是建议。
- 送礼活动、挑战赛（`meta/instagram-organic/03 "Hosting a challenge or giveaway can motivate people to follow your account"`）：课程鼓励，我们不放进方案：涉及业主发布规则和奖品，也没有课程讲合规（课程没讲：Claude 规则（待找课），找课关键词：Instagram giveaway rules business; contest promotion guidelines）。

### 8. 节奏（部分课程）

- 每周至少 3 次（第 1 节出处）；课程的例子节奏是 Feed 每周 2 次、故事每周 3 天、Reels 每周 1 次，每周留 20 分钟看数据：`meta/instagram-organic/01 "Block 20 minutes each week to check results"`。
- 批量做：先按主题攒点子、一次录多条：`meta/instagram-organic/01 "Record multiple clips in one session."`。
- 什么时候发：看自己粉丝最活跃的时段：`meta/instagram-organic/02 "Post during those peak hours for better visibility."`。
- 90 天分周表和每周条数：每周 3 条的人手要业主确认（第 10 步 F08 资源匹配是业主事实）；做不到 3 条的，第 1 节标 wait。其余课程没讲：Claude 规则（待找课），找课关键词：Instagram 90 day plan business; Instagram posting schedule small team。
- 交给 growth-weekly：每周的 Reels 脚本和说明文字草稿；不接 growth-daily-social。

### 9. 投入（部分课程）

- 时间也算成本：`growth-strategy/29 "Time is money, too."`。课程只给了复查的 20 分钟；发帖和做素材要几小时：课程没讲：Claude 规则（待找课）。找课关键词：Instagram management hours per week; small business social media time budget。
- 我们每周约 1–2 小时（脚本、说明文字、标签），业主每周约 1 小时（拍素材、点发布，推断）。预算写估计（标依据和把握度，测完换真实花费，见 SKILL.md C11），最终金额由客户定；平台有帖子加推功能，要不要用由客户定，不进方案（业主 2026-12-11）。

### 10. 衡量和过线（部分课程）

- 看什么：触达和播放看知名度，评论、收藏、分享、回复看兴趣，主页访问、网站点击、私信看意向：`meta/instagram-organic/01 "Reach and views to understand awareness"、"Comments, saves, shares and replies to understand interest"、"Profile visits, website taps or direct messages to understand intent"`。
- 触达分粉丝和非粉丝：非粉丝占比说明内容有没有触达新人（第 3 节出处）。后台能选 7、14 天、一个月或最长 90 天：`meta/instagram-organic/09 "a custom range up to 90 days"`（页面）。
- **基线**：开始前记一次粉丝数、近 30 天触达和主页访问。**复查节点**：每周 20 分钟看；第 3 个月看方向、第 6 个月定去留（同 A 章第 10 节出处）。每帖单独看：`meta/instagram-organic/03 "Tap View insights under any reel or post on your profile"`（页面）。
- 过线值的数字课程没讲：Claude 规则（待找课）。找课关键词：Instagram engagement rate benchmark B2B; Instagram reach benchmarks。只写方向，标"估计"。

### 11. 停线和结果处理（部分课程）

- 每周看结果、调下周计划：`meta/instagram-organic/01 "Check results weekly and update your plan to produce more high-performing content."`；每次只改一项，多条后才下结论（同 C 章第 11 节，TikTok 课的做法，借用）。
- 停线：节奏撑不住就停，不硬撑（第 1 节出处：能长期维持才做）；第 6 个月主页访问和私信都没有就停（课程没讲：Claude 规则（待找课），找课关键词：when to stop Instagram marketing; social channel exit criteria）。
- 一次不定生死：`growth-strategy/29 "One test doesn't determine whether a channel works for you."`。

### 12. 风险和红线（部分课程）

- 不冒充身份、不点名个人：`meta/facebook-pages-groups/03 "You can’t use Facebook to misrepresent who you are or what you’re doing."`（Meta 的 Facebook 页面规则，Instagram 受 Meta 社区规范管：`whitespark/guides/05` 说 Meta 的社区规范管 Instagram，页面文字）。
- 标记别人的账号会通知对方（`meta/instagram-organic/03 "Tag and mention other accounts"` 的另一面）：方案里不标注第三方个人，客户版只写职务（growth-proposal 规则）。
- 真实素材：照片和视频用业主实拍；不编案例和数字；价格只用 profile 允许的说法。

### 13. 业主要做的事（部分课程）

- 开账号、切专业账号（login）；拍素材、出镜（record，我们只给脚本）；批准内容；点发布、回私信（publish）。每周花多少分钟：课程没讲：Claude 规则（待找课），找课关键词：local business owner time social media; client approval workflow social media agency。

### 14. 线索交接（课程）

- 引第 10 步报告"线索交接"一节；本渠道入口是简介的联系方式和行动按钮、简介链接、私信：`meta/instagram-organic/08 "Add contact details and an action button"`。
- 私信几分钟内由谁回，用快捷回复先答常见问题：`experimentation-led-gtm/18 "within like 2 to 5 minutes"`；自报来源开放填写：`b2b-gtm-strategy-get-10m-arr/08 "an open text field in our demo form"`。

### 15. 第一批交付（没有课）

课程没讲：growth-weekly 草稿规则。第一批：设置清单表、简介草稿（≤150 字符）、话题标签清单、4 条图文帖说明文字草稿（≤125 字符开头）、3 条 Reels 的 15 秒脚本（由选题流水线出，我们不录）、私信快捷回复草稿。文件名 `ig_` 开头，过 `check_weekly.py`（前缀要让 `plan_check.py` 认，待主会话确认）。

## C 章：TikTok（tiktok）

材料是 TikTok Creator Academy（平台方自己的话），讲的主要是创作者和消费者内容；B2B 买家在不在 TikTok、专业服务适不适合，课程没讲。

### 1. 结论和角色（部分课程）

- 开头照抄第 10 步该行（品牌渠道，中期，新兴）。门槛：先有内容定位：`tiktok/how-to-increase-engagement-on-tiktok/04 "I create [content] for [audience] who want [value]."`；买家在平台上才做（第 10 步门槛）。
- 企业号适合做品牌、服务和机构：`tiktok/getting-started-on-tiktok/06 "with your brand, retail shop, organization, or services"`（平台方说法）；创作者奖励计划只给个人号，企业号拿不到：`tiktok/getting-started-on-tiktok/06 "Exclusively for Personal Account holders"`，所以方案不指望奖励收入。
- 倾向（不是门槛）：刷 TikTok 的人没带着找服务的目的：`content-strategy-demand-generation/11 "nobody goes to TikTok with a plan"`。
- 哪类买家不在 TikTok：课程没讲：待找课（同 `channel_conditions.md` 第 9 节）。找课关键词：TikTok B2B; TikTok audience demographics business; TikTok for lead generation。
- 不能以为本地买家都在：`whitespark/guides/05 "Both TikTok and YouTube come in at about 34%."`（C 端消费者找本地商家的比例）；也别因行业刻板印象排除，先看买家真实去哪：`whitespark/guides/05` 同文"不要靠行业印象选平台"的段落（见该文 Social 选择一节，页面，不作引语）。

### 2. 目标和假设（课程）

- 品牌版 **目标**：让谁在刷短视频时认识我们、记住什么。先定位：`tiktok/how-to-increase-engagement-on-tiktok/04 "I create [content] for [audience] who want [value]."`；品牌渠道另测：`growth-strategy/28 "they should be tested in a different way"`。
- 视频要先写一句话价值：`tiktok/how-to-increase-engagement-on-tiktok/04 "Before filming, describe your video's value in one sentence."`（页面）；写不出就改选题（同 `growth-content-pipeline` C4 一关）。

### 3. 受众和现状（部分课程）

- 买家在平台上的证据：korey-topics 采集里买家自述身份的账号和评论（`growth-content-pipeline` C1，TikTok 只读列表）、第 4 步原话里提到 TikTok 的编号；没有就写"证据弱"。
- 企业号后台有受众人群数据、触达和转化数据：`tiktok/getting-started-on-tiktok/06 "Audience demographic insights"`（页面）；开号前读不到，写"开号后第 2 周补"。
- 自家账号、同行账号的发帖和互动照抄第 10 步采证；同行里有没有可借的套路走 `growth-content-pipeline` C3。

### 4. 选点（部分课程）

选点 = 搜索词、对标账号、系列形式。每个要能在第 4 步台账、korey-topics 采集或 raw 里找到。

- 搜索词：平台有搜索分析，能看搜索量大但好视频少的题：`tiktok/how-to-use-our-tools/11 "discover topics that have lots of searches"`（用该工具要开号并登录，进 owner_queue；开号前用第 13 步的词）。
- 对标账号 3–5 个，来自 `growth-content-pipeline` C1 的爆款研究（买家在看的）。
- 系列形式 2–3 个：解决问题、破除误解、一步步教、回复评论（见第 6 节）。方案第 4 节列：搜索词 5–8 个、对标账号 3–5 个、系列 2–3 个、话题（内容 + 受众 + 价值各一句）。

### 5. 设置清单（课程）

每条写谁做；开号、注册企业身份验证是业主本人做（login 硬停）。

- 切企业号：`tiktok/getting-started-on-tiktok/06 "Switch to Business Account"`；用企业注册信息验证：`tiktok/getting-started-on-tiktok/06 "sign up with a Business Registration to verify that this business is all yours"`；之后能放主页链接和企业类别。
- 联系方式属性（邮箱、电话、地址）、商家主页、自动私信（欢迎语、关键词回复、推荐问题）：`tiktok/getting-started-on-tiktok/06 "Welcome messages, keyword auto-replies, and suggested questions"`；企业号能用商用音乐库：`tiktok/getting-started-on-tiktok/06 "Commercial Music Library"`（页面标题，库里没有版权麻烦）。
- 资料：昵称和简介最重要，先写：`tiktok/how-to-use-our-tools/10 "Your nickname and bio are the most important, so start there."`；置顶最好的视频：`tiktok/how-to-use-our-tools/10 "Pin your top-performing videos to the top of your page."`。
- 线索表单（平台能在主页、视频、直播里收集线索）：`tiktok/getting-started-on-tiktok/06 "Lead Generation feature lets you collect leads right from your profile"`。要不要开由业主定：收集个人信息涉及隐私和同意（课程没讲：Claude 规则（待找课），找课关键词：TikTok lead generation form privacy consent）。

### 6. 内容和信息（课程）

- 专业内容必须有演示或讲清过程，不能只是产品评测、观点或纯广告：`tiktok/how-to-increase-engagement-on-tiktok/06 "must feature a demonstration or explain a process"`。适合的格式：解决问题、破除误解、分享窍门、回复评论、一步步教（同课格式列表，页面）。
- 先给结果再教步骤：`tiktok/how-to-increase-engagement-on-tiktok/06 "Start with the reveal"`。
- 评论和问题变成下一条视频：`tiktok/how-to-increase-engagement-on-tiktok/04 "Turn a comment or question into your next video."`；做成系列便于持续：同课 `"Repeatable formats can make this easier."`。
- 选题池从 `growth-content-pipeline` 爆款线取（多条重复出现的套路优先，买家在看的优先）；首批 8–12 条挂 T、E、F 编号。

### 7. 渠道内的做法（课程）

- 开头三秒要有钩子：`tiktok/create-better-videos/09 "include a hook in the first three seconds."`（视频转写，讲访谈和播客类）；开头告诉人能得到什么，说到做到：`tiktok/how-to-increase-engagement-on-tiktok/04 "make sure the rest of the video delivers on it."`（页面）。
- 发布前五项检查：画面、声音、取景（关键内容避开平台图标）、字幕、节奏（同课第 3 步，页面）：`tiktok/how-to-increase-engagement-on-tiktok/04 "Keep key details and text clear of TikTok's on-screen icons."`；字幕要准，因为有人静音看：`tiktok/how-to-increase-engagement-on-tiktok/04 "Captions: do they accurately convey your speech for someone watching without sound?"`。
- 让搜索找到：脚本、字幕、说明文字里用相关关键词；堆无关的热门词会掉搜索表现：`tiktok/how-to-use-our-tools/11 "Use relevant keywords in your scripts, subtitles, and captions"`、同课 `"Adding irrelevant text can actually negatively affect your search performance"`。
- 原创：你自己是内容的主角，出镜或配音；不要只给别人的视频加字幕、不要无创意地拼接：`tiktok/follow-community-guidelines/02 "You should be the star of your content."`、同课 `"Only adding basic text summaries or subtitles to someone else's content."`。账号检查工具能提醒原创问题（同课，视频转写）。
- 长视频改短：1–5 分钟的取一个抓人的片段当开头预告，加屏幕文字：`tiktok/how-to-increase-engagement-on-tiktok/07 "Choose a moment from your content that will grab your audience."`；超过 10 分钟的拆成多条一分钟以上：同课 `"divide it into several shorter 1 minute+ videos"`。
- 时长按平台：TikTok 版 61–90 秒（`growth-content-pipeline` C5）：`tiktok/create-better-videos/09 "keep your videos at just over one minute"`（讲访谈、播客类）、`tiktok/how-to-monetize-on-tiktok/01 "watch time of 1 minute+ content has been 5x higher than short videos"`（TikTok 自己的数据）。
- **课程之间不一致**：长短之争。TikTok 官方课推一分钟以上；Buffer 的数据研究说视频越长播放越多，短视频完播率更高：`free/art_buffer-best-tiktok-video-length/00 "users are more likely to watch entire videos if they are shorter"`（厂商自家数据）；Meta 课推 15 秒。选 61–90 秒（TikTok 官方课，且和 Shorts 共用一版），Reels 另出 15 秒版。先拿三条试，不下定论（第 11 节）。
- 带货和合作内容要打开商业内容披露开关：`tiktok/how-to-monetize-on-tiktok/10 "toggle on the content disclosure setting"`（见第 12 节）。
- 剪辑、字幕、封面、收音同 A 章第 7 节（影视飓风课）；封面用统一模板：`tiktok/create-better-videos/04 "Use the same template every time you post"`。

### 8. 节奏（部分课程）

- 不必每天发，选自己撑得住的节奏：`tiktok/how-to-increase-engagement-on-tiktok/04 "Consistency doesn't have to mean posting every day."`；试几周再调：`tiktok/how-to-increase-engagement-on-tiktok/04 "Test that rhythm for a few weeks and adjust."`；可识别、可持续：`tiktok/how-to-increase-engagement-on-tiktok/04 "Think recognizable and sustainable, not simply frequent."`。
- 一轮 = 选 3 个点子 → 做 → 发 → 看评论和数据 → 改一处，转着做（课程的"五步循环"，页面）。
- 每周几条、90 天分周：课程没给数：Claude 规则（待找课）。找课关键词：TikTok posting frequency B2B; TikTok content calendar 90 days。先按第 16 步方案的每周条数定，起步每周 1–2 条（推断）。
- 交给 growth-weekly：每周的短视频脚本草稿；不接 growth-daily-social。

### 9. 投入（部分课程）

- 时间也算成本：`growth-strategy/29 "Time is money, too."`。课程只问"你现实里多久能做一条"（`tiktok/how-to-increase-engagement-on-tiktok/04 "How often can I realistically create"`，页面），没有工时数据：课程没讲：Claude 规则（待找课），找课关键词：TikTok video production hours small team; short-form video workload。
- 平台自带的工具（拆长视频、编辑）能省剪辑：`tiktok/how-to-increase-engagement-on-tiktok/07 "TikTok web editor, which takes your longer videos and repurposes them into shorter clips"`（页面）。要不要用由业主定。预算写估计（标依据和把握度，测完换真实花费，见 SKILL.md C11），最终金额由客户定，不投推广（业主 2026-12-11）。

### 10. 衡量和过线（部分课程）

- 看平均观看时长、看完比例、点赞评论分享、观众在哪一秒离开；对比长度相近的视频：`tiktok/how-to-increase-engagement-on-tiktok/04 "Compare videos of similar lengths so the watch-time figures have useful context."`。
- 搜索表现：搜索播放量、搜索占总播放的比例、曝光、点击率、平均搜索排名：`tiktok/how-to-use-our-tools/07 "the percentage of total views that came from the search results page"`（视频转写，该工具要开号才能看）。
- **基线**：开号后第一个月记一次。**复查节点**：发后第 3、14 天（`growth-content-pipeline` C7：看完率 ≥20% 钩子过线、40% 以上算好，倍数按"这条 ÷ 自己其余视频的中位数"）；第 3 个月看方向、第 6 个月定去留（同 A 章第 10 节）。
- 品牌指标和询价：自报来源提到 TikTok 的询价、品牌搜索、企业号的主页访问（`growth-feasibility/references/measurement.md` 通用衡量）。过线值数字课程没讲：Claude 规则（待找课），找课关键词：TikTok B2B engagement benchmarks; TikTok completion rate benchmark。

### 11. 停线和结果处理（部分课程）

- 多条之后才下结论：`tiktok/how-to-increase-engagement-on-tiktok/04 "Look for patterns across several posts before drawing a conclusion."`；每轮选一个保持、一个试、一个改：同课 `"pick one thing to repeat, one to test, one to change"`。
- 借来的套路先标"未验证"，在我们账号上用满 2 次才升"已验证"（`growth-content-pipeline` C7；两次才算赢：`experimentation-led-gtm/03 "hit success twice before you declare a win"`）。
- 品牌渠道边做边调，不因前几个月没询价就停：`brand-strategy/04 "test, learn and adjust your plan along the way"`。停线：节奏撑不住、或第 6 个月没有任何先导指标就停（课程没讲：Claude 规则（待找课），找课关键词：when to stop TikTok; short video channel exit criteria）。

### 12. 风险和红线（课程）

- 原创：搬运别人的内容会被标记、限制触达：`tiktok/follow-community-guidelines/02 "Copying someone else's work without permission."`（视频转写）。对标视频只借结构，句子自己写、不抄原片（`growth-content-pipeline` C5）。
- 披露：推自己品牌的视频标"推广内容"，没披露可能被移出推荐页：`tiktok/how-to-monetize-on-tiktok/10 "If branded content isn't properly disclosed, it could be removed from the For You feed"`、同课 `"your post will be labeled as Promotional Content"`（视频转写）。
- AI 生成：用平台的 AI 创作工具做的内容会自动标注为 AI 生成：`tiktok/how-to-use-our-tools/07 "any content created using Creative Studio will be automatically labeled as AI-generated"`（页面）。
- 不编规模、年限、客户数、案例；价格只用 profile 允许的说法；评论里不报价（profile 红线）。不点名第三方个人，客户版只写职务。
- 账号安全（开通行密钥、两步验证）是业主的事：见 `tiktok/getting-started-on-tiktok/08、09` 的安全章（页面，不作引语）。

### 13. 业主要做的事（部分课程）

- 开号、企业身份验证（login 硬停）；出镜或配音录制（record，我们只给脚本）；批准事实；点发布、回复评论和私信（publish）；决定要不要开线索表单。每周花多少分钟：课程没讲：Claude 规则（待找课），找课关键词：short video creator time commitment; client approval TikTok agency。

### 14. 线索交接（部分课程）

- 引第 10 步报告"线索交接"一节；本渠道入口是主页链接、联系属性、自动私信和（业主开了的）线索表单：`tiktok/getting-started-on-tiktok/06 "Reach and conversion tracking metrics"`（页面）。
- 私信几分钟内由谁回：`experimentation-led-gtm/18 "within like 2 to 5 minutes"`；自报来源开放填写：`b2b-gtm-strategy-get-10m-arr/08 "an open text field in our demo form"`。
- 自动私信的欢迎语怎么写、哪个关键词回什么：课程没讲：Claude 规则（待找课），找课关键词：TikTok auto-reply message templates; DM lead qualification script。

### 15. 第一批交付（没有课）

课程没讲：growth-weekly 草稿规则。第一批：设置清单表、简介草稿、3 个内容定位句备选（"我为 [谁] 做 [什么]，让他们得到 [价值]"）、3 条 61–90 秒脚本和 15 秒版（由选题流水线出，我们不录）、自动私信欢迎语草稿。文件名 `tt_` 开头，过 `check_weekly.py`（前缀要让 `plan_check.py` 认，待主会话确认）。
