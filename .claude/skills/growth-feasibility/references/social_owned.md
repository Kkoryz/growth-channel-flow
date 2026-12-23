# 社媒、邮件、合作与借势渠道：课程笔记

写于 2026-12-10。只读课程，不联网，不改项目文件。所有判断信号和做法只来自课程；没有逐字依据的标"（推断）"。

## 0. 先读：覆盖缺口和来源约定

### 0.1 要读的课里，哪些没有正文

| 课程目录 | 现状 | 我怎么处理 |
|---|---|---|
| `cxl_1209/courses/b2b-ambassador-marketing-growth-strategies-2026` | 写本文件时目录是空的，只有 `cxl_1209/intro/...ambassador....explore.txt` 的简介（讲 Storylane 创作者计划、员工代言）；2026-12-13 已有第 01 课文字稿，本文件没回改 | 用同类内容替代：`b2b-gtm-strategy-get-10m-arr` 第 08、09、10 课（同样是 Storylane 的影响者与员工代言），简称 GTM10M |
| `cxl_1209/courses/borrowed-attention-winning-pipeline-zero-click-environment` | 写本文件时目录是空的；2026-12-13 已有第 01 课文字稿，本文件没回改（渠道手册 `growth-channel-ops/references/borrowed.md` 已直接引用） | 简介说讲者是 Louis Grenier 和 Hesh Fekry、讲 Borrow-Brand-Control，与 `build-brand-mental-availability-zero-click-behavior` 是同一场内容；用后者代替，简称 BBC |
| `cxl_1209/courses/using-ai-audience-research-and-social-listening` | 写本文件时目录是空的，只有简介；2026-12-13 已有第 01 课文字稿，本文件没回改 | 当时没有可用正文。"受众在不在、怎么查"的方法改引 GTM10M 第 03 课（ICP 去哪儿）和 BBC 第 08 页的受众研究练习 |
| `build-mental-availability-brands-and-zero-click-behaviour` | 与 `build-brand-mental-availability-zero-click-behavior` 的 `_doc` 文件完全一致（逐字节相同） | 只引一份 |

### 0.2 这批课程没有专门讲的渠道

- YouTube 和长视频：没有专门课。只有两处零星内容：RunEff 第 24 课（把一次访谈拆成 YouTube 视频和短片）、RunEff 第 31 课（AI 内容引擎）。YouTube 的阈值和节奏课程没给，本稿不编。
- X（Twitter）：没有专门课。只有 Crestodina 讲的 Twitter 转发带来的流量数字（见 §6），以及 RunEff 第 09 课把 X 列为"可选的有机渠道"。
- Reddit：没有专门讲 Reddit 营销的课。`cxl_1209/reddit/` 目录是对课程本身的评价，不是营销内容。只有 BBC 里提到"社区版主是谁、去建立关系"，GTM10M 里把 Reddit 列为 ICP 可能出没的地方，以及 RunEff 提到 Reddit 广告。
- 以上渠道在可行性研究里应当标"课程依据不足"，不要给硬阈值。

### 0.3 简称和证据强度

| 简称 | 来源 |
|---|---|
| 卡片 | `D:/korey_seo/kb/cards/dm-linkedin/` 下的卡片，写卡片 id。里面的 li01–li11、jw01–jw06 是卡片整理的原始讲者编号。卡片证据级别绝大多数是 speaker_claim（讲者自述） |
| 日流程 / 周流程 | `D:/korey_seo/kb/playbooks/linkedin-daily.md`、`linkedin-weekly.md` |
| RunEff | `cxl_1209/courses/run-efficient-organic-and-paid-b2b-campaigns/`（讲 LinkedIn 的 Justin 等） |
| BBC | `cxl_1209/courses/build-brand-mental-availability-zero-click-behavior/`（Louis Grenier） |
| GTM10M | `cxl_1209/courses/b2b-gtm-strategy-get-10m-arr/`（Storylane 的运营） |
| PartnerMkt | `cxl_1209/courses/partner-customer-marketing/` |
| Referral | `cxl_1209/courses/growth-strategy/30_diving-deeper-referral.transcript.txt` |
| EmailCXL | `cxl_1209/courses/email-marketing-fundamentals/`（Jessica Best） |
| ContentDG | `cxl_1209/courses/content-strategy-demand-generation/`（Andy Crestodina） |
| Meta | `local_b2c_courses_1210/meta/...`（Meta Blueprint，官方课） |
| TikTok | `local_b2c_courses_1210/tiktok/...`（TikTok Creator Academy，官方文章） |
| Klaviyo | `local_b2c_courses_1210/klaviyo/...`（电商邮件短信平台的官方学院） |

提醒：Meta、TikTok、Klaviyo 是平台方自己的课，目标是让人多用自家工具，阈值多为"建议"，不是对照实验数据。讲者个人的数字（粉丝涨了多少、转化多少）都是自述。

### 0.4 本库业主规则（出自卡片，写计划时必须一起带）

- 所有对外动作只出草稿，最多打进输入框，发送由业主点：[[li-owner-drafts-only]]、[[conflict-automation]]。
- 不编客户、数字、年份、经历：[[li-owner-no-fabrication]]。
- 浏览器慢速只读：[[li-owner-browser-pace]]。
- 这些规则直接影响"90 天做法"里谁来点发送、能不能用自动化工具，评估渠道资源时要算上业主时间（见 §1e）。

---

## 1. LinkedIn（个人号 + 公司页）

### a) 判断值不值得做的信号

1. 是 B2B，买家是岗位明确的人。卡片整套方法都标 `applies_to: b2b`。（依据：`cards/dm-linkedin/li-icp-offer-lists`，"An offer is essentially just understanding who it is that you want to work with"）
2. ICP 能分成 2–3 个人群，并且能在平台内筛出来（行业、岗位、地区）。（`li-icp-offer-lists`）
3. 现有线索里有多少来自 LinkedIn：Storylane 当年发现"20% 的管线来自 LinkedIn 但投入不够"，因此加码。（GTM10M 03："we were getting 20% of our pipeline from LinkedIn but weren’t investing enough there"）
4. 买家是否在这个池子里可见：RunEff 的"池塘理论"，只需要在自己的小圈子里成为最可见的专家，不必和大号竞争。（RunEff 23："Think of LinkedIn not as one ocean but as many ponds."）
5. 有人愿意出镜或署名：个人号的触达远高于公司页。Storylane 公司页帖子"200–300 次浏览，好的日子 1,000–3,000"，员工个人号通常更多。（GTM10M 10）
6. 客户是否能说出"一件事"定位：账号只围绕一个直接连着生意的方向说话。（`li-positioning-one-niche`）
7. 反面信号：Crestodina 认为社交平台带来的访问量被高估，LinkedIn 官方号 30 万粉丝分享他的文章只带来约 94 次访问；价值更多在建立关系和信任。（ContentDG 13："the traffic benefits are a bit overstated"）所以 LinkedIn 不应按"带多少流量"评估。
8. 网站流量够不够：RunEff 第 33 课启动付费放大的前提是"One LinkedIn post with 10+ engagements | LinkedIn Campaign Manager | 300+ monthly website visitors"；第 09 课："Add retargeting as soon as you have ~300+ website visitors."（这是付费放大的门槛，不是有机做法的门槛）

