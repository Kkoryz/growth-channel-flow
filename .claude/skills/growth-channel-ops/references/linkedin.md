---
handbook: linkedin
channels: [linkedin, x]
written: 2026-12-13
basis_linkedin: [课程, 课程, 课程, 部分课程, 部分课程, 课程, 部分课程, 部分课程, 部分课程, 部分课程, 部分课程, 部分课程, 部分课程, 课程, 没有课]
basis_x: [课程, 部分课程, 部分课程, 部分课程, 部分课程, 部分课程, 部分课程, 没有课, 部分课程, 部分课程, 部分课程, 课程, 部分课程, 课程, 没有课]
---

# LinkedIn 手册：LinkedIn 个人号和公司页（A 章）+ X（B 章）

内部笔记，不给客户。A 章 = LinkedIn（channel_id `linkedin`），B 章 = X（`x`）。两章共用"同一个出面人、同一批内容改写后发"这一点，所以放一本；B 章只写和 A 章不同的地方，相同的写"同 A 章第 N 节"。小节按 growth-channel-ops 的 15 节骨架排，标题后写依据强弱，front matter 的 `basis_<channel_id>` 按 1–15 节记同样的值。

**来源和写法**：
- 引语写法同 `tools/quote_check.py`：`课程目录/NN "逐字英文引语"`；`（页面）` = 只有页面文字没有讲课文字稿。引语 ≤15 个英文词。
- **KB 卡片**（`D:/korey_seo/kb/cards/dm-linkedin/`，写卡片 id）和 `kb/playbooks/linkedin-daily.md`、`linkedin-weekly.md` 是业主自己的 LinkedIn 流程和 YouTube 公开视频字幕整理出来的做法（`li01`–`li11`、`jw01`–`jw07` 是视频编号），证据级别几乎都是讲者自述（speaker_claim），不是课程，也不是对照实验。引用写 "KB 卡片 `li-xxx`"，不加引号；凡讲者给的接受率、回复率、触达倍数，一律不进对外草稿（卡片 `li-owner-no-fabrication`）。凡写"部分课程"的节，就是课程只给了原则、数字和细节靠卡片或我们自己定。
- 强度提醒：LinkedIn 的 CXL 材料大半是 B2B 营销代理和 SaaS 讲者（Dapper、Storylane、Impactable、CXL 自己）的经验，数字都是讲者自述。本手册所有数字当起步参考，第一个月数据出来后替换。
- 本手册只管**有机内容**。LinkedIn 付费放大（思想领袖广告、再定向）属于 `linkedin_ads`，在付费手册里写；这里只写放大的前提（第 7 节）。
- 读取 LinkedIn 一律在业主已登录的 ego lite 会话里只读（CLAUDE.md 第 3 节通用红线 4）：不点赞、不评论、不关注、不连接、不发帖、不私信；草稿最多打进输入框，不按 Enter。

LinkedIn 在可行性量表里是增长渠道（role: growth），X 是品牌渠道（role: brand）。第 2、10、11 节 A 章用增长版字段（**目标**、**假设**、**测试时长**、**成功标准**、**阶段基准**、**粗算**、**结果怎么处理**、**怎么测**、**预算和资源**），B 章用品牌版字段（**目标**、**衡量指标**、**基线**、**复查节点**、**结果怎么处理**、**预算和资源**、**怎么做**）：`growth-strategy/26 "Brand and growth have their own KPIs."`；`growth-strategy/28 "they should be tested in a different way"`。

## A 章：LinkedIn（linkedin）

### 1. 结论和角色（课程）

- 开头照抄第 10 步该行：三个计分项、总分、结论、资源参考分（顺序同第 10 步报告）、角色（增长）。
- 先复核"为什么是 LinkedIn"：买家是岗位明确的企业里的人、能在平台内筛到、有人愿意署名。依据：KB 卡片 `li-icp-offer-lists`（卡片整套标 `applies_to: b2b`）；买家的去处要先画图再判断，不看别人用什么渠道成功：`b2b-gtm-strategy-get-10m-arr/03 "where does my ICP spend time?"`。
- 有现成线索来源占比更好判断：`b2b-gtm-strategy-get-10m-arr/03 "we were getting 20% of our pipeline from LinkedIn"`（Storylane 的例子，讲者自述）；没有线索台账的新业务，这条用第 4 步原话里买家提到 LinkedIn 的条数代替（课程没讲：第 10 步 `collected_evidence.csv`）。
- 不按带来多少访问评价这个渠道：`content-strategy-demand-generation/13 "the traffic benefits are a bit overstated"`；价值在关系和信任，同讲者的说法见同课 `"Think about networking versus promotion."`。
- 要有人出面：算法偏向个人而不是品牌：`b2b-gtm-strategy-get-10m-arr/10 "The algorithm favors people, not brands."`。没有出面人（profile `spokesperson` 未定）时本渠道写 `approved_weak`，`weak_reason: owner_facts`，不替人编名字（课程没讲：growth-weekly W02 规则）。
- 同时在测的渠道最多 1–2 个：`growth-strategy/29 "Don't test too many channels at once."`。和 X 共用出面人和素材，两者都在本季时 X 的工时按少算（课程没讲：第 10 步组合检查的共用规则）。
- 这一章不含付费放大（`linkedin_ads`）；有机帖先有互动才谈放大：`run-efficient-organic-and-paid-b2b-campaigns/25 "pour gas on what’s already working"`。

### 2. 目标和假设（课程）

- **目标**写"为什么测这个渠道"：`growth-strategy/28 "Why are you testing this channel?"`。LinkedIn 的目标写成"让名单上的买家在 3 个月里反复看见出面人的专业内容，并开始对话"，不写粉丝数（KB 卡片 `li-track-daily-numbers`：衡量重点是对话和询盘）。
- **假设**四段式：因为（已有证据，第 4 步原话编号）→ 我们在这个渠道试什么（个人号每周三条帖 + 每天评论 + 每天约 20 个有来由的连接请求）→ 预期谁的什么行为变化（名单上的买家接受连接、评论、私信回复）→ 用什么衡量（对话数、自报来源）：`strategic-research-experimentation/10 "There are four main parts to every hypothesis."`。
- 理论依据（"池塘"）：不和大号比，只要在自己人脉圈里成为最可见的专家：`run-efficient-organic-and-paid-b2b-campaigns/23 "Think of LinkedIn not as one ocean but as many ponds."`；同课 `"you’re the expert"`（指对其余没和大号共同人脉的那批人）。
- **测试时长** 1–3 个月，第 2、3 个月两个节点：`growth-strategy/28 "Are you going to give it one, two, three months?"`。LinkedIn 有机常规见效要 30–90 天（KB 卡片 `li-track-daily-numbers`，讲者自述），所以本渠道取满 3 个月，第 3 个月才下结论。
- 不套"每个月都要有询价"的目标；品牌型的目标不在这里（本章是增长版）。