### b) 阈值、数字、基准

| 项 | 数字 | 来源和引语 |
|---|---|---|
| 发帖频率 | 每周约 3 条（周一三五）；讲者 li03 主张每天 1 条 | 卡片 `conflict-post-frequency`；li03 "really just posting once per day"。RunEff 23："With two or three posts a week plus intentional networking, messaging, and engagement"（见 §9 冲突） |
| 帖子长度 | 本库取 120–160 词（约 700–900 字符） | 卡片 `conflict-post-length`；RunEff 31 另说 LinkedIn 社交帖 "under 1300 characters" |
| 每天主动连接请求 | 约 20 个（免费号），付费号约 30；每月超过约 600 个会被标记 | 卡片 `li-connect-daily-limit`（li06、li04）；RunEff 25 另说每天 10–15（见 §9） |
| 带附言请求 | 免费号每周约 4–5 条 | `li-connect-daily-limit`（li06） |
| 接受别人的请求 | 每天可接 50–100 个 | `li-connect-daily-limit`（li03） |
| 业主护栏 | 每天 ≤40 个、待通过 ≤100、通过率 <20% 就停 | `li-owner-invite-guardrails`、周流程 W2、W3 |
| 跟进次数 | 最多三次、分三天；三次没回就停私信，改成只评论，约 3 个月后再来 | `conflict-followup-stop`，li05 "I've got a rule of three usually two" |
| 见效周期 | 结果按 30–90 天算；改资料页后约 60 天见变化 | `li-track-daily-numbers`；li05 "the fifth commandment of the 90-day rule"；li08 "over the next 60 days if you do it right" |
| 自己帖子的分析 | 少于 10 帖只描述，不下结论 | `li-owner-analytics-small-sample` |
| 格式 | 至少轮换三种；图文约占 60% | `li-format-mix`，li09 "should be built on a minimum of three different formats" |
| 评论名单 | 8–12 人，同一人每周 ≤2 次 | 日流程第 6 步（仅有业主规则卡 `li-owner-comment-limits`，课程没有给标准） |
| 发帖前互动 | 发帖前花 30 分钟在信息流里互动 | RunEff 24："spend 30 minutes before publishing engaging in your feed" |
| 资料页访客 | 每天看谁看过资料页，是暖线索来源 | `li-warm-triggers`，li03 "there's three types of triggers that a prospect will" |
| 邮件通讯（LinkedIn 内） | 已有 5,000–10,000 关注者的号，值得试 LinkedIn 通讯；一个案例首期订阅 1 万（讲者自述） | RunEff 27："if you have 5,000–10,000 followers" |
| LinkedIn 活动 | 每位讲者每周可邀请最多 1,000 位一度人脉 | RunEff 27："each speaker can invite up to 1,000 first-degree connections every week" |
| 引流到付费放大 | 初始预算 $10–20/天，2–3 周，不要早动 | RunEff 33："Start $10-20/day | 2-3 weeks duration | Automated bidding" |

### c) 起步做法与顺序（前 90 天）

以下综合卡片流程和 RunEff。频率采用本库已定的口径（卡片），其他讲者说法见 §9。

第 0 周（准备，不对外）
1. 定位：写下"一件事"，3 个左右主话题，每个能连到在卖的服务。（`li-positioning-one-niche`、`li-content-pillars-offer`）
2. 资料页体检：标题写"帮谁解决什么"，头像和横幅，关于栏，精选栏。（`li-profile-headline`、`li-profile-photo-banner`、`li-profile-about-featured`）
3. 定 2–3 个人群名单和各自话术。（`li-icp-offer-lists`）
4. 外联前资料页要像活跃用户：有近期帖子和评论。（`li-profile-active-member`，li02 "It's important that you look like an active member of the LinkedIn platform"）

第 1–4 周（建立可见度）
- 每周三条帖（周一三五），每条先定目标，再选支柱和格式；中心内容拆 4–6 条短帖分 4–6 周发。（日流程第 7 步、`li-post-goal-first`、`li-hub-and-spoke`）
- 每天按名单评论 ≤3 条，只写帖子里的事实或常识，不推销。（日流程第 6 步）
- 每天 ≤20 个连接请求；先发暖线索，再发评论过其帖的陌生人。（`li-connect-daily-limit`、`li-engage-before-connect`）
- 新连接的第一条私信：一句公开页面上的观察加一个开放问题，不推销、不约电话。（`li-dm-observation-question`）

第 5–8 周
- 跟进：最多三次，第二次换形式（约 30 秒语音或手机视频），第三次没回就改为只评论。（`li-followup-pattern-interrupt`、`conflict-followup-stop`）
- 每周记数字：发帖、评论、邀请、接受率、私信、回复、约到的通话。接受率 <20% 当周停发请求，回头检查人群选错没有。（周流程 W3）
- 把一次访谈或一份中心内容拆成多条素材：RunEff 24 说"one interview plus 30–40 minutes of post-work is enough for most individuals"。

第 9–13 周
- 满 10 条帖后做四块复盘（开头看展示量、正文看点赞、对话邀请看评论率、配图对比）。（`li-post-review-components`）
- 满 30 个对话后比较附言和跟进的效果，决定是否调整。（`conflict-connect-note`、`conflict-followup-stop`）
- 可选的付费放大：把已经有互动的有机帖加号召后做 Thought Leader Ads（RunEff 25、33）。前提是 §1a 第 8 条；是否做由业主定，预算按课程的 $10–20/天起步。

### d) 成功指标

- 主指标是"对话和询盘"，不是展示量或粉丝数。（`li-track-daily-numbers`，li09 "it's not about reach. It's about it starts with engagement"；`li-owner-analytics-small-sample`）
- 看 30–90 天内哪个来源（暖线索、名单、评论、帖子）带来对话和通话。（周流程 M5）
- 连接请求通过率 ≥20% 才继续；<20% 停。（周流程 W3）
- 业主账号连续 4 周按 20/天执行、没有警告且通过率 ≥20%，再由业主决定是否上调，不超过 40。（`conflict-connect-daily-volume`）
- RunEff 的附加信号：监控 ICP 匹配的资料页访客，是"underused hack"。（RunEff 25："monitor ICP-fit profile viewers"）
- 加码信号：某条有机帖互动好，就用付费放大；两到三周内不要提前优化（RunEff 33 "2-3 week rule"）。
- 停的信号：卡片没有给"整个渠道该砍掉"的标准；有的只是单项停止（通过率 <20% 停发请求、三次没回停私信）。整渠道的停止规则课程没给（推断：以 §9 的季度四桶复盘来判断）。

### e) 需要的资源