### 3. 受众和现状（课程）

- 受众在这个渠道的行为证据：第 4 步原话里买家提到 LinkedIn、关注哪些人、转发什么的条目（写编号）。看实际行为，不看自述：`borrowed-attention-winning-pipeline-zero-click-environment/01 "it's important to look at the reality of where people spend their time"`。
- 纸面上的 ICP 和 LinkedIn 上的 ICP 不一定一样，平台里常有一个更活跃、更好触达的切片：`run-efficient-organic-and-paid-b2b-campaigns/26 "Your ICP on paper and your ICP on LinkedIn are not always the same."`。方案要写这个切片（行业、公司规模、岗位）是第几个假设，不当成事实。
- 自家现状逐项记（第 10 步采证，带采集日期）：资料页标题、关于栏、精选栏、近期发帖和评论、连接数、公司页有没有；资料页要像活跃用户，外联前至少有近期帖子和评论：KB 卡片 `li-profile-active-member`。
- 同行（第 5 步）：谁在发、发什么栏目、一周几条、互动多少。只读公开页，不点关注。
- 评论和互动的真实人（第 4 步台账里的创作者、协会人）是第 4 节要用的名单来源。

### 4. 选点（部分课程）

选点 = 要连接的 2–3 个人群、每周评论的名单（8–12 人）、固定的 3–5 个内容支柱、本季的出面人。每个都要能在第 4、5 步产出或 raw 里找到。

| 对象 | 怎么选 | 依据 |
|---|---|---|
| 人群（2–3 个） | 先回答卖给谁、卖什么，再按行业、岗位、地区把目标分成 2–3 个人群，每人群一份名单、一套话术；Sales Navigator 是付费工具，用不用由业主定 | KB 卡片 `li-icp-offer-lists`（讲者自述；工具价格约每月 $120 是讲者说法） |
| 连接对象 | 连上自己的买家，他们新连接后头两周更容易看到你的帖子；已经在销售流程里的人也连：`b2b-demand-generation-fix-your-b2b-playbook/10 "connect with your ICP on LinkedIn"`、`"guaranteed to see your posts"` | 课程 |
| 评论名单（8–12 人，同一人每周 ≤2 次） | 优先级名单手工维护，到他们最新的帖子下评论：`run-efficient-organic-and-paid-b2b-campaigns/24 "I kept a Google Sheet of priority profiles"`；名单里要有创作者，因为互动你帖子的多是别的创作者：`b2b-demand-generation-fix-your-b2b-playbook/10 "interact with other creators"`；8–12 人、每人每周 ≤2 次是业主规则 | 部分课程（数是业主规则 KB 卡片 `li-owner-comment-limits`） |
| 内容支柱（3–5 个） | 每个支柱连到在卖的服务；支柱来自第 7 步信息支柱和第 12 步触发词：`run-efficient-organic-and-paid-b2b-campaigns/24 "Build around content pillars and make repetition easy."` | 课程 |
| 出面人 | 候选 2–5 人，按五项各打 1–3 分：专业权威、和买家的匹配、愿意和有空、出镜自在度、LinkedIn 现状；高管常常比分数更高的人效果好：`improve-ad-efficiency-linkedin-thought-leader-ads/15 "Score each 1–3 on the five criteria"`、`"executives often outperform higher-scoring contributors"`（页面） | 课程（页面） |
| 要评论的新帖 | 只挑名单上的人、48 小时内、评论不多的；倍数规则和数字是业主规则 | 课程没讲：业主规则 KB 卡片 `li-owner-comment-limits`（挑帖标准课程没有） |

- 不看粉丝数多少：`build-brand-mental-availability-zero-click-behavior/02 "Rule: ignore audience size. Choose fit and access."`（页面）。
- LinkedIn 群不做：`live-ama-b2b-marketing-campaigns/01 "groups on LinkedIn is literally a graveyard"`（讲者之一，另一位讲者说有讨论的群除外，所以只看群的真实互动再定；没有人看的群不进选点）。
- 方案第 4 节列：人群 2–3 个（名称、筛选条件）、评论名单（姓名或帖主页、档：大号 / 同量级）、支柱、出面人；每行带〔依据：第 4 步 E 编号或第 5 步行〕。

### 5. 设置清单（部分课程）

每条写谁做、事实编号或"待业主给"、要不要业主登录（login 硬停）。

- 资料页当落地页用，不当简历：标题写"帮谁解决什么"，不写职位或品牌名；头像是真人；横幅写一个目标；关于栏先一句帮谁做什么，再写能证明的成绩；精选栏放一两个自己掌控的地方（官网、预约页、通讯）：KB 卡片 `li-profile-headline`、`li-profile-photo-banner`、`li-profile-about-featured`（讲者自述；成绩数字只写业主能证明的，不借用、不估算）。
- 资料页的"谁看过我"要开着：监控符合 ICP 的访客是被低估的做法：`run-efficient-organic-and-paid-b2b-campaigns/25 "monitor ICP-fit profile viewers"`（业主账号设置，login）。
- 公司页：开一个，但不花力气：公司页互动低，不值得做定制图：`b2b-gtm-strategy-get-10m-arr/10 "so low it's not worth spending time on custom creatives"`；有效的个人帖再转到公司页，别让公司页空着：`b2b-demand-generation-fix-your-b2b-playbook/10 "you don't have an empty company page"`；多数商家都该有页面：`whitespark/guides/05 "Most local businesses should create a LinkedIn page"`。
- 不开维护不了的资产：`whitespark/guides/05 "Don’t launch a social asset you can’t maintain"`。
- 来源追踪：精选栏和网站表单里的来源写小写：`google-tag-manager-beginners/26 "just make them lower case"`；询价表单加一个开放填写的"怎么听说我们"：`b2b-gtm-strategy-get-10m-arr/08 "an open text field in our demo form"`。
- 数据权限：业主后台的帖子展示量只有本人能看，要业主定期导出或口头报：`cro-agency-masterclass/08 "You cannot optimize if you don't have access to data."`（页面）；我们的只读脚本读不到浏览量（KB 卡片 `li-post-review-components` 的限制）。
- 出面人账号由业主本人登录，我们不拿密码、不拿发布权限（业主红线）。
- 事实只引事实表编号，不编客户、年份、数字：课程没讲：CLAUDE.md 第 3 节通用红线 1、KB 卡片 `li-owner-no-fabrication`。