- 业主每天约 25–30 分钟（看、改、自己点发送）；发帖日约 30 分钟。（日流程"合计业主时间"）
- 业主需补真实经历、答"身份自查三问"、出镜录语音或视频（第二次跟进）。（日流程第 5、7 步）
- 不喜欢出镜就不要硬做视频，回到图文。（`li-format-mix`，li09）
- 工具：Sales Navigator 约每月 120 美元，买不买由业主定。（`li-icp-offer-lists`）
- 公司页：RunEff 里 LinkedIn 公司页不是重点，Storylane 说公司页互动很低、不值得做定制图。（GTM10M 10："company pages get low engagement — so low it’s not worth spending time on custom creatives"）

### f) 冲突

见 §9 的 1、2、3、4。

---

## 2. Facebook（主页 Page 和群 Group）

来源：Meta 的官方课。本批课程里没有 B2B 角度的 Facebook 方法，只有官方的功能和起步建议。

### a) 判断信号

- Page 与 Group 用途不同："consider using a Page for advertising and a group for two-way communication."（Meta `facebook-pages-groups/02`）
- 目标受众是否本来在 Facebook 的群和本地社区里；业务是本地或 C 端更适合（推断：Meta 的例子全是本地小企业，如园艺店、餐厅、柠檬小馆）。
- 有没有人能持续回应：Meta 的示例目标是"respond to any comments within an hour during business hours"（`facebook-pages-groups/08`）。
- B2B 买家是否在 Facebook 群里：GTM10M 03 把 Facebook 群列为 ICP 可能出没的地方之一，要先画图再判断（"List 10–20 places they could hang out."）。课程没给"哪类 ICP 适合 Facebook"的判断标准。

### b) 阈值与数字

| 项 | 数字 | 来源 |
|---|---|---|
| Page 起步节奏 | 每周发一次 | Meta `video-tutorials/01`："by posting once a week" |
| Page 洞察何时有用 | 至少 100 个赞 | 同上："Page insights are most useful for Pages with at least 100 likes." |
| 每周互动量 | 至少 15 次（发帖、回应、回评论） | `facebook-pages-groups/08`："aim for at least 15 engagements per week" |
| 回应时间 | 营业时间内一小时内回评论 | 同上 |
| 群的增长 | 从小群慢慢长，起步要花时间推动成员参与 | `facebook-pages-groups/02`："Many successful groups start out small and increase their membership gradually." |
| Page 简介 | 255 字符 | `facebook-pages-groups/01` |
| 封面图 | 851×315 像素、小于 100KB | 同上 |

### c) 起步做法

Page（第 1–2 周）
1. 建 Page 或打开专业模式；选至多 3 个类别；头像至少 320×320；加行动按钮（如 Message、Shop now）；填简介和联系方式；邀请现有好友点赞。（Meta `01`）
2. 每周至少发一条；发图片或视频加一点自己的口吻。（Meta `video-tutorials/01`）
3. 用 Meta Business Suite 排期。（同上，"use the schedule feature"）

Group（第 2–12 周）
1. 选公开或私密；群名带业务相关关键词，便于被搜到；写清描述和规则；置顶公告。（Meta `02`）
2. 先邀请已有的熟人，让他们早期参与；用 QR 码、Page 帖子带群。（Meta `02`）
3. 加 1–2 个版主；用 Admin Assist 设自动欢迎帖。（Meta `02`）
4. 用 Group Insights 看成员增长、最活跃的人、活跃时间，再调整发帖。（Meta `02`）

### d) 成功指标

- Meta 官方的度量：Page 洞察、群的"成员增长、核心贡献者、互动"。（`02`）
- 课程没有给"多少成员/多少互动算成功"的数字，也没有给"何时停"的标准。（空缺，不要编）
- 是否开始对话：Meta 设的目标是每周至少 15 次互动，以便启动对话。

### e) 资源

- 每周发帖加回评论的时间（推断）；有人 1 小时内回应。
- 群需要版主和规则。
- 业主配合：本库的业主规则"对外动作只出草稿"适用于社媒草稿（记忆里有"social drafts typed into site box via ego, never Enter/send"的做法）。

### f) 冲突

- 无直接冲突。注意 Meta 是平台方，建议偏向"多用工具"。

---

## 3. YouTube 与视频（长视频、短视频、Reels）

课程依据弱。本稿只收有依据的部分。

### a) 判断信号

- 要不要出镜：LinkedIn 卡片说"不喜欢出镜就不要硬做视频"。（`li-format-mix`，li09）
- 视频是否有可复用的主题：RunEff 24 的做法是做成系列。（"I created a from-scratch series: how to build a LinkedIn ad campaign. It became ~40 videos, a playlist, and a bundled lead magnet"）
- 受众是否在看视频：TikTok 官方说法是高质量视频的创作者平均累计观看时长高 72%，这是平台自己的说法。（TikTok `how-to-increase-engagement-on-tiktok/01`："high-quality creators outperform other creators by 72% in accumulated watch time per video view"）
- YouTube 作为搜索渠道的信号：GTM10M 03 列出买家会在"Google, YouTube, and now LLMs"搜索，仅作为列举。
- YouTube 本身的阈值（订阅数、更新频率、多久见效）：课程没给。

### b) 阈值与数字

| 项 | 数字 | 来源 |
|---|---|---|
| Reels 广告创意三条 | 9:16 竖屏、带声音、放在安全区内 | Meta `video-tutorials/05`："build 9:16 vertical videos" |
| Reel 开头 | 前 3 秒出现 logo，主要信息放在开头，时长限制 15 秒 | Meta `instagram-organic/02`："Limit the video to 15 seconds." |
| 录制和导出 | 1080p 或更高 | TikTok `how-to-increase-engagement/04`："Aim to record and export at 1080p or higher." |
| LinkedIn 手机视频 | 30–60 秒的自拍式 | 卡片 `li-format-mix`，li01 "share a quick selfie style video, 30 to 60 seconds filmed casually" |
| 视频上传 | 直接上传，不贴 YouTube 链接 | `li-post-no-external-link`，li09 |
| 一次访谈产出 | 一条长视频、博客、多条短片、图文帖、通讯，后期 30–40 分钟 | RunEff 24 |
| 工具产出 | 博客 1,200–1,800 词，社交帖 1,300 字符以下 | RunEff 31 页面 |

### c) 起步做法

1. 每周或隔周约一个固定的访谈或录制时间，录一次，拆多份。（RunEff 24："book a weekly or biweekly interview"）
2. 工具：Descript（按文字稿剪视频）、Zoom 或 Riverside 录制、ChatGPT 项目做结构化输出。（RunEff 24、31）
3. 起步时把录制拆成三层：长视频放 YouTube，短片放 YouTube Shorts 和 LinkedIn，文字稿变成博客和通讯。（RunEff 24）
4. 如果做竖屏短视频，按 TikTok 的每条前五秒开头钩子（见 §5）。

### d) 成功指标

- 课程只给了平台内数据的看法（TikTok 看平均观看时长、完播比例、点赞评论分享）。YouTube 没有指标。
- RunEff 把"视频 75% 观看者"作为再营销受众触发。（RunEff 33："Video 75% viewers"）

### e) 资源