### 6. 内容和信息（课程）

- 栏目：第 7 步信息支柱落成 3–5 个固定栏目，每周都有内容强化它们，重复要容易做：`run-efficient-organic-and-paid-b2b-campaigns/24 "Build around content pillars and make repetition easy."`。
- 讲方法整个讲出来：卖咨询、设计、IT 的，公开自己诊断和解决问题的做法，有时间没预算的人自己试，有预算或低估难度的人会来找你：`run-efficient-organic-and-paid-b2b-campaigns/24 "give the whole playbook away"`；记录正在做的工作：同课 `"Show the work."`。成稿方法的具体写法（"我怎么做到的""痛点-办法-为什么""少数派观点"）：KB 卡片 `li-post-how-i`、`li-post-pain-solution-why`、`li-post-uncommon-opinion`（讲者自述）。
- 系列比零散选题好编：先定终点（例：一份六个月的做法），再排一系列帖子走到一个可交付：`run-efficient-organic-and-paid-b2b-campaigns/24 "Plan series with consistent motions"`。
- 买家反复问的问题变内容：`content-strategy-demand-generation/17 "What questions are you just sick and tired of answering?"`。
- 好帖的写法：开头必须有能让人停下的一句：`b2b-demand-generation-fix-your-b2b-playbook/10 "your post has a scroll stopper"`；用简单的词，短句，留白，自问十二岁的孩子能不能懂：同课 `"Could a 12-year-old understand it?"`；个人故事：同课 `"share personal stories"`；帖内不放外链：同课 `"never put a link in your post"`；商务社交平台上不带链接的内容比带链接的好得多：`cro-agency-masterclass/05 "content without links is doing way better than content with links"`。
- 员工和出面人发什么：高表现的多半是故事、教训、成绩、文化和个人洞察，很少是功能介绍：`b2b-gtm-strategy-get-10m-arr/10 "Our highest-performing employee posts are rarely about features."`；不要让人发功能清单或干巴巴的动态：同课 `"Avoid asking employees to post feature lists or dry updates."`。
- 被 AI 引用的 LinkedIn 内容多半是教育类长帖，不是转发和促销：`free-webinar-aeo-geo-best-practices-what-works-2026/01 "Educational content is the one that's getting mentioned."`；是长帖不是文章：同课 `"it's long LinkedIn posts, not articles"`；约四分之三被引作者一月只发了约五条：同课 `"virality here is not a major factor. Consistency is."`。每条帖记下它回答的是哪道 AI 问题，由 growth-weekly W08 和第 14 步重测接上。
- 复用见效的：`free-webinar-aeo-geo-best-practices-what-works-2026/01 "Take one piece of content that's working and repurpose it in different format."`；一次访谈加 30–40 分钟后期够个人用：`run-efficient-organic-and-paid-b2b-campaigns/24 "one interview plus 30–40 minutes of post-work is enough for most individuals"`；中心内容拆 4–6 条短帖分 4–6 周发：KB 卡片 `li-hub-and-spoke`（讲者自述）。
- 格式至少轮换三种（文字加图为默认、真人照片、轮播、竖屏原生视频、投票），不喜欢出镜就回到图文：KB 卡片 `li-format-mix`、`li-poll-design`（讲者自述，触达比例来自口述的付费报告，不当数字用）。作品图只用业主确认能公开的真实作品；效果图和灵感图不能说成做过的项目（profile 红线 2）。
- 首批 8–12 个选题成表，每行挂 T、E 或 F 编号和"目标"（被圈外看到 / 人情味 / 转化 / 涨关注），先定目标再写：KB 卡片 `li-post-goal-first`。

### 7. 渠道内的做法（部分课程）

#### 7.1 谁发、发在哪

- 个人号为主，公司页为辅。三个来源一致：公司帖拿到的触达只是个人帖的一小部分：`b2b-demand-generation-fix-your-b2b-playbook/10 "prioritize content creation for personal pages"`；公司页发的帖没人互动：`why-your-linkedin-ads-are-invisible-and-what-actually-works-now/01 "company page posts don't get engagement."`；`b2b-gtm-strategy-get-10m-arr/10 "Executive profiles spark conversations."`。
- 公司页内容不要让员工转发，让他们用自己的话写：`b2b-demand-generation-fix-your-b2b-playbook/10 "you don't want to repost a post from a company page"`；同讲者的另一课：`why-your-linkedin-ads-are-invisible-and-what-actually-works-now/01 "So again, don't just repost."`。注意：员工个人帖触达的是他们自己的人脉，不一定是 ICP：同课 `"it is reaching the followers and connections of your employees, which is not your ICP."`，所以选出面人要看他的人脉和买家重不重合（第 4 节出面人打分）。
- 员工代言只拉愿意的人，不强迫，不靠"请点赞"：`b2b-gtm-strategy-get-10m-arr/10 "You can’t force people to post"`；这一季的出面人只有业主指定的 1–2 人，不做员工计划（课程没讲：没有员工数据，profile `roles`）。
- 帮出面人写：我们起草，业主改成自己的话再发：`b2b-gtm-strategy-get-10m-arr/10 "Ghostwriting support"`；先给一条两分钟能发的短文字，看到数据再要视频：`improve-ad-efficiency-linkedin-thought-leader-ads/15 "I drafted something you could post in 2 minutes."`（页面）。人写主体、AI 优化开头结构、人再改：KB 卡片 `li-hybrid-ai-writing`（讲者自述）。

#### 7.2 每周三个动作：发、评、连