- 出镜的人、录制设备（TikTok 说不需要昂贵设备，窗边光源加稳定手机即可：TikTok `how-to-increase-engagement/04`）、剪辑工具、后期 30–40 分钟。
- 业主配合：录制访谈。

### f) 冲突

- 无。

---

## 4. Instagram

来源：Meta 官方课 `instagram-organic`。

### a) 判断信号

- 受众偏视觉和 C 端或本地商业：课程例子是园艺店、餐厅、美食。（推断）
- 有没有素材：照片、产品、幕后、客户故事。Meta 列了四类内容：教育、灵感、社会认同、幕后。（`instagram-organic/01`）
- 是否有人长期维护：Meta 要求"Set a schedule you can maintain."
- B2B 客户是否适合：课程没给判断标准。

### b) 阈值与数字

| 项 | 数字 | 来源 |
|---|---|---|
| 最低发帖频率 | 每周至少 3 次 | Meta `03`："Post at least 3 times a week to maintain an active online presence." |
| 示例节奏 | Feed 每周 2 条、Stories 每周 3 天、Reels 每周 1 条 | Meta `01`："Post in Feed twice a week, Stories three days a week and Reels once a week" |
| 内容主题数 | 3–5 个 | Meta `01`："Pick 3–5 themes you can post about often." |
| 每周复盘时间 | 20 分钟 | Meta `01`："Block 20 minutes each week to check results" |
| Stories 每天条数 | 3–7 段（"许多企业发现"）；同一课另一处说没有唯一正确的数字 | Meta `05`："3 to 7 story segments per day"，并见 §9 |
| 话题标签 | 3–5 个 | Meta `02`："Add 3 to 5 hashtags that relate to your business" |
| 4-1-1 规则 | 每 6 条里：4 条教育或娱乐、1 条软推广、1 条直接推广 | Meta `02` |
| 5-3-2 规则 | 每 10 条里：5 条他人内容、3 条原创、2 条个人或有趣 | Meta `02` |
| 直播排期 | 可提前 1 小时到 90 天 | Meta `07`："You can schedule a live video from 1 hour up to 90 days in advance." |
| Reels | 可被非关注者看到，所以适合拉新 | Meta `04`："reels can be seen by people who don't follow you" |
| 洞察示例 | 90 天里触达账号 80% 是关注者、20% 是非关注者（示例，不是基准） | Meta `09` |

### c) 起步做法（前 90 天）

第 0 周：写一页内容计划：一个主目标加一个辅助目标、受众、3–5 个主题、声音和风格、节奏、复盘方式。（Meta `01`）
第 1–4 周：先按 Meta 的示例节奏起步（Feed 每周 2、Stories 每周 3 天、Reels 每周 1），周一促销、周三技巧、周六新品是 Meta 的举例。（`01`）
- 开通专业账号，资料页放网站链接，并在邮件签名、网站、包装上放账号。（Meta `03`："Share your account handle offline"）
- 每周 20 分钟看一次数据，更新下周内容。
第 5–12 周：增加到每周至少 3 次；做 1–2 次直播，提前排期并推广；关注同行和本地账号，评论互动。（Meta `03`、`07`）

### d) 成功指标

- Meta 建议的复盘指标：触达和观看（认知）、评论收藏分享回复（兴趣）、主页访问网站点击私信（意图）。（`01`）
- 课程没有给"多少粉丝或互动率算达标"。也没有"何时停"的标准。（空缺）
- Stories：每周看，丢掉持续低观看和低互动的内容类型、时间和话题。（Meta `05`）

### e) 资源

- 拍摄和剪辑：手机即可（Meta `04` 说"just your smartphone"）；Reels 要剪辑；客户配合提供产品和故事。
- 每周内容制作时间（课程没给小时数，推断）。

### f) 冲突

- Stories 每天条数，见 §9。

---

## 5. TikTok

来源：TikTok Creator Academy 官方文章。

### a) 判断信号

- 能否出镜或稳定做视频：TikTok 的方法全部基于持续创作。
- 受众是否在 TikTok：官方课没有给判断标准。
- 账号类型：品牌、门店、服务选 Business 账号；Creator Rewards 只给 Personal 账号。（TikTok `getting-started-on-tiktok/06`："Exclusively for Personal Account holders"）
- 有没有明确细分：官方第一步是定位。（TikTok `how-to-increase-engagement/04`："I create [content] for [audience] who want [value]."）
- 推荐机制：TikTok 说推荐系统看你观看、点赞、评论、保存等行为来推内容。（`increase-your-engagement-on-tiktok/03`）

### b) 阈值与数字

| 项 | 数字 | 来源 |
|---|---|---|
| 开头 | 前五秒要抓人 | TikTok `increase-your-engagement/10`："Hook your viewers in the first five seconds of your video" |
| 频率 | 没有固定数字，选可持续的 | TikTok `how-to-increase-engagement/04`："Consistency doesn’t have to mean posting every day." |
| 第一轮循环 | 用接下来的三个视频点子走一遍 | 同上："Work through it with your next three video ideas" |
| 测试节奏 | 试几周再调整 | 同上："Test that rhythm for a few weeks and adjust." |
| 分析 | 一次只改一项：一个保持、一个测试、一个改 | 同上："pick one thing to repeat, one to test, one to change" |
| 结论 | 看多条视频的规律，不凭单条 | 同上："Look for patterns across several posts before drawing a conclusion." |
| 清晰度 | 1080p 或更高 | 同上 |
| Creator Rewards | 时长超过 1 分钟的原创高质量内容 | `getting-started-on-tiktok/06`："posting high-quality, original content over 1 minute long" |
| 高质量内容的效果 | 累计观看时长高 72%（平台自述） | `how-to-increase-engagement/01` |

### c) 起步做法

第 1 周：写一句定位；选三个点子并为每个写一句"观众得到什么"；开通 Business 账号并加业务信息。（`how-to-increase-engagement/04`、`getting-started/06`）
第 2–4 周：按五步循环做 3 条视频：
1. 决定你以什么出名。
2. 选三个值得看的点子（解决问题、教学、挑战假设、故事、系列、回答观众问题）。
3. 做到容易看：画面、声音、取景、字幕、节奏，开头先给结果或问题。
4. 发布后读评论，找重复出现的问题当下一条素材。
5. 对比几条视频的平均观看时长、完播比例、点赞评论分享，选一个要改的地方。
第 5–12 周：按自己能维持的节奏继续，用同一格式做系列；用评论回复视频；继续循环。

### d) 成功指标

- 官方看平均观看时长、完播比例、点赞评论分享、观众离开的时间点。（`how-to-increase-engagement/04`）
- 课程没有给"多少播放算起量"或"多久无效就停"。（空缺）

### e) 资源

- 出镜或配音的人；手机三脚架和窗边光；字幕和剪辑（CapCut 在课程里被推荐）；评论回复时间。（TikTok 各篇）

### f) 冲突

- 无。注意此渠道的课程全部是平台方的内容。

---

## 6. X（Twitter）、Reddit 与社区

课程依据弱。只列有依据的点。