- **发**：每周约三条（周一三五）。课程说法不一，见 7.5 冲突表；取两三条：`run-efficient-organic-and-paid-b2b-campaigns/23 "two or three posts a week plus intentional networking"`、`run-efficient-organic-and-paid-b2b-campaigns/24 "If you post three times a week"`。每条写法：开头两行点名读者、关键词放前两行、结尾只留一个对话邀请、不放外链、120–160 词：KB 卡片 `li-post-hook`、`li-post-structure-ctc`、`conflict-post-length`（讲者自述，取值见 7.5）。
- **评**：发帖前先花约半小时在信息流里互动：`run-efficient-organic-and-paid-b2b-campaigns/24 "spend 30 minutes before publishing engaging in your feed"`；认真的互动往往比发帖更重要：同课 `"thoughtful engagement is often more important than posting"`。评论只写帖子里的事实或常识，不推销；每天至多 3 条草稿，业主改后发：KB 卡片 `li-owner-comment-limits`、`li-relationship-big-creators`（业主规则 + 讲者自述）。
- **连**：每天少量、有来由的连接请求：`run-efficient-organic-and-paid-b2b-campaigns/25 "send 10–15 targeted connection requests a day"`；本库取每天 ≤20、待通过 ≤100、通过率 <20% 当周停（取值见 7.5）：KB 卡片 `li-connect-daily-limit`、`li-owner-invite-guardrails`。先评论过对方的帖再连：KB 卡片 `li-engage-before-connect`；附言只写一句换个人就不成立的话，写不出就留空，不推销：KB 卡片 `li-connect-note-templates`；不用 InMail：KB 卡片 `li-no-inmail`。

#### 7.3 私信和跟进（只出草稿，业主发）

- 连上以后先不推销：`b2b-demand-generation-fix-your-b2b-playbook/10 "skip the sales pitch and not send a direct message"`（该讲者的意思是靠持续发内容，不发直接私信）；我们取更谨慎的一半：第一条私信可以发，但只写"一句公开页面上看到的具体观察 + 一个开放问题"，不约电话：KB 卡片 `li-dm-observation-question`、`li-dm-help-not-pitch`。两位讲者的做法不同，取舍记 decisions。
- 先给再要：`unique-positioning-agencies/24 "give, give, give before asking anything in return"`；对大号不开口就要东西：KB 卡片 `li-relationship-big-creators`。
- 回私信：先回应对方说的话，结尾带一个问题，对方确实有需要后再问约时间：KB 卡片 `li-dm-acknowledge-advance`、`li-dm-short-text`。
- 跟进最多三次分三天，第二次换形式（约 30 秒语音或手机视频，业主本人在手机 App 录），第三次没回就停私信，改成只评论，约 3 个月后用新观察重新开头：KB 卡片 `li-followup-pattern-interrupt`、`li-followup-ghosted-engage`、`conflict-followup-stop`。
- 不用任何自动化工具发请求、私信或评论：KB 卡片 `conflict-automation`（业主规则；讲者里主张自动化的几位本身在卖自动化工具，不采）。CXL 课程里推荐的整理动态的工具（`run-efficient-organic-and-paid-b2b-campaigns/24` 讲的 Use Aware、Amplify）只用来整理名单，不用来发送。

#### 7.4 暖线索和资料页访客

- 每天先处理已经对你有反应的人：收到的连接请求（按 ICP 判断接不接）、最近帖子的点赞评论者、看过资料页的人，比先找陌生人好：KB 卡片 `li-warm-triggers`（讲者自述）；监控符合 ICP 的访客：`run-efficient-organic-and-paid-b2b-campaigns/25 "monitor ICP-fit profile viewers"`。
- 通讯和活动是第 3 个月以后的选做，不在前 90 天：已有 5,000–10,000 关注者再试 LinkedIn 通讯：`run-efficient-organic-and-paid-b2b-campaigns/27 "especially if you have 5,000–10,000 followers"`；活动每位讲者每周能邀请一度人脉：同课 `"each speaker can invite up to 1,000 first-degree connections every week"`。
- 付费放大（`linkedin_ads`）的前提：有一条互动 10 次以上的有机帖、网站每月 300 个以上访客：`run-efficient-organic-and-paid-b2b-campaigns/33 "One LinkedIn post with 10+ engagements"`（页面）；是否做由业主定，付费是硬停 money，这里不写金额。

#### 7.5 课程之间不一致的地方，本库怎么取

| 主题 | 一边 | 另一边 | 本手册取 |
|---|---|---|---|
| 发帖频率 | 每天 1 条（讲者 `li03`，KB 卡片 `conflict-post-frequency`） | 每周 2–3 条（`run-efficient-organic-and-paid-b2b-campaigns/23`、`/24`） | 每周三条，业主有空且选题够再加；第 10 条帖后讨论加量（业主每天只有约 30 分钟） |
| 每天连接请求 | 约 20（KB 卡片 `li-connect-daily-limit`）、约 40（`li03`） | 每天 10–15（`run-efficient-organic-and-paid-b2b-campaigns/25`） | 每天 ≤20，新号从 10 起；连续 4 周通过率 ≥20% 且无警告再由业主决定是否上调，不超过 40 |
| 帖子长度 | 700–900 字符（`li09`） | 1300 字符以内（`run-efficient-organic-and-paid-b2b-campaigns/31`）、业主检查 120–220 词 | 120–160 词（卡片 `conflict-post-length`） |
| 直接私信 | 不发，靠内容（`b2b-demand-generation-fix-your-b2b-playbook/10`） | 连上后第一条观察 + 问题（卡片 `li-dm-observation-question`） | 第一条私信只出草稿，只写观察和问题，业主决定发不发 |
| 公司页 | 个人号为主（三处课程一致） | 公司页是品牌资产 | 个人号为主，公司页放转来的有效帖 |
| 自动化 | 讲者 `li04`、`li06` 主张 | 讲者 `li03`、`li05` 主张手动；业主规则禁止 | 业主规则：不自动化（卡片 `conflict-automation`） |

### 8. 节奏（部分课程）

90 天分周表（取自卡片整理的周流程、日流程，业主流程；阶段节点按课程）：阶段节点写"第 2 个月到 X、第 3 个月到 Y"：`growth-strategy/29 "after 2 months we expect X, after 3 months Y"`。