### X
- 判断：没有专门课。RunEff 09："your organic channel could be Twitter/X, YouTube, or Facebook—ideally founder-led or fueled by a subject-matter expert."
- 数据点：Crestodina 一篇文章被约 100 万粉丝的官方 Twitter 号转发，只带来 160 次访问。（ContentDG 13，转述：Crestodina 讲者给出的访问量是 160）
- 结论：课程不支持把 X 当流量渠道，可作关系和研究用。

### Reddit
- 没有专门课。课程里的相关点：
  - GTM10M 03：Reddit 属于"ICP 可能出没"清单，要画图后再判断。
  - BBC 02：找社区背后的人，"Then when you say find the people behind the channels, are you referring to people like the moderators or some subreddits as an example? Yes, exactly"（此为学员问答，讲者回答"是的，版主"）。
  - BBC 08：社区监控的做法"list 5 keywords, 3 communities, and one daily scan habit"。
  - GTM10M 07：Storylane 在 Google 广告扩不动后试过 Reddit 广告、YouTube、Bing。
- 阈值：课程没给。

### 社区（Slack、Facebook 群、Exit Five 之类）
- 判断：选"pick where your ICP shows up weekly, and you can name the owner"。（BBC 08）
- 做法：BBC 08 要求选一个主栖息地加两个"who"，每个"who"给一个增值（教一段 10 分钟内容、拆解他们的落地页、介绍嘉宾、给一个数据点、给可直接发布的提纲）。
- RunEff 09 的第六阶段：把社区放在成熟期，"funnel people into those communities for durable, low-cost nurture"（逐字："funnel people into those communities for durable, low-cost nurture"）。
- 受众研究：BBC 08 附有"Prompt - Audience Research"资源，但本批没有正文。

---

## 7. 邮件和通讯（Email、Newsletter）

来源：EmailCXL（B2B/通用）、Klaviyo（电商）、RunEff（LinkedIn 通讯）。

### a) 判断信号

- 有没有已经给了许可的人群：邮件的优势是"everyone on this list already asked for marketing from us"（EmailCXL 01，逐字）。如果没有名单，先解决名单增长，不是先写邮件。
- 自有渠道：EmailCXL 01 说邮箱是自己拥有的联系方式，不依赖平台。（"you own a database of customers or prospects"）
- 是否有复购、复访、周期性需求：Klaviyo 的结构（欢迎、弃购、召回）按购买生命周期设计，适合电商；EmailCXL 的 B2B 部分是线索培育序列。
- 业务能否承接线索：EmailCXL 07 说 B2B 填表后要先有培育序列再开线索表单，"you better make sure that's in place before you launch the lead form"（逐字）。
- 反面信号：买名单。EmailCXL 08："Don't buy email lists."（含案例：花 $25,000，开信率 9%，退信 12%，真实点击只有 4 次、没有转化）。
- 多渠道：Klaviyo 说"audience"不只邮件，还有短信、WhatsApp、推送。（Klaviyo `grow-your-list-with-proven-strategies`）

### b) 阈值与数字

| 项 | 数字 | 来源 |
|---|---|---|
| 最低发送频率 | 至少每 30 天发一次 | EmailCXL 07："sending at least once a month is good for technical reasons" |
| 投诉率 | 应低于 0.1% | EmailCXL 09："your complaint rate should be less than 0.1%" |
| 沉睡订阅者 | 超过一年没开没点；占名单约 30–40%（讲者经验） | EmailCXL 07："30, maybe even 40% of your list" |
| 重新激活活动效果 | 约 5% 重新激活，1–2% 退订，其余应移除 | EmailCXL 12："reactivate maybe 5% of your list and maybe unsubscribe one or 2%" |
| 主题行 | 约 40% 的打开取决于主题行，另外 20–40% 取决于发件人 | EmailCXL 01："40% of whether or not somebody opens your email is the subject line" |
| 欢迎邮件 | 通常是互动最高的邮件之一，可做成系列 | EmailCXL 07："Your welcome e mail is likely to be one of your most engaged with e mails" |
| ROI | 页面简介说每投入 $1 回报 $20+；讲者口述是 $2,200（疑为转写误差，见 §9） | EmailCXL `_course_overview`："$20+ for every $1 you invest" |
| 发送频率爬坡 | 用 30 或 60 天逐步升到每周 1–3 次 | Klaviyo `let-engagement-drive-your-sending-strategy`："Steadily increase your sending cadence over the course of 30 or 60 days" |
| 停发恢复 | 停超过 30 天可能要重新养发件域 | 同上："go dark for 30 days or more" |
| 活动类型节奏 | 轻内容 1–2 次/月；带流量活动约 2 次/月；促销每周 | Klaviyo `getting-started-with-campaigns/02`："Send these campaigns 1-2 times per month." |
| 表单数 | 网站至少 2 个注册表单（一个弹窗、一个页脚内嵌） | Klaviyo `best-practices-for-sign-up-forms`："Publish at least 2 sign-up forms on your website" |
| 表单字段 | 移动端 1–3 个输入框 | 同上："Aim for 1 to 3 input fields" |
| 双重确认 | 所有邮件名单开启 | Klaviyo `grow-your-list...`："Use double-opt in for all email lists." |
| 三个基础自动流 | 欢迎、弃购、召回 | Klaviyo `best-practices-for-flows`："Launch 3 essential flows" |
| 流内邮件间隔 | 至少 1 天 | 同上："At a minimum, include a 1-day delay between emails" |
| 基准可用门槛 | 至少发过 25 封邮件（6 个月内） | Klaviyo `compare-your-performance-with-benchmarks`："sent at least 25 emails in the last 6 months" |
| LinkedIn 通讯 | 5,000–10,000 关注者值得试 | RunEff 27 |

### c) 起步做法

第 0 周（准备）
1. 合规：不买名单；表单文字明确许可；要双重确认和隐私政策链接。（EmailCXL 02、08；Klaviyo `best-practices-for-sign-up-forms`）
2. 技术：发件域、退订、硬退信自动移除、投诉当作退订。（EmailCXL 03、07）
3. 先建欢迎序列，再开表单。（EmailCXL 07；Klaviyo `anatomy-of-a-flow-welcome-series`）
第 1–4 周
1. 上线 2 个表单（弹窗和页脚）。（Klaviyo）
2. 自动流上线：欢迎、弃购、召回（电商）；B2B 线索培育至少几封，第一天先发一封，第三天如果销售没联系上再发一封。（EmailCXL 07）
第 5–12 周
1. 每月至少发一次活动邮件；按 30–60 天逐步增加到每周 1–3 次。（EmailCXL 07；Klaviyo）
2. 做一次沉睡订阅者三封重新激活（先问想看什么、再确认是否保留、最后告别），没响应的移除。（EmailCXL 07）
3. 做月度报告：表格加图，写"为什么发生、做什么"。（EmailCXL 13）
4. 用社媒和线下带注册：表单与广告创意一致。（EmailCXL 10："it should match the exact content that we're sending in e mail"）

### d) 成功指标

- 名单增长率相对平均值（EmailCXL 13 的月报例子：增长 +2%，目标 4%）。
- 开信率、点击率；复购收入（Klaviyo）；投诉率 <0.1%；各流的转化。
- 加码：活动在用户已有过购买或已有互动后提升（EmailCXL 11："80% of our conversions from this campaign came from those who had previous order data driving the content"，逐字摘取：That 80% of our conversions from this campaign came from those who had previous order data driving the content of their e mails）。
- 停或缩：沉睡人群移除；Klaviyo 的基准状态：低于同行第 25 百分位算 Poor。
- 课程没有给"名单多大才值得做通讯"的人数阈值，也没有给 B2B 的转化率基准。（空缺，不要编）

### e) 资源

- 邮件平台（如 Klaviyo）、设计和文案、表单挂在网站；客户需配合提供网站修改权限和优惠或资料。
- 邮件可以在一小时内做出一封（EmailCXL 01，讲者自述："I can make an email like the one on the screen in an hour. Maybe."）。

### f) 冲突

见 §9 的 7、8。

---

## 8. 合作、转介绍、代言人与借势

### 8.1 合作（Partner）

#### a) 判断信号
- 对方是否互补且不竞争、受众相同。（PartnerMkt 05："a good partner is often a complimentary solution for a non-competitive business."）
- 对方成熟又在成长，能执行复杂活动。（PartnerMkt 05 的"sweet spot"说法）
- 工作风格和长期愿景一致。（PartnerMkt 05："Long-term should always be the goal of partnerships."）
- 反面信号：对方销售乱撒网；做不到每周或每月例行沟通；做不到承诺。（PartnerMkt 02）
- 可评分：用合作伙伴评分表（规模、成立年限、权威、产品、品牌）。（PartnerMkt 02："score partner opportunities as well as current partners"，附 `_sheet_*.xlsx`，我没读表格文件）

#### b) 阈值与数字
- 课程几乎没有数字阈值。唯一的是评分示例，一个分析公司得 80 分最高。（PartnerMkt 02，示例）
- 常见合作形式五类：内容、直接响应（邮件）、活动、激励与项目（分成、折扣、打包）、任何与伙伴一起做的事。（PartnerMkt 05）
- 大伙伴适合每季或每半年做一个大活动。（PartnerMkt 02：拥有大名单的大伙伴"large roster of content and marketing they want to do for each quarter"）
- 联合营销 + B2B 机构流量放大：BBC 02 例子"summer school of data / AI"这种与 SaaS 工具共办。

#### c) 起步做法
1. 研究：定义什么样的伙伴，写评分表。
2. 谈判：对齐目标，评估匹配度，建议签合同（PartnerMkt 05 的四阶段：研究、谈判、入驻、发展）。
3. 入驻：定 KPI、分享素材和数据、对齐计划。
4. 发展：每周、每月或每季度例行沟通；做活动；回顾表现。
5. 活动用框架填表：伙伴、目的、故事、渠道和战术、激励。（PartnerMkt 05）
6. 对每次合作要问"win-win-win"：我方、伙伴、客户都得益。
7. 第一次通话就谈"下个月几个活动、明年多少收入"是成熟项目才做的事。（PartnerMkt 02，大意）
8. 内容合作的低成本入口：给文章约稿专家引语；五人五问做综述。（ContentDG 14："Five people, five questions, copy and paste, make a round up"）

#### d) 成功指标
- 由 KPI 和例行回顾决定；课程没给具体数字。（空缺）
- 季度度量：Storylane 每三到六个月复盘一次渠道组合，分四桶：Scaling bets、Fatigued bets、Wasted time、New ideas。（GTM10M 07："block one hour every quarter with your team"）

#### e) 资源
- 合作伙伴营销的负责人时间；销售团队配合；合同模板；合伙人例会。（PartnerMkt 04、05）
- 缺点：高度依赖伙伴、活动规划复杂、管理成本。（PartnerMkt 05："it's highly dependent on the partner"）

### 8.2 转介绍（Referral）

#### a) 判断信号
- 价值和体验够强，有"raving fans"。（Referral："You need to have raving fans to refer."）
- 客户基数足够大，能产生动量。
- 产品价格较低、容易解释：低价更容易推荐，复杂产品难解释。（Referral："a lower product cost tends to work better."）
- 复杂、高价、多人决策的 B2B（如建筑项目）不适合做转介绍循环，只能做到让推荐变容易。（Referral 例子）
- 判断前要用数据算病毒系数（见 b）。
- 注意：课程强调该渠道"isn't relevant for every single business"。

#### b) 阈值与数字
| 项 | 数字 | 来源 |
|---|---|---|
| 病毒系数 | 被推荐新客数 ÷ 现有客户数；大于 1 理想；小于 1 也有价值但循环会变慢 | Referral："Of course, the ideal is more than one." |
| 示例 | 10,000 客户、3,000 被推荐 → 系数 0.3；放大因子 1/(1−0.3)=1.429；潜力 = 10,000×1.429−10,000≈4,290 | Referral |
| 信任度 | 92%（Referral 讲者）或 86%（Klaviyo）的人信任推荐胜过广告；Klaviyo 另说只有 2% 信任在线广告 | Referral："92% of customers trust recommendations from others more than direct messaging"；Klaviyo `set-up-a-referral-program...` 同类说法 |
| 分级奖励 | 只有人们自然会推荐多于一个人时才有效 | Referral："the natural behavior needs to be that you refer more than one" |
| 案例 | Harry's 77% 的 10 万以上邮件名单来自推荐（讲者自述） | Referral："77% of their 100,000 plus e mail lists came through referrals" |
| 三个 KPI | 病毒系数、被推荐人转化率、被推荐客户留存率 | Referral |

#### c) 起步做法
1. 第 0 步：先确认价值和体验，再算系数。有现有客户的，用购买后问卷（"怎么听说我们"）或客户调查来估算现在已经有多少推荐。
2. 调查：只向已用过一段时间的客户发；问"你以前推荐过谁、推荐了多少"，而不是"你会不会推荐"。（Referral："what people say they do and actually do may differ"）
3. 访谈：几个访谈补深，问他们是怎么说的、对方有什么疑虑、什么会让他们多推荐。
4. 设计循环：自然口碑、人工奖励循环或产品内循环；可选机制有无奖励、社会地位、双边、里程碑、预发布、抽奖、优惠券、排行榜、VIP、给予型。
5. 上线并测试；优化三个 KPI；多次沟通、降低摩擦，试不同措辞（金额还是百分比）。
6. 案例提示：给予型（送出两周而不是各得一周）能降低风险，推荐更多。（Referral，BetterHelp 例子）

#### d) 成功指标
- 病毒系数；被推荐人转化率；被推荐客户留存；被推荐渠道的销售占总销售的百分比（"look at percentage … not absolute amount"）。
- 课程没有给"多久见效"和"何时停"的数字。Referral 只说"usually not the first setup that works"（"It is usually not the first setup that works."）