| 周 | 做什么 | 依据 |
|---|---|---|
| 第 0 周（不对外） | 写下"一件事"和 3 个左右主话题；资料页体检和改稿；定 2–3 个人群名单；定出面人；开"谁看过我"；资料页先有近期帖子和评论 | KB 卡片 `li-positioning-one-niche`、`li-profile-active-member`、`li-icp-offer-lists`；出面人打分 `improve-ad-efficiency-linkedin-thought-leader-ads/15 "Score each 1–3 on the five criteria"` |
| 第 1–4 周 | 每周三条帖；每天按名单评论 ≤3 条；每天 ≤20 个连接请求，先发暖线索；新连接第一条私信草稿；每周记数字 | 周流程 W1、W5；日流程第 6、7、9 步（业主流程）；`run-efficient-organic-and-paid-b2b-campaigns/24 "If you post three times a week"` |
| 第 5–8 周 | 跟进最多三次；接受率 <20% 当周停发请求并回头检查人群；把一次访谈或一份中心内容拆成多条素材 | 周流程 W3、W6；`run-efficient-organic-and-paid-b2b-campaigns/24 "one interview plus 30–40 minutes of post-work is enough for most individuals"` |
| 第 9–13 周 | 满 10 条帖后做四块复盘（开头看展示量、正文看点赞、对话邀请看评论率、配图）；满 30 个对话后比较附言和跟进的效果；第 3 个月给结论 | 周流程 Q1；KB 卡片 `li-post-review-components`、`conflict-connect-note` |

- 每日（业主约 25–30 分钟）：处理收到的请求 → 列暖线索 → 回私信 → 新连接首条私信 → 到期跟进 → 评论名单上的新帖 → 发帖日写帖 → 回自己帖下的评论 → 发请求 → 记数。出处：`kb/playbooks/linkedin-daily.md`（业主流程，每步后面挂卡片）。其中"回自己帖下的新评论"一步课程没讲（日流程文末缺口），先按业主流程做。
- 每周（周一）：刷新评论名单 → 附言草稿 → 周数字 → 自己帖子的简单数据 → 排下周三条 → 维护只评论名单 → 冲突卡数据进度。出处：`kb/playbooks/linkedin-weekly.md`（业主流程）。
- 每月（第一个周一）：资料页体检、定位复核、一份中心内容拆 4–6 条、人群名单复核、看 30–90 天结果。每季：四块复盘重测、平台限额类卡片复核。出处同上。
- 交给 growth-weekly（每周草稿：`li_posts.md`、互动草稿）和 growth-daily-social（每天扫、挑、写、填进输入框不发送）；周和日之间的分工是现有 skill 分工（课程没讲：growth-weekly、growth-daily-social SKILL）。
- 批量写好存草稿：`meta/meta-business-suite/01 "create posts and stories in batches and save them as drafts"`（页面，讲 Meta 的工具，借其"批量起草"的思路）。

### 9. 投入（部分课程）

- 时间也算成本：`growth-strategy/29 "Time is money, too."`。
- **业主**：非发帖日约 25 分钟，发帖日约 30 分钟（看、改、自己点发送；每周另约 10 分钟补真实经历、答身份自查三问）；**我们**：每周起草三条帖、一周名单和附言、数字汇总，约 3–4 小时，每日扫描和评论草稿约 20 分钟。业主时间来自业主流程（`kb/playbooks/linkedin-daily.md` 文末"合计业主时间"）；我们的小时数课程没讲：Claude 规则（待找课），找课关键词：LinkedIn ghostwriting hours per week; personal brand content workload per month。
- 一个人写给别人发的内容要有一个专人：`b2b-gtm-strategy-get-10m-arr/10 "one dedicated person who reviews posts, provides ideas"`；我们就是这个人，业主本人是署名人。
- 付费工具（Sales Navigator 等）按 C11 写估计金额，最终由业主决定（业主 2026-12-23：预算写估计，替换 2026-12-11"方案不定预算"）。**预算和资源**写"预算写估计（标依据和把握度，测完换真实花费，见 SKILL.md C11），工时照写；付费最终金额由客户定"。
- 和 X 共用素材时，X 的新增工时按少算（见 B 章第 9 节）。

### 10. 衡量和过线（部分课程）

- **成功标准**开测前写死，主指标一个、次要一两个：`strategic-analytics-framework-ga4/03 "Defining success at the end of the campaign is too late"`。主指标 = 对话数（有来由的双向私信、评论互动里的真实问题）和询盘；次要 = 自报来源里提到 LinkedIn 的次数、符合 ICP 的访客数。展示量和粉丝数不当过线值：`b2b-gtm-strategy-get-10m-arr/10 "Don't measure success by likes or shares."`；"曝光到对的人，哪怕只有 400 次也行"：同课 `"Even 400 impressions is fine if they come from your ICP."`。
- 个人号看每帖评论数，不看点赞：`build-brand-mental-availability-zero-click-behavior/02 "Default metric: comments per post (not likes)."`（页面）。
- 先导指标 3–5 个，在收入出现之前看出进展：`fix-abm-measurement-funnel-attribution-and-outcome-modeling/02 "Pick 3 to 5 leading indicators that show progress before revenue"`。LinkedIn 的先导指标建议：连接请求通过率、符合 ICP 的新连接数、名单人群的评论互动、资料页访客里符合 ICP 的人数、私信回复数。
- 自报来源比工具可靠：在每个询价和每次通话里问：`b2b-gtm-strategy-get-10m-arr/08 "an open text field in our demo form"`；把"怎么听说我们"的结果按月汇总给团队看：`b2b-gtm-strategy-get-10m-arr/10 "How did you hear about us?"`；每个必填：`run-efficient-organic-and-paid-b2b-campaigns/19 "Make it a required question for every booked call or lead form"`。
- 影响的收入：把有 LinkedIn 展示的成交客户标出来看，不是每个都能对上：`run-efficient-organic-and-paid-b2b-campaigns/26 "track influenced revenue"`。
- **阶段基准**写成"第 2 个月到 X，第 3 个月到 Y"（`growth-strategy/29 "after 2 months we expect X, after 3 months Y"`）。X、Y 的数字课程没给：用第 11 步 `assumed_rates.csv` 的比率粗算，标"估计，第一个月数据出来后替换"（Claude 规则（待找课），找课关键词：LinkedIn organic benchmarks B2B; LinkedIn connection acceptance rate benchmark）。业主护栏里有一条硬线：连接请求通过率 <20% 就停（KB 卡片 `li-owner-invite-guardrails`，讲者经验）。
- **粗算**：每月触达的名单人数 → 接受连接 → 开始对话 → 通话 → 客户，加每月工时。比率用第 11 步，客户版只写量级：`growth-strategy/29 "back-of-the-napkin math is often enough"`。
- 量小不做显著性检验：先导指标、业主的定性反馈、前后对比互证；发帖少于 10 条只描述不下结论（业主规则 KB 卡片 `li-owner-analytics-small-sample`）；流量小就看小转化：`b2b-experimentation-overlooked-growth-lever/01 "optimize for micro conversions if you don't have enough traffic"`；前后对比变化 20% 以上才当作改动带来的：`cro-agency-masterclass/11 "If it's 20% or more, it's probably because because of you"`。
- 帖子有没有被 AI 引用，只能手工按这条帖回答的问题去问并记下：`free-webinar-aeo-geo-best-practices-what-works-2026/01 "this LinkedIn post is answering to which question and query"`。
- 怎么记：引第 10 步报告"衡量方案"一节，只写本渠道的差别。每天一行表格：发帖、评论、发出邀请、接受、新私信、收到回复、约到的通话：KB 卡片 `li-track-daily-numbers`。