#### e) 资源
- 客户调查和访谈时间；奖励预算；落地页和分享素材；用于解释产品的工具（如短视频）。
- 初期启动需要内部团队先推荐一批人。（Referral，Harry's 是"full team effort"）

### 8.3 代言人（Ambassador）、员工代言、影响者

来源：GTM10M 08、09、10（写本文件时 b2b-ambassador 目录还空；现已有文字稿），加上 BBC 02。

#### a) 判断信号
- 品类是否适合：需要有人在这个领域有受众并谈论。"In some categories — like home services — this won’t work."（GTM10M 08，逐字：In some categories — like home services — this won’t work.）
- 买家是否信同行推荐：Storylane 的需求数据里买家会提到影响者或同事推荐。（GTM10M 08）
- 内部有没有愿意署名的人：领导、已经在发帖的人、面向客户的团队最容易起效。（GTM10M 10）
- 是否有人能做内容支持（代写或访谈）。（GTM10M 10、BBC 02）
- 反面：Crestodina 主张不付费的有机合作，认为付费影响者其实就是广告，见 §9。

#### b) 阈值与数字

| 项 | 数字 | 来源 |
|---|---|---|
| 影响者粉丝量 | 甜点区 5K–100K；低于 3K 触达太小，高于 100K CPM 飙升 | GTM10M 09："Our sweet spot is 5K to 100K followers." |
| 试用期 | 3 个月，1 个月不行 | GTM10M 09："We run all new influencers through a three-month pilot." |
| 单条价格 | $250–$2,000，平均先 $1,500 后降到约 $950；经验规则每 1 万粉丝 $500 并不可靠 | GTM10M 09："We pay anywhere from $250 to $2,000 per post" |
| 起效时间 | 5–6 个月；当 R&D 渠道，预算承诺 6–12 个月 | GTM10M 09："Influencers take 5–6 months to show if it’s working." |
| CPM | 最好月份 $3–7，平均约 $30；LinkedIn 广告平均 $100–110 | GTM10M 08 |
| 影响者回复率 | 2/10 升到约 6/10 | GTM10M 09 |
| 员工计划规模 | 约 50 人里 17 人活跃，566 条帖，46,000 次互动，约 360 万浏览（讲者自述） | GTM10M 10 |
| 80/20 | 2–3 人驱动大部分展示，把 80% 支持时间给他们 | GTM10M 10："In any team, 2–3 people will drive most impressions." |
| 触达评估 | 400 次展示只要来自 ICP 就行 | GTM10M 10："Even 400 impressions is fine if they come from your ICP." |
| 影响者预算占比 | Storylane 总预算 300 万里广告 120 万、影响者约 50 万（大公司数字，课程里只作规模参照） | GTM10M 08 |

#### c) 起步做法
员工代言（第 1–12 周）
1. 找愿意的人举手，不强制。（BBC 02："don't make it mandatory for everyone let people raise their hand"）
2. 给想法、访谈他们、帮他们写初稿，避免白纸。（BBC 02）
3. 领导带头，公开晒早期成果；用排行榜和小竞赛。（BBC 02、GTM10M 10）
4. 发什么：产品发布、活动、个人洞察、通话学到的东西、幕后、行业反应、文化帖。避免功能清单。（GTM10M 10）
影响者（第 1–12 周先试）
1. 先看品类是否有创作者。
2. 先招已经在标记你的客户（Version 1）。Storylane 的结论是客户当代言人不等于有影响力，5–6 个月后关掉，改招真正有受众的创作者。（GTM10M 08："advocacy doesn’t always equal influence."）
3. 选活跃、持续发帖、有自己的观点、没有过度商业化的创作者；要求对方先说出已有的点子。（GTM10M 09）
4. 合同写清：内容归属、广告使用权、互动期望、交付物、试用期。（GTM10M 09）
5. 三个月试用后决定是否续约。

#### d) 成功指标
- 展示量（首要）、CPM、Demo 表单里"怎么听说我们"的开放文字、品牌搜索峰值、线下"到处看到你"的反馈。（GTM10M 08、09）
- 员工计划：活跃人数、人均帖数、总展示和互动、粉丝增长。（GTM10M 10）
- 看三个月的整体趋势，不看单条帖。（GTM10M 09）
- 停：试用三个月没起色就停。

#### e) 资源
- 预算（影响者按条付费）、合同、一个专人做代写和审稿、内部互动工具（排行榜）、领导带头。（GTM10M 09、10）
- BBC 02 的提醒：员工做个人品牌，目的是帮他们成长（网络、受众、声誉），而不只是为公司。（"help them to develop their network, their audience, their reputation"，大意）
- 对本项目的现实性（推断）：中小客户通常没有 5 万美元以上的预算和多人团队，员工代言和有机合作比付费影响者更现实。

### 8.4 借势（Borrowed attention）

来源：BBC（Borrow-Brand-Control 框架）。

#### a) 判断信号
- 网站流量和搜索在下降、买家不再访问网站：BBC 01 的前提，"how to grow a pipeline ... when a lot of people are not really visiting our site anymore"（大意转述）。
- ICP 是否有可以借的受众：播客、通讯、社区、活动。BBC 08 的选择规则："pick where your ICP shows up weekly, and you can name the owner."
- 是否有可交换的价值：能教东西、拆解、介绍嘉宾、给数据点。（BBC 08）
- 画图法：列出 ICP 能出没的 10–20 个地方，标出自己哪里可见、哪里没有。（GTM10M 03："List 10–20 places they could hang out."）

#### b) 阈值与数字
- 主栖息地 1 个，"who"2 个，每个 who 1 个增值。
- 触发器行动表：4 招（社区监控、合作、广告、品牌观点推送）；社区监控 5 个关键词、3 个社区、每天一次扫描；合作列 3 个伙伴；广告写 2 个触发相关创意。（BBC 08）
- 三类触发：预期的、意外的、周期的。（BBC 07）
- 触发器和痛点不同。（BBC 07："Triggers are not pain points"）
- 没有流量或转化阈值。

#### c) 起步做法
1. 借：选一个主栖息地（一个播客、通讯、社区或活动）和两个"who"，各写一个增值。（BBC 08 Step 1）
2. 联系人先从团队成员而非最忙的创始人开始，先帮一个小忙。（BBC 02，学员问答中讲者回答：先找社区团队里的一位聊聊）
3. 联合营销：不要对自己的受众太吝啬。（BBC 02："Don't be so precious about your own audience"，逐字取自 "don't be so precious about your own audience"）
4. 品牌：一个"小东西"和一个"负空间"方向，只发一个看得见的改动，先发在 ICP 最常看的三个位置。（BBC 08 Step 2）
5. 控制：选一条 CHIPS 观点线，写 3–5 个表达，放进三个最重要的素材。（BBC 08 Step 3）
6. 触发：选一个触发，填 4 招表。（BBC 08 Step 4）
7. 检查：每行都要有真实的地点、负责人、本周可做的第一步。如果写成"多做内容"就重写。（BBC 08 Step 5）

#### d) 成功指标
- 课程没有给数值指标。BBC 的交付物是一页行动计划。