### 11. 停线和结果处理（部分课程）

- **结果怎么处理**写成表：

| 结果 | 做什么 |
|---|---|
| 高于过线值 | 加量：同一个人群加一条评论名单、把效果好的帖型加到每周四条；考虑付费放大（另一份手册，业主定） |
| 达标 | 再测一轮，同一结果两次才算赢：`experimentation-led-gtm/03 "hit success twice before you declare a win"` |
| 低于过线值 | 先看是人群选错（通过率 <20%）、出面人换不换、格式换不换，再决定换打法或停 |
| 先导指标明显不行 | 停：`b2b-experimentation-overlooked-growth-lever/01 "also pull the plug"` |

- 结论写下一步：`advanced-experimentation-masterclass/05 "Are you going to iterate? Are you going to implement"`；一次测试定不了生死：`growth-strategy/29 "One test doesn't determine whether a channel works for you."`。
- **怎么测**（想法清单，把各方面都列进去、测期内都试到（`growth-strategy/28 "you've really tried all the different areas"`））：先测差别大的再收窄：`experimentation-led-gtm/03 "begin with really big swings, really crazy. Different crowd."`。想法按顺序：① 换格式（图文 → 轮播 → 视频）② 换支柱 ③ 换人群名单 ④ 换出面人（高管 vs 业务人员，高管常常更好：`improve-ad-efficiency-linkedin-thought-leader-ads/15 "executives often outperform higher-scoring contributors"`）⑤ 评论占比加大。其中 ①②③⑤ 的顺序来自卡片 `li-format-mix`、`li-content-pillars-offer`、`li-icp-offer-lists`，顺序本身课程没讲：Claude 规则（待找课），找课关键词：LinkedIn content testing order; social media experiment backlog。
- 测试期不在措辞上小修小补：`growth-strategy/28 "Don't get caught in optimization phase"`。
- 单项停止（业主流程，课程没讲整渠道停线）：通过率 <20% 停发请求；三次没回停私信；账号出现验证、限制或警告立即停整轮，交给业主（KB 卡片 `li-owner-browser-pace`、`conflict-followup-stop`）。整个渠道什么时候砍，课程没给标准：Claude 规则（待找课），找课关键词：when to stop a LinkedIn organic campaign; social channel kill criteria；暂以第 3 个月复查为准。

### 12. 风险和红线（部分课程）

- 品牌声音和身份：在个人号上发的东西要符合品牌声音，不培训就把账号交给多人会出事：`whitespark/guides/05 "Don't overlook the importance of brand voice"`；任何允许公开评论的平台都会招来恶意评论和垃圾：同课 `"Any platform that enables public commenting will attract trolls"`；评论区出现攻击先交业主，不替业主反驳（业主规则）。
- 不把整个品牌押在一个平台：`whitespark/guides/05 "tying too much of your brand to any one social platform"`；LinkedIn 以外保留官网、通讯作为自己能掌控的落脚点（精选栏放这些）。
- 不编亲身经历、案例、数字：profile 红线 + KB 卡片 `li-owner-no-fabrication`；讲个人故事时用业主已确认的事实，没有就留"改稿位"（growth-weekly W02）。讲者数字（接受率、涨粉）不进草稿。
- 不自动化、不替业主点任何按钮、不点赞、不关注、不连接；平台条款禁止用机器人发消息或抓数据（KB 卡片 `li-owner-drafts-only` 转述自讲者 `li06`，条款原文没核实）。
- 浏览器：业主已登录的会话里只读、慢速，每天读取页数设保守上限（默认 50 页，推断），一个标签页、不并发，见到验证、登录墙、异常活动提示立刻停：CLAUDE.md 第 3 节通用红线 4；KB 卡片 `li-owner-browser-pace`（页面间隔、每次 ≤25 分钟、每天 ≤2 次是业主规则）。
- 不点名个人和同行：客户版只写职务；不负面点名同行和第三方（课程没讲：growth-proposal 不负面点名规则）。
- 价格只用 `copy.price_phrases`；profile 红线整节照用，对外动作只做到草稿（publish 硬停）。

### 13. 业主要做的事（部分课程）

逐条写每周花多少分钟；要业主登录的进 owner_queue（login）。

- 登录 ego lite 会话（login）；改资料页、开"谁看过我"、定出面人、答身份自查三问（KB 卡片 `li-positioning-one-niche`）：首周约 60 分钟，之后每月 15 分钟体检。
- 每天点发送（publish）：发帖、评论、连接请求、私信，约 25–30 分钟（业主流程日流程"合计业主时间"）。草稿都是业主改成自己的话再发。
- 补真实经历、录语音或视频（record：只写脚本，业主本人手机录）：每周约 10 分钟。
- 看后台展示量、导出或口头报：每周约 5 分钟（我们读不到）。
- 决定要不要买 Sales Navigator、要不要付费放大（money 硬停，业主定）。
- 业主愿意上来是最关键的：领导自己带头，让大家看到数据：`b2b-gtm-strategy-get-10m-arr/10 "Leadership must model it."`；先给业主看第一条草稿带来的数据再要更多时间：`improve-ad-efficiency-linkedin-thought-leader-ads/15 "Show results"`（页面，三步话术的第二步）。
- 每周分钟数是估计：课程没讲：Claude 规则（待找课），找课关键词：client time commitment agency retainer; founder-led LinkedIn time per week。