#### e) 资源
- 时间和关系；增值内容；有人愿意说话；AI 辅助工具（POV Maker、Trigger-to-Channel，在资源列表里，本批没有正文）。

---

## 9. 课程之间的冲突与矛盾

| # | 主题 | 一边 | 另一边 | 本稿处理 |
|---|---|---|---|---|
| 1 | LinkedIn 发帖频率 | 卡片 li03："really just posting once per day"；RunEff 23 说"If you have 500 connections and post twice a day"也能成为最可见的人 | RunEff 23 又说"two or three posts a week"；RunEff 24"post three times a week"；本库业主流程周一三五 | 卡片 `conflict-post-frequency` 已按业主流程取每周三条；10 帖后再讨论加量 |
| 2 | LinkedIn 每日连接请求 | li06、li04：约 20/天；li03：约 40/天；RunEff 23 讲者自己早期每天 50（做求职时） | RunEff 23 又说"say ten a day"；RunEff 25 说"10–15 targeted"；业主上限 40 | 卡片 `conflict-connect-daily-volume` 取 20；RunEff 的 10–15 更保守，新号可从 10 起 |
| 3 | LinkedIn 帖子长度 | li09：700–900 字符；业主检查：120–220 词 | RunEff 31："under 1300 characters" | 卡片 `conflict-post-length` 取 120–160 词，在 li09 区间内；RunEff 的 1300 字符是上限 |
| 4 | 自动化 | li04、li06 讲者主张自动化 | li03、li05 主张手动；业主规则禁止 | 业主规则优先（`conflict-automation`）；RunEff 24 推荐的 Use Aware、Amplify 只用于整理动态，不发送 |
| 5 | 社交平台的价值 | Crestodina（ContentDG 13）：流量被高估，价值在网络和关系，LinkedIn 30 万粉丝官方号只带来 94 次访问 | Storylane（GTM10M 10）：LinkedIn 带来超过一半管线；GTM10M 03："20% of our pipeline from LinkedIn" | 两者口径不同：一个看站内导流，一个看管线归因（"怎么听说我们"）。评估社媒不能只看网站流量，建议用"怎么听说我们"和对话数量 |
| 6 | 付费影响者 | Crestodina："Paid influence marketing is advertising"，他只做有机合作 | Storylane 每条付 $250–2,000 | 两条路线并存；预算小的客户先用 Crestodina 的有机合作（约稿专家引语、综述），预算够再考虑 Storylane 的试用 |
| 7 | 邮件 ROI | EmailCXL 简介："$20+ for every $1 you invest" | 同课讲者口述"$2,200 for every $1" | 疑是转写错误，两个数都不引为基准 |
| 8 | 邮件频率 | EmailCXL：至少每月一次（出于技术原因） | Klaviyo：逐步升到每周 1–3 次；活动类型各自的节奏（1–2 次/月至每周） | 起步用"至少每月"，逐步爬坡；Klaviyo 是电商，B2B 不要照搬每周促销 |
| 9 | Stories 每天几条 | Meta `05`："3 to 7 story segments per day" | 同一课："There's no single right number." | 3–7 当作起步参考，不是硬阈值 |
| 10 | 转介绍信任数据 | Referral："92% of customers trust recommendations..." | Klaviyo："86% of people trust personal referrals, compared to just 2% who trust online ads." | 都是引用的二手统计，口径不同，不要在客户文案里用 |
| 11 | 话题标签 | LinkedIn li08："do you recommend using hashtags? No." | Instagram Meta `02`："Add 3 to 5 hashtags" | 平台不同，各自按各平台做，并不矛盾 |
| 12 | 见效周期 | LinkedIn 30–90 天（li05） | 影响者 5–6 个月（GTM10M 09）；SEO 12–18 个月（同） | 评估时按渠道分别设复盘点，不要统一 90 天 |

---

## 10. 渠道选择方法（跨渠道，供可行性研究用）

这是课程给的"怎么挑渠道"方法，可用于打分框架。

1. 先问"ICP 在哪儿"，不是"用什么渠道"。（GTM10M 03："The better question is: where does my ICP spend time?"）
2. 画图：列 10–20 个 ICP 可能出没的地方（搜索、社区、内容、播客、线下、LLM），标出自己哪里可见、哪里没有，再按"当前现实和团队、收入、预算"排序。（GTM10M 03 "ICP Hangout Hero"）
3. 起步次序：RunEff 09 第一阶段对"几乎所有公司"：SEO、付费搜索、一个有机渠道（LinkedIn 或 X、YouTube、Facebook），并说"If I had to pick one starting point, I’d begin with organic: it costs time, not budget."（逐字摘取）。
4. 先保护温暖受众，再投新渠道：RunEff 06 的优先序：已有客户和管线 → 中部漏斗访客 → 付费搜索受众 → 冷受众。
5. 有没有内部技能：GTM10M 07："do you have the internal skills to run a channel?"（逐字：Another factor: do you have the internal skills to run a channel?）
6. 每三到六个月复盘，分四桶：Scaling bets、Fatigued bets、Wasted time、New ideas，每次一两个新试验。（GTM10M 07）
7. 社媒渠道看数据：在 GA4 里按来源看参与度和关键事件率，高的加码，低的接受局限（ContentDG 21："those are the ones where we should really be doubling down"，另有"lots of social media networks, that really are like zero click environments"）。
8. 付费再营销的两个核心指标是受众渗透率和频率；如果跑了四个月渗透率还只有 14%，说明这群人不在这个平台上。（RunEff 10，大意）

---

## 11. 给可行性研究打分的建议维度（均来自上面的课程信号，勿加课程之外的）

| 渠道 | 能从课程里取到的"打分信号" | 缺口（需要标"课程依据不足"） |
|---|---|---|
| LinkedIn | B2B、岗位明确、ICP 可筛、有人出镜或署名、现有管线中 LinkedIn 占比、网站流量（付费放大前 300+/月）| 整渠道何时砍 |
| Facebook Page/Group | 本地或社区型、能一小时内回应、有版主 | B2B 适用判断、成功阈值、何时停 |
| Instagram | 视觉素材、能每周 ≥3 次、本地或 C 端 | 互动率基准、何时停 |
| TikTok | 能出镜、能做系列、有明确细分 | 受众是否在这、播放阈值、何时停 |
| YouTube/视频 | 能出镜、能做系列、一次录制多拆 | 基本所有阈值 |
| X / Reddit | 只作"ICP 出没清单"项；社区需有名字和负责人 | 基本所有阈值 |
| 邮件 | 有许可名单、有欢迎序列、能承接线索、合规 | 名单规模下限、B2B 转化基准 |
| 合作 | 互补不竞争、同受众、长期愿景、有人维护 | 数字阈值 |
| 转介绍 | 价值强、有粉丝、低价易解释、先算病毒系数 | 何时停 |
| 代言人/员工 | 品类有创作者、内部有人愿意、有预算和专人 | 小预算情形（课程只给了大公司案例） |
| 借势 | ICP 每周出现的栖息地、能说出负责人、有可给的增值 | 数值指标 |