### 14. 线索交接（课程）

- 引第 10 步报告"线索交接"一节；本渠道入口是私信回复、评论里的提问、资料页精选栏的预约链接、官网表单。表单进来几分钟内联系：`experimentation-led-gtm/18 "within like 2 to 5 minutes"`。
- 私信里有人问价或要约时间前，先问两三个筛选问题：`experimentation-led-gtm/18 "What are the 2 or 3 questions I could ask"`。回复只出草稿，业主发。
- 自报来源开放填写：`b2b-gtm-strategy-get-10m-arr/08 "an open text field in our demo form"`。
- 私信里确认对方有需要、也适合我们的服务后，再问要不要约时间：KB 卡片 `li-dm-acknowledge-advance`（业主流程）。

### 15. 第一批交付（没有课）

课程没讲：growth-weekly 草稿规则。第一批：
- 资料页改稿（标题、关于栏、精选栏，各 1 版，成绩只写事实表编号里的）；
- 2–3 个人群名单和各自的附言草稿；评论名单（8–12 人，带档）；
- 首批 4 条帖草稿（`li_posts.md`）、每周 3 条评论草稿（`li_comments.md`）；新连接第一条私信模板和跟进提纲；
- 每周数字汇总表；
- 文件名 `li_` 开头，`>` 英文块 + `中文：` 行 + 依据标签，过 `check_weekly.py`。

## B 章：X（x）

X 在可行性量表里是品牌渠道（role: brand），gate 是"只作创始人个人渠道，不当流量渠道，只写最小动作"。课程里没有专门讲 X 的课；有的只是三处零星说法（RunEff 09、CXL 内容课 13、转化课 09）。所以下面每节的"做法"都是最小动作，课程没讲的写"课程没讲"。

### 1. 结论和角色（课程）

- 开头照抄第 10 步该行；写"品牌渠道"，和 LinkedIn 共用出面人（同 A 章第 1 节）。
- 只作为可选的自然渠道之一，要由创始人或专家来做：`run-efficient-organic-and-paid-b2b-campaigns/09 "your organic channel could be Twitter/X, YouTube, or Facebook"`、同课 `"ideally founder-led or fueled by a subject-matter expert"`。
- 不当流量渠道：官方号 100 万粉丝转发一篇文章只带来 160 次访问：`content-strategy-demand-generation/13 "the traffic benefits are a bit overstated"`；价值在研究和关系：同课 `"social media is like the world's greatest phonebook"`。
- 平台上不能直接收线索，要先带到落地页：`experimentation-led-gtm/09 "X, for example, no longer has on platform leads."`。
- 不要在买家不在的地方摆很多账号：`growth-strategy/27 "their audience isn't on there, and they're not really gaining anything from it"`；有的代理只做 LinkedIn 和自己的通讯：`cro-agency-masterclass/15 "we're not on Twitter"`。所以 X 只在第 4 步原话或第 5 步竞品显示买家真在 X 上时才从"只读"升到"每周一条"，否则维持只读。

### 2. 目标和假设（部分课程）

- 品牌版字段：**目标** 写"让买家和行业里的人在 X 上能认出出面人，并能被找到"，不写增长目标：`growth-strategy/28 "they should be tested in a different way"`；每个策略要有一个清楚的指标：`brand-strategy/04 "with every strategy, you need to make sure you have a very clear KPI"`。
- 课程没讲 X 的具体目标和假设：Claude 规则（待找课），找课关键词：B2B Twitter thought leadership strategy; X founder-led marketing。
- 不写四段式增长假设；业主点名按增长测时才用 A 章第 2 节的四段式（`strategic-research-experimentation/10 "There are four main parts to every hypothesis."`）。

### 3. 受众和现状（部分课程）

- 先看买家在不在 X：把 X 放进"客户可能出没的 10–20 个地方"清单，标自己有没有出现：`b2b-gtm-strategy-get-10m-arr/03 "List 10–20 places they could hang out."`。
- 现状（第 10 步采证）：免登录能看到的同行或买家账号；看不到就跳过，依据写"看不到"（`growth-feasibility/references/collect_loops.md` 取证规则）。X 要登录才能看全，登录平台读取按红线 4。
- 这个行业的买家具体用不用 X、用多少：课程没讲：Claude 规则（待找课），找课关键词：X audience demographics B2B; Twitter B2B buyers research。

### 4. 选点（部分课程）

- 选"有关系价值的几个人"而不是粉丝多的号：`build-brand-mental-availability-zero-click-behavior/02 "Rule: ignore audience size. Choose fit and access."`（页面）；不要冲着名人去，要找行业里小而被信任的专家：`content-strategy-demand-generation/13 "social media is like the world's greatest phonebook"`。
- 方案第 4 节列：本季只读监听的 3–5 个账号（同行、创作者、协会人）和 5 个关键词（社区监控做法：`build-brand-mental-availability-zero-click-behavior/08 "list 5 keywords, 3 communities, and one daily scan habit"`（页面））。每个对象要能在第 4、5 步产出或 raw 里找到。
- X 上具体选哪些账号的标准课程没讲：Claude 规则（待找课），找课关键词：X list building industry experts; Twitter lists for B2B research。

### 5. 设置清单（部分课程）

- 只开出面人个人号，不开品牌号；资料写一句"帮谁解决什么"，同 A 章第 5 节标题写法（KB 卡片 `li-profile-headline`，LinkedIn 的做法，X 同理推断）。
- 只开维护得了的：`whitespark/guides/05 "Create a posting and maintenance schedule"`；将来不做了要发一条指向别处的公告：`whitespark/guides/05 "post a message directing searchers to your preferred channels"`。
- 个人简介里的链接指向官网或预约页；UTM 来源小写 `x`（同 A 章第 5 节）。
- 业主登录、改资料（login）。

### 6. 内容和信息（部分课程）

- 复用 LinkedIn 的好帖，改成 X 的短句；不放外链，商务社交里无链接的内容更好：`cro-agency-masterclass/05 "content without links is doing way better than content with links"`（该课同时点名 LinkedIn 和 X）。
- 复用好内容：`free-webinar-aeo-geo-best-practices-what-works-2026/01 "Take one piece of content that's working and repurpose it in different format."`。
- 不为 X 单独做新栏目。X 的帖长、串帖写法课程没讲：Claude 规则（待找课），找课关键词：Twitter thread best practices B2B; X post format B2B。

### 7. 渠道内的做法（部分课程）

最小动作（本季只做这三条）：

1. **只读监听**：每天扫一遍 5 个关键词和 3–5 个账号，记下买家真实说法和触发事件，进第 4 步台账：`build-brand-mental-availability-zero-click-behavior/07 "setting up alerts for discussion around trigger events"`；做法：`build-brand-mental-availability-zero-click-behavior/08 "list 5 keywords, 3 communities, and one daily scan habit"`（页面）。
2. **建关系，不推销**：网络价值大于推广价值，和一个很相关、有用的人建立关系，可以跨几个平台：`content-strategy-demand-generation/13 "Think about networking versus promotion."`；X 上常见的是互相转发和介绍：`growing-appsumo-80m-performance-marketing/03 "make introductions on Twitter"`（AppSumo 的例子，讲者自述）。我们只写评论和转发的草稿，业主发。
3. **复用 LinkedIn 内容**：每周把当周最好的一条 LinkedIn 帖改成短版放一条（若业主愿意发）。

- 课程之间有冲突：一位讲者说 LinkedIn 和 Twitter 都要每天发（`cro-agency-masterclass/05`，同课），但他的另一课说自己的机构不做 Twitter（`cro-agency-masterclass/15 "we're not on Twitter"`），所以"每天发一次"不作为 X 的做法依据，只当作反例留档（和第 10 步 channel_conditions 一致）。
- X 和 Reddit 起步顺序课程没讲：Claude 规则（待找课），找课关键词：B2B social channel sequencing; Twitter vs LinkedIn B2B。

### 8. 节奏（没有课）

课程没讲：Claude 规则（待找课），找课关键词：Twitter posting frequency B2B; X content calendar founder。

- 暂定：监听每天 10 分钟（并入 LinkedIn 每日流程的"读"）；有人愿意发时每周 1–2 条复用帖；第 3 个月复查。这套节奏是推断，不当课程依据。
- 交给 growth-weekly（只在业主点名 X 时出每周 1–2 条草稿，文件名 `x_posts.md`）；监听由 growth-daily-social 的读取并入，不单列。

### 9. 投入（部分课程）

- 时间也算成本：`growth-strategy/29 "Time is money, too."`。
- 业主每周约 10 分钟（点发复用帖、看监听摘要），我们每周约 30–45 分钟（监听汇总和草稿）；小时数课程没讲：Claude 规则（待找课），找课关键词：X community management hours。**预算和资源**：不付费，不投 X 广告。

### 10. 衡量和过线（部分课程）

- 品牌版：**衡量指标** 用"被关系人看到"的代理：品牌词搜索、直接访问、被提及次数：`borrowed-attention-winning-pipeline-zero-click-environment/01 "track proxies such as direct traffic branded search number of mentions"`；每帖评论数而不是点赞：`build-brand-mental-availability-zero-click-behavior/02 "Default metric: comments per post (not likes)."`（页面）。
- **基线** 开始前记一次（品牌词搜索量、当前被提及次数、出面人在 X 上的关注者）：`brand-strategy/04 "before we do an effort in a specific channel versus after"`。
- **复查节点**：第 3 个月看方向，第 6 个月定去留：`align-sales-marketing-and-leadership-b2b/02 "Brand recall takes three to six months of dedicated effort"`。
- 过线值课程没给数字：Claude 规则（待找课），找课关键词：X brand awareness metrics B2B; social listening KPIs。

### 11. 停线和结果处理（部分课程）

- 品牌渠道边做边调，不因前几个月没询价就停：`brand-strategy/04 "test, learn and adjust your plan along the way"`。
- 复查时：监听里没有一条能进第 4 步台账的买家原话、也没有一个有关系价值的人互动过 → 维持只读或停；停的时候出面人发一条指向 LinkedIn 或官网的告别帖（`whitespark/guides/05 "post a message directing searchers to your preferred channels"`）。停线的具体数字课程没讲：Claude 规则（待找课），找课关键词：when to quit a social platform; channel sunset criteria。
- 不把整个品牌押在一个平台：`whitespark/guides/05 "tying too much of your brand to any one social platform"`。
- **怎么做**：不开新变体；先把监听做满 4 周再决定要不要发。

### 12. 风险和红线（课程）

- 平台所有权变化引发的争议会让用户突然离开，不要把品牌押在上面：`whitespark/guides/05 "tying too much of your brand to any one social platform"`；公开评论会招来恶意评论和垃圾：同课 `"Any platform that enables public commenting will attract trolls"`。
- 品牌声音和立场：公开表态要准备好赢也准备好输：`whitespark/guides/05 "Don't overlook the importance of brand voice"`；不替业主发表任何政治或争议立场（业主规则）。
- 其他同 A 章第 12 节：不编经历、不自动化、只读、业主点发。

### 13. 业主要做的事（部分课程）

- 登录一次，决定是否开个人号并发复用帖（login、publish）：每周约 10 分钟；需要访问数据：`cro-agency-masterclass/08 "You cannot optimize if you don't have access to data."`（页面）。
- 分钟数课程没讲：Claude 规则（待找课），找课关键词：founder social media time commitment; client approval workflow social media。

### 14. 线索交接（课程）

- X 上不能直接收线索，要先把人带到落地页：`experimentation-led-gtm/09 "X, for example, no longer has on platform leads."`；落地页用第 15 步的页。
- 其余同 A 章第 14 节：2–5 分钟内回、两三个筛选问题、开放填写的自报来源（`experimentation-led-gtm/18 "within like 2 to 5 minutes"`）。

### 15. 第一批交付（没有课）

课程没讲：growth-weekly 草稿规则。第一批：监听词和账号清单（5 个词、3–5 个账号）、第 1–4 周监听摘要模板、2 条复用 LinkedIn 帖的 X 短版草稿（只在业主点名 X 时出）。文件名 `x_` 开头，过 `check_weekly.py`。
