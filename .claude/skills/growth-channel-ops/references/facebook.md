---
handbook: facebook
channels: [facebook_groups, facebook_page]
written: 2026-12-11
skeleton: 2026-12-13
basis_facebook_groups: [课程, 课程, 部分课程, 部分课程, 课程, 课程, 部分课程, 部分课程, 部分课程, 部分课程, 部分课程, 课程, 部分课程, 部分课程, 没有课]
basis_facebook_page: [课程, 课程, 部分课程, 部分课程, 课程, 课程, 部分课程, 部分课程, 部分课程, 部分课程, 部分课程, 课程, 部分课程, 部分课程, 没有课]
---

# Facebook 运营（群 + 主页）课程笔记：执行手册依据

写于 2026-12-11。内部笔记，不是客户报告。只读课程、业主技能和 KB，没联网、没开浏览器。2026-12-13 按 growth-channel-ops 的 15 节骨架补了下面的对照表和第 2、9、10、11、13 节的做法，正文引语改成 `tools/quote_check.py` 认的写法（117 条重核通过）。

## 骨架对照（15 节，2026-12-13）

写单渠道方案时按这张表找做法。群（`facebook_groups`）和主页（`facebook_page`）各出一份方案，同一节分开写。front matter 的 `basis_<channel_id>` 按 1–15 节记依据强弱。

| # | 小节 | 依据 | 本手册哪里 | 补充做法和出处 |
|---|---|---|---|---|
| 1 | 结论和角色 | 课程 | 第 1 节 | 群和主页在可行性量表里都是品牌渠道，指标和增长渠道分开：`growth-strategy/26 "Brand and growth have their own KPIs."` |
| 2 | 目标和假设 | 课程 | 新补 | 品牌版写"让哪些人知道我们、记住什么"，字段 **目标**、**衡量指标**、**基线**、**复查节点**、**结果怎么处理**、**预算和资源**、**怎么做**：`growth-strategy/28 "they should be tested in a different way"`；每项一个明确指标：`brand-strategy/04 "with every strategy, you need to make sure you have a very clear KPI"`。业主点名按增长测时用增长版字段，四段式假设：`strategic-research-experimentation/10 "There are four main parts to every hypothesis."` |
| 3 | 受众和现状 | 部分课程 | 第 1 节表"现状"、2.1 | 买家实际在哪发言为准：`borrowed-attention-winning-pipeline-zero-click-environment/01 "it's important to look at the reality of where people spend their time"`；自家主页粉丝数、最近一帖互动照抄第 10 步采证（课程没讲：第 10 步 `collected_evidence.csv`） |
| 4 | 选点 | 部分课程 | 2.1 | 群名清单每个要能在第 4 步台账或 raw 里找到；先看互动：`live-ama-b2b-marketing-campaigns/01 "check the engagement on the group"` |
| 5 | 设置清单 | 课程 | 3.1 | 主页简介字数：`meta/facebook-pages-groups/01 "This section has space for 255 characters."`（页面） |
| 6 | 内容和信息 | 课程 | 3.2、3.4、2.4 | 买家的问题变内容：`content-strategy-demand-generation/17 "What questions are you just sick and tired of answering?"` |
| 7 | 渠道内的做法 | 部分课程 | 2.2、2.3、3.6、3.7 | 参与阶梯（群）、回复时限和消息接待（主页） |
| 8 | 节奏 | 部分课程 | 3.3、3.5、第 4 节 | 批量写好存草稿：`meta/meta-business-suite/01 "create posts and stories in batches and save them as drafts"`（页面） |
| 9 | 投入 | 部分课程 | 新补 | 时间也算成本：`growth-strategy/29 "Time is money, too."`；群回帖由业主本人发，业主每天约 15–20 分钟、我们每周约 2 小时起草：课程没讲：Claude 规则（待找课），找课关键词：community management hours per week; social media time budget small business |
| 10 | 衡量和过线 | 部分课程 | 5.1、5.2 + 新补 | 默认指标每帖评论数：`build-brand-mental-availability-zero-click-behavior/02 "Default metric: comments per post (not likes)."`（页面）；品牌搜索、直接访问、提及作替代指标：`borrowed-attention-winning-pipeline-zero-click-environment/01 "track proxies such as direct traffic branded search number of mentions"`；做前记基线：`brand-strategy/04 "before we do an effort in a specific channel versus after"`；第 3 个月看方向、第 6 个月定去留：`align-sales-marketing-and-leadership-b2b/02 "Brand recall takes three to six months of dedicated effort"` |
| 11 | 停线和结果处理 | 部分课程 | 5.3 + 新补 | 品牌渠道边做边调，不因前几个月没询价就停：`brand-strategy/04 "test, learn and adjust your plan along the way"`；平台警告、回帖被删即停该群（5.3，业主流程） |
| 12 | 风险和红线 | 课程 | 第 6 节 | 不冒充身份：`meta/facebook-pages-groups/03 "You can’t use Facebook to misrepresent who you are or what you’re doing."`（页面） |
| 13 | 业主要做的事 | 部分课程 | 新补 | 加群、答入群问题、点发布都由业主做（login、publish 硬停）；开主页 Insights 只读权限：`meta/meta-business-suite/01 "Ensure people have the appropriate permissions to perform their tasks."`（页面）；每周花多少分钟写数字：课程没讲：Claude 规则（待找课），找课关键词：client approval workflow social media |
| 14 | 线索交接 | 部分课程 | 3.7 | 引第 10 步报告"线索交接"一节；本渠道入口是私信和评论：两三个筛选问题 `experimentation-led-gtm/18 "What are the 2 or 3 questions I could ask"` |
| 15 | 第一批交付 | 没有课 | O10 | 课程没讲：growth-weekly 草稿规则。文件名 `fb_` 开头，过 `check_weekly.py` |

## 0. 先读：来源约定、红线、读了什么

**红线（所有章节都按这个写）**：我们只写草稿；帖子、回帖、主页发布、排期点击由业主本人点；加群、私信也由业主做（业主流程：korey-dm SKILL.md 全局规则第 2 条；growth-daily-social SKILL.md「边界」）。

**标注**：
- 课程引语写 `课程目录/NN "逐字引语"`（反引号里，`tools/quote_check.py` 核对）；Meta 写 `meta/<course>/NN`。
- （页面）= 只有页面文字、没有讲课文字稿。Meta 的文件全部只有页面文字；CXL 的 `.page.txt` 同理。
- （推断）= 课程没讲、是我推出来的。（业主流程）= 业主自己的技能、KB 卡片或 RHH 现有文件。（猜测）沿用业主文件里的叫法，指目标值是假设。
- 数字只用课程或业主文件里有的；没有的写"课程没给"。

**证据强度提醒**：Meta 是平台方自己的课，建议偏向"多用工具"，不是对照实验；CXL 是讲者经验，多数讲的是 LinkedIn。**这批课程里没有任何一课专讲 B2B 场景下的 Facebook 群运营**；群回帖的做法是把 LinkedIn 和社区通用方法类推过来（RHH 的 `fb_replies.md` 开头也是这么写的，业主流程）。

**课程里读不到的**：`cxl_1209/courses/borrowed-attention-winning-pipeline-zero-click-environment` 和 `b2b-ambassador-marketing-growth-strategies-2026` 目录是空的，没有正文。前者改用同讲者的 `build-brand-mental-availability-zero-click-behavior`，后者没有替代（业主已有的 `social_owned.md` §0.1 同样处理）。

**和 `social_owned.md` 第 2 节的分工**：那一节已经列了 Page 起步数字（每周一次、100 个赞、15 次互动、255 字符、封面尺寸）和群的起步做法。本笔记不重抄，补的是：选群、参与阶梯、回帖规则、问题变内容、自建群的保护、主页内容和格式、排期与权限、消息接待、复用、节奏衔接、衡量和停线、风险。

## 1. 群和主页为什么分开、各自的目标

| | 去别人的业主群（a） | 自己的主页 Page（b） | 以后自己的群（c） |
|---|---|---|---|
| 性质 | 借别人的注意力（借来的栖息地） | 自有阵地，别人来找你时的落脚点 | 自有社区，双向交流 |
| 目标（推断，按课程归纳） | 在业主已经在的地方，被看成"会答问题的人" | 让被群里回帖吸引来的人有地方核对"这是谁"；沉淀固定栏目 | 把反复出现的问题固定成一个业主互助场所 |
| 谁出面 | 业主本人的个人号 | 主页（有人 1 条评论就要回） | 业主为管理员 |
| 现状 | 业主还没加群（RHH `channel_tests/facebook_groups.md`，业主流程） | RHH 没有 FB 主页（korey-dm `12-facebook-daily.md`「12-08 RHH 实测」，业主流程） | 以后可能 |

**课程依据**：
- Meta 官方的分法：`meta/facebook-pages-groups/02 "consider using a Page for advertising and a group for two-way communication"`（页面）。同一课还写了 `meta/facebook-pages-groups/02 "Pages help brands and public figures broadcast messages to a wide audience."`（页面）和 `meta/facebook-pages-groups/02 "Groups focus on interaction among members."`（页面）。
- 页面和群可以连起来：`meta/facebook-pages-groups/04 "create or join a group to connect with customers in a more private forum"`（页面）。
- "借"优先于"建"：CXL 的 Louis Grenier 讲先到买家已经在的地方露面，选的规则是 `build-brand-mental-availability-zero-click-behavior/02 "Rule: ignore audience size. Choose fit and access."`（页面）。
- 先画买家在哪：`b2b-gtm-strategy-get-10m-arr/03 "where does my ICP spend time?"`；同一课把 Facebook 群列进 B2B 买家可能出没的社区，但没有说哪类买家适合。业主已经用这套方法选出了 Facebook 群排第二（RHH `05_channels/channel_scorecard.meta.md`，业主流程）。
- 为什么主页不是主战场（推断）：群回帖的触达是"别人的帖子下面"，是借来的；主页发帖要有人关注才看得到，RHH 起步没有粉丝。CXL 对 LinkedIn 的数据是公司页触达远低于个人号（`b2b-demand-generation-fix-your-b2b-playbook/10 "prioritize content creation for personal pages"`，讲的是 LinkedIn，不能直接套 Facebook，列入第 7 节缺口）。
- 品牌类渠道和增长类渠道分开看：`growth-strategy/26 "Brand and growth have their own KPIs."`；同一课把 social media、community 列为品牌渠道。所以群和主页不按"一周带来几个申请"逼自己，先看露面和对话（推断）；RHH 的群测试里仍然设了申请数的目标（猜测），见第 5 节。

**一句话**：群是"去"，主页是"被找到"，自建群是"把人留下"。先群，后主页，最后才考虑自己的群。

## 2. 群运营

### 2.1 怎么选群

**业主流程（现成的）**：
1. 搜群 → 解析成群表 → 闭集分类（买家群、买家+同行群、同行群、不合适）→ 按合适度排序，再按人数（korey-dm `08-facebook-groups.md` 第 1–4 步，业主流程）。换行业时写 `dm.fit`，酒店客户是 `{酒店老板群: 买家, 酒店从业者交流群: 买家+同行}`（同文件第 4 步）。
2. 要读帖的群：公开的或业主已加入的，合适度高的 5–8 个（第 5 步）。
3. 每周刷新群表，把"合适度高、私密、还没加入"的列进 `需要业主加入.csv`；加群由业主自己点，有的群有入群问题，不能替业主答（korey-dm `12-facebook-daily.md`「每周」第 1–2 点，业主流程）。
4. RHH 现有候选群和成员数在 `channel_tests/facebook_groups.md`，第 0 周要在业主加入后读群规（业主流程）。

**课程怎么补**：

| 选群维度 | 课程依据 | 怎么用 |
|---|---|---|
| 买家比例 | `build-brand-mental-availability-zero-click-behavior/08 "pick where your ICP shows up weekly, and you can name the owner."`（页面） | 买家每周都在、能说出谁管这个群，才算入选。对应业主流程的"买家 > 买家+同行 > 同行"。 |
| 规模 | `build-brand-mental-availability-zero-click-behavior/02 "Rule: ignore audience size. Choose fit and access."`（页面） | 规模排在合适度之后。课程支持业主流程的排法（先合适度，后人数），不支持"越大越好"。课程没给多少人算够。 |
| 活跃 | 课程没讲群的活跃判断；业主流程有"每天帖数"列（`08` 第 4 步） | 看 24 小时内的帖子数和有多少是真问题，而不是成员数。 |
| 群规 | `meta/facebook-pages-groups/02 "A group requires rules to function properly."`（页面）；`meta/facebook-pages-groups/02 "Your group description can help set expectations for new members."`（页面） | 群有规则和描述，是管理员定的；我们加入前先读，规则不许服务商出现的群只回答、不提服务（业主流程：growth-daily-social SKILL.md 步骤 D3；RHH `channel_tests/facebook_groups.md`「做法」第 0 周）。 |
| 管理员 | `build-brand-mental-availability-zero-click-behavior/02 "Default owner types: host, editor, moderator, organizer."`（页面） | 每个群记下管理员是谁；关系由业主去建，我们只写开场草稿。同课讲者在问答里说起社区时的做法：`build-brand-mental-availability-zero-click-behavior/02 "I would build relationship with those people."` |

**已知的坑（业主流程，必须带上）**：12-07 实测 8 个公开酒店老板群 177 条帖里 86% 是广告、真问题只有 1 条；真实讨论多在私密群，要业主先加入（`08-facebook-groups.md`「已知的坑」）。12-08 RHH 又测 3 个公开群 32 条帖：广告 29、问题 1（`12-facebook-daily.md`「12-08 RHH 实测」）。结论：选群时把"公开但全是广告"的群降级，优先要业主加入私密群。

### 2.2 进群后的参与阶梯

**阶梯是我按课程和业主流程推出来的，课程没有把"什么时候能提自己"讲成阶梯（推断）。** 每一级的"升级条件"课程没给数字，用"业主确认"代替，不编次数。

| 阶 | 做什么 | 依据 | 升级条件（推断） |
|---|---|---|---|
| 0 观察 | 业主加入前后读群规、读最近的帖子，记哪类问题常出现、哪些人答得多、广告怎么被对待 | `build-brand-mental-availability-zero-click-behavior/08 "Community monitoring: list 5 keywords, 3 communities, and one daily scan habit."`（页面）；`build-brand-mental-availability-zero-click-behavior/07 "setting up alerts for discussion around trigger events"`；RHH 有触发词表 `06_brand_mind/triggers.md`（业主流程） | 读完群规，知道这个群允许什么 |
| 1 答问题 | 只回业主本人提的真问题（买家说的话），先给能照做的答案，不推销 | `applied-consumer-psychology-cialdini/01 "It’s given without asking for anything."`（页面）；`build-brand-mental-availability-zero-click-behavior/02 "If useful, I can [value-add]. No pitch."`（页面）；`b2b-demand-generation-fix-your-b2b-playbook/07 "start with the problem of your prospect and not with your own solution"` | 有提问人回话，或被群里其他人点名 |
| 2 分享 | 把答案整理成一篇"完整做法"发成群帖；只在群规允许时 | `run-efficient-organic-and-paid-b2b-campaigns/24 "Publish the exact way you diagnose and fix it."`；RHH `channel_tests/facebook_groups.md` 第 2 周"1 条价值帖（匿名，群规允许才发）"（业主流程） | 前面回帖没有被删、没被管理员警告 |
| 3 提自己 | 只在这三种情况：对方直接问；话题本来就是"请不请人/请谁"，开头一句说明自己立场；群规明确允许服务商。价格被问到只答 profile 原话 | growth-weekly SKILL.md 步骤 W04（说明立场、价格只答 profile 原话，业主流程）；RHH `fb_replies.md` F3 "Full disclosure…" 的写法（业主流程）；RHH `channel_tests/facebook_groups.md` 做法第 1 周"最后一句才说'可以帮你免费看一下你的房源'（只在群规允许时）"（业主流程） | 业主逐条批准 |
| 4 自己的群 | 见 2.5 | — | — |

**发现的冲突（要业主一句话定）**：`12-facebook-daily.md` 写"回帖里不提客户名字和服务、不放链接、不报价"；`channel_tests/facebook_groups.md` 第 1 周却写"最后一句才说可以帮你免费看一下"。按上面的阶梯可以调和：阶 1 全不提；阶 3 且群规允许、业主批准才加最后一句。要不要这样，写进 decisions 由业主定。

### 2.3 回帖写法、频率、不能做的事

**写法（业主流程为主，课程支撑）**：
- 先给价值：回答问题或给一个具体做法，2–4 句一段，不推销、不提客户、不放链接、不报价；要业主亲身经历才有力的地方标出来，让业主自己写（korey-dm `12-facebook-daily.md` 第 4 步；growth-daily-social 步骤 D3，业主流程）。
- 每条附一行"可替换位"，让业主改成针对发帖人的一句话（growth-daily-social 步骤 D3；RHH `fb_replies.md`，业主流程）。
- 不编亲身经历、不编数字、事实只引事实表编号（growth-weekly SKILL.md「红线」；KB 卡片 `li-owner-no-fabrication`，业主流程）。
- 课程支撑：写得清楚、易懂：`b2b-demand-generation-fix-your-b2b-playbook/10 "Could a 12-year-old understand it?"`（讲 LinkedIn）；"不强加行动号召"：`b2b-demand-generation-fix-your-b2b-playbook/07 "Make it interesting or entertaining."`（讲内容要让人想看）。群里不放链接的理由在课程里只有 LinkedIn 的（`b2b-demand-generation-fix-your-b2b-playbook/10 "never put a link in your post"`），Facebook 群没有课程依据，按业主规则执行（推断）。
- 回帖要用业主真实身份发：`meta/facebook-pages-groups/03 "You can’t use Facebook to misrepresent who you are or what you’re doing."`（页面）。所以草稿必须是业主愿意署名的话，不用假号、不让别人冒名发（推断）。

**频率**：
- 每群每天最多回 1 条；每天 3–5 条；先回问题和痛点，广告帖不回（korey-dm `12-facebook-daily.md`「节奏和限制」，业主流程）。growth-daily-social 写每天回帖 ≤5（业主流程）。
- RHH 第一轮测试更保守：每周 3 条（第 1 周）、第 2 周再 3 条加隔周 1 条价值帖，共 4 周（`channel_tests/facebook_groups.md`，业主流程，猜测）。启动阶段按这个，不按每天 3–5 条。
- 课程没给"群里回帖多少算合适"的数字；一天在一个群回好几条像刷屏是业主流程的判断（推断，无课程依据）。

**不能做的事（合并清单）**：
1. 推销、提服务、放链接、报价、提客户名（`12-facebook-daily.md`「绝不」；业主流程）。
2. 点发送、发布、点赞、关注、加群、私信、按回车（FB 回车就是发送）（同上）。
3. 没加入的群里回帖：容易被当成广告号（`12-facebook-daily.md`「节奏和限制」，业主流程）。
4. 在同一个群一天回多条；回广告帖（同上）。
5. 编亲身经历、编案例（KB 卡片 `li-owner-no-fabrication`，业主流程）。
6. 在回帖或之后的内容里点出群友姓名或个人信息：`meta/facebook-pages-groups/03 "Content can’t identify individuals by name, convey their personal information or facilitate identity theft."`（页面）。群里的问题只概括，不引原话、不带用户名（growth-weekly SKILL.md「草稿写法」，业主流程）。
7. 同一段文字发到多个群：课程没讲，按"改成针对发帖人的一句话"执行（推断）。

### 2.4 怎么把群里的问题变成内容

**业主流程已经有的链路**：读帖 → 分类（问题、痛点、异议、意向、广告、其他）→ 汇总原话和各类计数（korey-dm `08-facebook-groups.md` 第 6–8 步）→ 每周看哪类帖最多，给内容计划当选题（`12-facebook-daily.md`「每周」第 3 点）→ 群回帖选题按 VoC 主题条数 + 触发排序（growth-weekly 步骤 W04；RHH `fb_replies.md` 的选题依据表）。

**课程补什么**：
- 同一件事做成多种内容：`run-efficient-organic-and-paid-b2b-campaigns/24 "That one session becomes a transcript, a long-form video, short clips"`。把一次"一个问题的完整回答"当成这样的母内容（推断）。
- 先给完整做法，别留一半：`run-efficient-organic-and-paid-b2b-campaigns/24 "give the whole playbook away"`。
- 题目要和渠道匹配：`content-strategy-demand-generation/21 "align topics with channels"`（Andy Crestodina 讲的是用 GA4 数据判断，思路可借）。
- 周内保留固定问答清单：`meta/business-online/02 "Create a list of frequently asked questions and answers."`（页面），同一课也建议 `meta/instagram-organic/01 "Save common answers so you can reply faster."`（页面）。群里出现过 2 次以上的问题进清单，主页评论、消息回复、网站 FAQ 都用（推断）。

**RHH 的落地**（业主流程）：固定栏目 "The Monday OTA Check" 和 "Ask Before You Sign" 的题目来自 VoC 和群里问题（`06_brand_mind/asset_portfolio.md`）；`channel_tests/facebook_groups.md`「想法清单」第 1 条：把群里重复的问题整理成一页"OTA 自查表"。

**流向规则（推断）**：
| 群里的信号 | 走向 |
|---|---|
| 同一类问题出现多次 | 主页固定栏目的一期；SEO 文章里"自己能做"的一节 |
| 一个问题只出现一次但很典型 | 只回帖，不另做内容 |
| 异议（"值不值得请人"） | 主页做一期"签约前该问什么"（站在读者立场，不提 RHH） |
| 意向（有人直接问谁能帮忙） | 业主自己决定怎么回；我们只写草稿；记 `social_log.csv` |
| 原话 | 不外发；只概括 |

### 2.5 以后自建群：时机、规则、版主、增长、保护社区

**时机（课程没给，下面是推断）**：不要早于这三件事都有：(1) 在别人的群里已经有稳定的回帖和一批反复出现的问题；(2) 主页能每周稳定发帖；(3) 业主愿意每天花时间管群。理由：Meta 说新群要花力气带动参与：`meta/facebook-pages-groups/02 "you’ll need to spend time encouraging members to actively participate"`（页面）；CXL 说循环需要推一把：`growth-strategy/25 "they need a push to gain momentum"`。课程也提到过运营社区本身可以带来机会：`build-brand-mental-availability-zero-click-behavior/02 "organizing your own events, running communities, being present in communities"`。

**建群设置（Meta，页面）**：
- 隐私：公开、私密可见、私密隐藏三种；只给成员看的讨论用私密（`meta/facebook-pages-groups/02 "Choose the privacy level that fits the sensitivity of conversations"`）。RHH 对象是业主兼经营者，推断用"私密可见"，可被搜到、帖子只给成员看，并用入群问题筛业主（入群审批权属管理员：`meta/facebook-pages-groups/02 "Approve or deny membership requests"`）。
- 群名带关键词更容易被搜到：`meta/facebook-pages-groups/02 "Using keywords related to your business can make your group easier to discover."`（页面）。
- 描述说明群干什么、怎么参与（见 2.1 引用）；规则要先写好；公告用置顶。
- 管理员与版主分两种角色，创建人自动是管理员（同一课）；Admin Assist 可定周期欢迎帖和自动管理（同一课）。

**版主**：Meta 用"最活跃的人"挑版主：`meta/facebook-pages-groups/02 "Find out who is most involved in your group"`（页面）。课程没讲 B2B 群该找几个版主；RHH 团队 1–2 人，第一阶段业主一个人当管理员即可（推断）。

**增长**：先邀请已经认识的人，早点让他们参与：`meta/facebook-pages-groups/02 "Get these people involved early and encourage them to actively participate."`（页面）；从小群慢慢长：`meta/facebook-pages-groups/02 "Many successful groups start out small and increase their membership gradually."`（页面）；用主页帖、QR 码、邀请、加推广帖（同一课，推广帖是付费）。**业主红线下**：邀请别人入群是业主的动作；加推广帖不做（RHH `channel_tests/facebook_groups.md`「不做什么」：不打 Meta 广告）。

**保护社区**：规则 + 管理动作四步：`meta/facebook-pages-groups/02 "Remove a member from the group if they aren’t receptive or the situation escalates."`（页面），前三步是私下沟通、重申规则、举报（同一课）。度量用 Group Insights 的增长、核心贡献者、互动三类（同一课）。

**自建群的特别风险（推断）**：群由代运营公司的业主建，成员是潜在客户；要公开说明谁在运营，规则里写清"不接受未经同意的推销"，自己也遵守（和 2.3 的红线一致）。

## 3. 主页运营

### 3.1 设置清单

| 项 | 做法 | 依据 |
|---|---|---|
| 账号前提 | 创建 Page 需要一个用真实姓名的个人资料 | `meta/facebook-pages-groups/01 "you need a personal Facebook profile that uses your real name"`（页面） |
| 名称 | 用人们找得到的名字，RHH 用 `brand` 里的写法，不用 `copy.banned_names` 列的名字 | `meta/business-online/02 "Most people use their business name"`（页面）；业主流程：growth-weekly「怎么从 profile 推」 |
| 类别 | 最多 3 个 | `meta/facebook-pages-groups/01 "pick up to three categories"`（页面） |
| 头像和封面 | 头像至少 320×320；封面 851×315 | `meta/facebook-pages-groups/01 "at least 320 pixels wide by 320 pixels tall"`（页面）；`meta/facebook-pages-groups/01 "851 pixels wide by 315 pixels tall"`（页面） |
| 简介 | 255 字符 | `meta/facebook-pages-groups/01 "This section has space for 255 characters."`（页面） |
| 联系方式 | 网站、邮箱、电话、位置、营业时间 | `meta/video-tutorials/03 "Provide contact information such as your website, email address and phone number."`（页面）；RHH 的对外联系渠道按 `profile.md` 的 `contact_channels`，只放一个 WhatsApp/邮箱（业主流程） |
| 行动按钮 | 选一个，按目标定 | `meta/facebook-pages-groups/01 "An action button on your Page can prompt people to interact."`（页面）；消息类：`meta/facebook-pages-groups/08 "Add the action button that corresponds with your preferred messaging type to your Page"`（页面） |
| 谁能管 | 设成任务权限，不给不需要的权限 | `meta/facebook-pages-groups/04 "Task-based permissions may grant access to content, messages, community activity, ads and insights."`（页面）；`meta/video-tutorials/03 "Adjust who has access to your Page so others can manage your business."`（页面） |
| 业务组合 | 在 Meta Business Suite 建 business portfolio，把 Page 连进去；定期检查谁有权限 | `meta/meta-business-suite/01 "Ensure people have the appropriate permissions to perform their tasks."`（页面） |
| 邀请人点赞 | 先邀请已有的人 | `meta/facebook-pages-groups/01 "To create an audience, invite your existing friends"`（页面）。B2B 业主圈里这条的效果课程没讲（缺口）。 |

**给我们什么权限（推断，需业主定）**：Meta 的权限可以按工具分：`meta/meta-business-suite/01 "Select the business tools for the specific tasks you want them to manage."`（页面）。按红线，我们不要 Content（能发帖）权限；最多给 Insights 只读，或不给、由业主导出数据。我们读主页帖下评论走业主已登录的 ego 浏览器，只读（korey-dm `12-facebook-daily.md` 第 6 步，业主流程）。

### 3.2 内容支柱和栏目

- Meta 的写法：`meta/instagram-organic/01 "Pick 3–5 themes you can post about often."`（页面，讲 Instagram，结构通用）；`meta/business-online/02 "should engage, educate and excite your audience"`（页面）。
- CXL 的写法：`run-efficient-organic-and-paid-b2b-campaigns/24 "Build around content pillars and make repetition easy."`；`b2b-demand-generation-fix-your-b2b-playbook/07 "the goal is to be on top of that short list before they need you"`（B2B 的目标不是即时转化，是被记住）。
- KB 卡片 `li-content-pillars-offer`：每个支柱都要能连到自己卖的东西（业主流程，讲者自述）。

**RHH 做法（推断，用现成栏目，不新开支柱）**：主页不发明新栏目，沿用 `06_brand_mind/asset_portfolio.md` 已有的两个固定栏目：The Monday OTA Check（每周）和 Ask Before You Sign（隔周），再加一个"群里反复出现的问题"栏目（来源 2.4）。第四类是"出面人说法"（Rachel 的观点帖），不是编的故事；`profile.md` 里 `spokesperson` 未确认前写成任何真人都能发的第一人称加改稿位（growth-weekly 步骤 W02，业主流程）。
课程里"社会证明、客户案例"那类支柱在 Meta 例子里很常见（`meta/instagram-organic/01 "Social proof: Customer stories, reviews, tagged photos, project highlights"`（页面）），RHH 不能用：不编客户、案例、评价（业主流程：profile 红线）。

### 3.3 发帖频率

- Meta 的起步数字：`meta/video-tutorials/01 "posting once a week"`（页面）；`meta/facebook-pages-groups/08 "aim for at least 15 engagements per week"`（页面，讲的是"启动对话"的互动量，包含回复评论和反应，不等于发帖数）。
- Instagram 的举例是更密的：`meta/instagram-organic/01 "Post in Feed twice a week"`（页面，示例，不是建议值）。
- 业主自己的老文件写 Facebook 每天 1–2 条（korey-dm `06-content-plan.md` 第 14 行，来源是 MIT 开源技能，不是课程）。
- 课程支持"从小处开始养成习惯"：`b2b-demand-generation-fix-your-b2b-playbook/07 "the best way to start a habit is small"`。
- **推荐（推断）**：起步每周 1 条，等业主和流程都稳定再加；因为业主要手点发布、团队 1–2 人、主页起步没有粉丝。数字要由业主定。三个来源矛盾（每周 1 条 / 每天 1–2 条 / 每周 15 次互动），写进 decisions。

### 3.4 格式（图片、视频、Reels、活动）

| 格式 | 课程说法 | 对 RHH（推断） |
|---|---|---|
| 图片、文字帖 | `meta/instagram-organic/01 "Use posts for evergreen educational content that people can return to later"`（页面）；`meta/video-tutorials/01 "you should also include a little commentary in your own voice"`（页面） | 默认款：清单、对照表截图；用业主自己的口吻 |
| Reels | `meta/facebook-pages-groups/04 "Facebook Reels are short-form videos up to 60 seconds long"`（页面）；`meta/instagram-organic/01 "Reels are short videos up to 30 seconds long"`（页面，讲 Instagram；两处数字不同，以界面为准）；竖屏：`meta/video-tutorials/05 "build 9:16 vertical videos"`（页面，原文讲广告）；`meta/video-tutorials/05 "These creative practices are useful beyond Reels placements."`（页面） | 把 growth-weekly 的 60–90 秒口播脚本剪成 ≤60 秒版本；录视频是业主的 `record` 硬停 |
| 视频要点 | `meta/business-online/02 "deliver the message within the first few seconds, even without sound"`（页面）；`meta/business-online/02 "optimize for the mobile experience by shooting videos vertically"`（页面） | 带字幕、前几秒就给结论 |
| 活动、直播 | `meta/video-tutorials/02 "An online event or an in-person event."`（页面）；`meta/facebook-pages-groups/04 "Facebook Live enables businesses to livestream events, performances and gatherings."`（页面） | 先不做；有业主愿意出镜后试一场"OTA 自查问答"（推断） |
| 置顶帖 | `meta/facebook-pages-groups/04 "pin any post to the top of a Page"`（页面） | 置顶一条"这个主页发什么"的说明 |

**B2B 提醒**：CXL 的 Andy Crestodina 指出有些社交网络基本不给网站带来访问：`content-strategy-demand-generation/21 "social media networks, that really are like zero click environments"`。主页的作用多半是被记住，不是引流（推断）。

### 3.5 排期工具：Meta Business Suite planner

**课程说的功能（页面）**：
- 规划：`meta/meta-business-suite/01 "Use the Shared to dropdown menu to filter by placement"`：可以按 Facebook Page、Facebook 群、Instagram 筛选。
- 批量：`meta/meta-business-suite/01 "create posts and stories in batches and save them as drafts"`。
- 提前一个月：`meta/meta-business-suite/01 "Plan your month in advance."`；内置 Moments提示节假日和自己加的节点。
- 素材库：File manager 能放图片视频、分文件夹、给团队分权限（同一文件）。
- 最佳时间：planner 会提示受众最活跃的时间和日期（同一文件）。
- A/B 测试：`meta/meta-business-suite/01 "Test 2-4 variations of a post or reel without posting to your Page."`（页面）；一次只改一个变量：`meta/meta-business-suite/02 "Choose only one variable."`（页面）；最长 24 小时：`meta/meta-business-suite/02 "The maximum time is 24 hours."`（页面）。主页没有观众时 A/B 没有意义（推断）；视频只能比视频，课程里有。

**和红线的接法（推断）**：
1. 草稿由我们写进文件（英文块 + 中文意思），业主在 planner 里粘贴、点 Schedule；点 Schedule 的是业主本人。这是否算"业主本人点发布"，要业主定；保守做法是业主每天当天手点发布，不用排期。
2. 我们不拿 Content 权限（见 3.1）。
3. 若业主采用排期：本周所有帖一次排好（周一做），计划表留在 `workflows/_weekly/<周>/` 里，避免漏排（`meta/instagram-organic/01 "Block 20 minutes each week to check results and update next week’s ideas."`（页面））。

### 3.6 互动和回复时限

- Meta 的例子目标：`meta/facebook-pages-groups/08 "respond to any comments within an hour during business hours"`（页面，是案例里的目标，不是平台硬要求）。
- 私信：`meta/business-online/02 "you should try to respond within 24 hours"`（页面）。
- 分工：`meta/business-online/02 "assign one person to respond to comments and messages or alternate between multiple people"`（页面）。
- 业主流程：主页帖下的新评论每帖最多回 2 条、共 ≤5 条，以主页身份，1–3 句，要私聊的事请对方私信主页（korey-dm `12-facebook-daily.md` 第 6 步）。
- **推断**：业主每天一个窗口，所以回复时限定"一个工作日内"，比课程示例的 1 小时松，必须业主确认；评论多时优先回有问题的和提到服务商的人。
- 评论管理工具：`meta/facebook-pages-groups/03 "You can hide, delete or report individual comments."`（页面）；屏蔽词：`meta/facebook-pages-groups/03 "Hide comments containing certain words from your Page"`（页面）。设置由业主做。

### 3.7 消息（Messenger）怎么接待

**课程功能（页面）**：
- 有 Page 就有 Messenger；行动按钮选"发消息"（见 3.1 引用）。
- Inbox：一个入口收 Facebook、Messenger、Instagram、WhatsApp 的消息和评论；有标签、过滤、备注、跟进提醒（meta/meta-business-suite/02_meta-business-suite-planner.md）。线索阶段标签：`meta/meta-business-suite/02 "For leads, choose the label that corresponds to its stage of the sales funnel"`（页面）。
- 自动回复模板：即时回复、离开消息、常见问题、关键词、联系方式、营业时间、地点；"评论转私信"可以对含关键词的评论自动发私信：`meta/meta-business-suite/02 "Send a private message when a post comment contains specific keywords."`（页面）。离开状态下收到的消息不计入回复率：`meta/meta-business-suite/02 "Messages received during this time won’t impact your response rate or response time calculations."`（页面）。
- 自动化的建议语气：`meta/facebook-pages-groups/08 "Use automation tools to reply to messages quickly, efficiently and consistently."`（页面）。
- 付费广告是官方最推的消息获客方式：`meta/facebook-pages-groups/08 "the most efficient way to maximize the benefits of Business Messaging is through ads"`（页面，平台方立场；RHH 不做广告）。

**RHH 做法（推断，红线下）**：
1. 只接**对方先发来**的消息。不主动发私信；"评论转私信"自动化会替业主发消息，默认不开，业主要开自己决定。
2. 即时回复、离开消息、营业时间、联系方式这类模板，由我们写文案，业主自己在 Inbox 里设置和保存；内容只含 `profile.md` 里已确认的联系方式和价格原话（growth-weekly「红线」，业主流程）。
3. 真人回复也是草稿，业主发。常见问题清单从 2.4 来。
4. 每条对话打线索阶段标签，并问一次"你是怎么听说我们的"，记进自报来源表：`b2b-demand-generation-fix-your-b2b-playbook/09 "Where did you hear about us?"`；RHH 已在体检表单里加这一问（`profile.md` 业主流程，引 `b2b-gtm-strategy-get-10m-arr/08`）。
5. 个人信息（电话、地址）按 Meta 的隐私原则谨慎处理，备注里只记业务需要的（meta/facebook-pages-groups/03_protecting-online-communities.md 的 Privacy 条；页面）。

### 3.8 主页、群、LinkedIn、网站之间怎么复用内容

**母内容 → 多渠道**（业主的 growth-weekly 本周产出：LinkedIn 3 条、群回帖模板 3 条、网站文章 1 篇、视频脚本 1 条，业主流程）：

| 母内容 | LinkedIn（已有） | Facebook 群 | Facebook 主页 | 网站 |
|---|---|---|---|---|
| 固定栏目 Monday OTA Check | 周一固定栏目帖 | 有人问到时只用其中一两步回帖，不整段贴 | 同一栏目的 Facebook 版（改写，不原样转） | 文章里"自己能做"的一节 |
| 群里的真问题 | 观点帖或栏目 | 回帖本身 | "群里常被问到"一期，匿名 | FAQ 或文章段 |
| 60–90 秒口播脚本 | 脚本改写成 LinkedIn 帖（没人录时，channel_tests 的停线规则，业主流程） | 不贴 | ≤60 秒 Reel | 文章里嵌视频（可选） |
| SEO 文章 | 摘出一个观点 | 不贴链接 | 摘要 + 引导"在哪查"（链接放不放课程没讲，缺口） | 本体 |

**课程依据**：
- 一次采访拆成多种成品：`run-efficient-organic-and-paid-b2b-campaigns/24 "That one session becomes a transcript, a long-form video, short clips"`。
- KB 卡片 `li-hub-and-spoke`：一份长内容拆 4–6 条短帖分几周发（业主流程，讲者自述；LinkedIn）。
- LinkedIn 的经验：别原样转公司页帖，要改写成第一人称：`b2b-demand-generation-fix-your-b2b-playbook/10 "rewrite it to first person"`。Facebook 有没有同样规律，课程没讲，当作要测的假设（推断）。
- 跨平台发布：Meta 自己的跨发是 Facebook 和 Instagram：`meta/instagram-organic/02 "select both Facebook and Instagram as your publishing destinations"`（页面）；RHH 不做 Instagram，不用。
- Reels 跨平台：`meta/instagram-organic/04 "showcase products or educate an audience"`（页面，讲 Instagram 与 Facebook 都能发）。
- 页面和群的联动：Meta 说可以用主页推广群、交叉发帖（meta/facebook-pages-groups/02_create-a-group.md，页面）；自建群之前不适用。
- 网站聊天：RHH 站内聊天是自己的接口，不再另加 Messenger 插件，避免两个入口（推断；联系渠道规则见业主流程 `contact_channels`）。

**去重规则（推断）**：同一天不在群和主页发同一段英文；每条改一次开头。群里是回答，主页是栏目。

## 4. 每周和每天的节奏：怎么接到 growth-weekly 和 growth-daily-social

### 4.1 现有两条流程各管什么（业主流程）

| | growth-weekly（第 18 步，每周） | growth-daily-social（每天） | korey-dm `12-facebook-daily.md`（老版每日） |
|---|---|---|---|
| Facebook 群 | 3 条回帖模板（`fb_replies.md`） | 扫群、挑 ≤5 条、写草稿、填进回复框、业主发 | 读群 24 小时内帖、分类、挑 ≤3–5 条、草稿、打进回复框 |
| Facebook 主页 | **没有** | **没有** | 第 5 步发帖草稿、第 6 步读评论 + 回复草稿（要有主页；未实测打字） |
| 消息 | 没有 | 没有 | 没有 |
| 记账 | `week_latest.md`、`ledger/` | `ledger/social_log.csv` | `daily_state.json`、日报 |

### 4.2 衔接建议（推断：改什么、谁管）

1. **每周（growth-weekly）加一块"主页帖"**：从本周 LinkedIn 帖和栏目改写，每周 1 条起步（见 3.3），写进 `<周>/fb_page_posts.md`，同样过 `check_weekly.py`（英文块、中文意思、依据标签、无链接、金额只用 `copy.price_phrases`）。W01 定本周时一并定"Facebook 主页这周发哪条栏目"。
2. **每周的群回帖模板继续按 W04**；选题 = VoC 主题条数 + 触发排序。新增一行：上周群里读到的真问题统计（来自 `12-facebook-daily.md`「每周」第 3 点）。
3. **每日（growth-daily-social）**：现有 D1–D6 不动；D1 `targets.csv` 里 Facebook 目标 `kind` 现有 group / search / feed / recheck；要接主页，新增 `page` 一类（读主页帖下评论）并复用老版的 `fbPageComments` 和身份核对（`identityOk`）逻辑；D6 记账多一类 `kind=page_post`、`page_reply`。
4. **合并两条每日流程的数字**（现在不一致，必须业主定一套）：
   | 项 | growth-daily-social | korey-dm 12 |
   |---|---|---|
   | 回帖数 | ≤5 | 3–5，每群每天 ≤1 |
   | 读页节奏 | 页间隔 8–13 秒，全天 ≤50 页 | 群间隔 20 秒，滚动间隔 4 秒，一次 ≤25 分钟 |
   | 业主每天时间 | 约 15 分钟 | 约 30 分钟 |
   | RHH 测试期 | channel_tests：每周 3 条、业主每周约 1 小时（猜测） | — |
   **取最保守的执行**（推断）：回帖按 channel_tests 每周 3 条起；读页按更慢的一套。
5. **每周日 / 周一的检查**：growth-weekly W08 看每帖评论数、自报来源；加两项：群回帖得到回复数（来自 `social_log.csv` 的 `replies_seen`）、主页的洞察和消息数（3.6、5.2）。

### 4.3 一周的样子（推断，起步版，数字待业主定）

| 日 | 我们 | 业主 |
|---|---|---|
| 周一 | W01 定本周；写主页帖草稿、3 条群模板；更新目标群表和 `需要业主加入.csv` | 看草稿、改成自己的话 |
| 周二至周五每天 | D1–D4：只读扫群，挑帖，写回帖草稿，打进回复框；主页有评论时挑回复 | 打开标签页，改、点发送；说"发了哪些" |
| 发帖日 | 主页帖草稿打进发帖框（有主页后） | 点发布，或业主在 planner 里排期 |
| 周五或周日 | W08：数据汇总；记下哪类问题多 | 一句话确认下周 |
| 4 周检查点 | 复盘：哪个群、哪类问题回应多，有没有人主动问体检 | 决定换群、降档或继续 |

## 5. 衡量

### 5.1 群

| 指标 | 怎么得到 | 说明 |
|---|---|---|
| 已发回帖数 | 业主说"发了哪些" → `social_log.csv` 的 `sent` | 没说就留空，不猜（growth-daily-social D6，业主流程） |
| 回帖得到的回复 | 第二天读帖时看 `replies_seen`（growth-daily-social 步骤，业主流程） | 提问人回话最有意义 |
| 点赞 | 群信息流读不到点赞数（korey-dm `08-facebook-groups.md`「已知的坑」，业主流程） | 不当指标；业主在页面里看到的可以口头报 |
| 被私信、被提到、被问到 | 业主口头报，我们记（korey-dm 的 `li-owner-analytics-small-sample` 卡片：把"有人私信、提到、邀请"当主要结果，业主流程） | 样本少（<10 条）只描述不下结论 |
| 自报来源 | 体检表单和首次对话问"怎么听说我们"，按群名归类（RHH `profile.md`，业主流程） | 课程：`b2b-demand-generation-fix-your-b2b-playbook/09 "we want to add a layer of qualitative data"`；`b2b-demand-generation-fix-your-b2b-playbook/09 "ask your lead in the contact form on your website"` |
| 默认指标 | CXL 的默认：每帖评论数，不是点赞 | `build-brand-mental-availability-zero-click-behavior/02 "Default metric: comments per post (not likes)."`（页面） |
| 群内规则反应 | 回帖被删、被警告、被举报次数 | 业主流程的停线用到（`channel_tests/facebook_groups.md`） |

**RHH 现有目标（业主流程，全部（猜测））**：4 周内 ≥12 条回帖、≥4 条得到提问人回话、至少 2 个体检申请自报来源是 Facebook 群；有回应但 0 个申请 → 换收尾句和价值帖题目再测 4 周；停线：3 个群都不许服务商出现，或回帖被删 → 换群；两轮都不行就降档（`channel_tests/facebook_groups.md`）。

### 5.2 主页

| 指标 | 来源 | 说明 |
|---|---|---|
| 洞察总览：触达、互动、关注 | Professional dashboard 和 Meta Business Suite Insights | `meta/video-tutorials/01 "Page insights are most useful for Pages with at least 100 likes."`（页面）。没到 100 个赞前，洞察数据参考价值有限。 |
| 每条内容的触达、赞和评论 | Insights 的 All content | `meta/meta-business-suite/01 "Use Insights in Meta Business Suite to explore how your content resonates with your audience."`（页面） |
| 消息：开始的对话、回复率 | Insights 的 Messaging 标签 | `meta/meta-business-suite/02 "conversations started, orders created and your response rate"`（页面） |
| 互动次数 | 每周至少 15 次的 Meta 示例 | `meta/facebook-pages-groups/08 "aim for at least 15 engagements per week"`（页面），含你自己回复的次数；平台方建议值，不是 B2B 证据 |
| 意图信号 | 资料页访问、网站点击、私信 | `meta/instagram-organic/01 "Profile visits, website taps or direct messages to understand intent"`（页面） |
| 网站流量 | GA4 的 social 来源 | `content-strategy-demand-generation/21 "I only want to see social media traffic."`（做法：先筛社媒流量再看是否转化） |
| 自报来源 | 同 5.1 | — |

### 5.3 多久看一次、什么时候调整或停

- **每天**：发了几条、有没有人回（`social_log.csv`），是否出现警告、验证、限制。出现风控提示就停那个渠道，写 owner_queue（growth-daily-social 步骤 D2；korey-dm 全局规则第 5 条，业主流程）。
- **每周**：growth-weekly W08；Meta 的节奏是每周看结果：`meta/instagram-organic/01 "Check results weekly and update your plan to produce more high-performing content."`（页面）。
- **每个测试期**：RHH 群测试 4 周，第 2 周中间检查（`channel_tests/facebook_groups.md`）。CXL 说测试前就定好成功线和测多久，否则容易"半测半留"：`growth-strategy/28 "when is the channel an ongoing channel"`（讲者说该框架只用于增长渠道）。品牌渠道要另一套：`growth-strategy/28 "brand channels, I really believe that they should be tested in a different way"`。RHH 的群测试用了申请数做目标，实际是用增长渠道的方法测品牌性质的渠道，课程里这两者是分开的（推断，写进缺口）。
- **每个季度**：看整个渠道组合；CXL 的 Storylane 是每 3–6 个月：`b2b-gtm-strategy-get-10m-arr/07 "Every three to six months, we reviewed the entire portfolio"`。
- **调整**：回应多但无申请 → 改收尾句和价值帖题目（RHH 的规则）；某类问题连续被回应 → 增加那类（W08 "给有效帖型加量"，growth-weekly，业主流程）；某群只有广告 → 降级。
- **停**：RHH 停线见 5.1；任何平台警告、验证码、"你不能使用此功能" → 立刻停该渠道（业主流程）。主页没有停线数字，课程也没给，要业主定（推断）。

## 6. 风险和红线

| 风险 | 课程或业主流程怎么说 | 我们怎么做（推断为主） |
|---|---|---|
| 被群管理员踢出、回帖被删 | Meta 给管理员的做法是：私下沟通、重申规则、举报、移除（`meta/facebook-pages-groups/02 "Remove a member from the group if they aren’t receptive or the situation escalates."`，页面）。课程没讲成员一侧怎么避免。 | 先读群规；规则不许服务商的群只给答案；被删一条就停该群，记入 ledger，换群或让业主私下问管理员 |
| 被举报 | Meta 的社区准则会让内容被删或账号被限：`meta/facebook-pages-groups/03 "having their Page or content deleted or their profiles disabled"`（页面） | 按 2.3 红线；不推销、不放链接、不重复发同一段 |
| 身份造假 | `meta/facebook-pages-groups/03 "You can’t use Facebook to misrepresent who you are or what you’re doing."`（页面） | 所有回帖由业主以本人身份发；Claude 起草的内容必须业主愿意署名；回帖涉及自己生意时开头说明立场（RHH `fb_replies.md` F3，业主流程） |
| 泄露他人隐私 | `meta/facebook-pages-groups/03 "Content can’t identify individuals by name, convey their personal information or facilitate identity theft."`（页面） | 私密群的帖子只概括；不引原话、不带用户名；VoC 不外发（growth-weekly「草稿写法」） |
| 自动化触发风控 | 业主规则：慢速只读、一个标签页、遇验证就停（KB 卡片 `li-owner-browser-pace`；korey-dm 全局规则第 5 条，业主流程）。课程没有 Facebook 的自动化条款；Meta 的使用条款本笔记没核实（缺口） | 发送永远由业主点；脚本不点任何按钮；STOP 后不重试 |
| 主页被刷评论或骚扰 | Meta 给的工具：隐藏、删除、举报、屏蔽、评论排序、脏话过滤（`meta/facebook-pages-groups/03 "You can hide, delete or report individual comments."`，页面） | 业主开启这些设置，我们不代操作 |
| 权限过大 | `meta/meta-business-suite/01 "Ensure people have the appropriate permissions to perform their tasks."`（页面） | 我们不要 Content 权限；定期检查谁有权限 |
| 自动回复替业主发消息 | Meta 提供自动化（3.7）；课程没提风险 | 业主自己设；文案我们写；内容只含已确认事实 |

**Meta 官方"社区保护"建议的原样要点（页面）**：以 Community Standards 的五条原则为基础（Voice、Authenticity、Safety、Privacy、Dignity）；用工具管理评论；开启评论排序；屏蔽词；Instagram 的批量屏蔽和限制、置顶好评论。**课程里"保护账号、识别诈骗和冒名"那一节没有文字**（`03_protecting-online-communities.md` 只有第一课，第二课 "How to protect your account and spot scams and impersonators" 只有标题），属于缺口。

## 7. 资料缺口：课程没讲的

1. **B2B 场景的 Facebook**：这批课程里没有一课专讲 B2B 的 Facebook 群或主页；Meta 的例子都是园艺店、餐厅（`social_owned.md` §2 已提醒）。RHH 的群回帖方法是类推（业主流程自己也这么标）。
2. **群回帖的具体数字**：多久回一次、一周几条、一个群连续发多久才算"成员"、回帖占比多少算推销，课程都没给。业主文件的数字（每群每天 ≤1、每天 3–5、`channel_tests` 的 ≥12、≥4、≥2）全是业主设定或（猜测）。
3. **什么时候可以提到自己**：课程只有"先给价值、不推销"（页面），没有阶梯和时点。本笔记的阶梯是推断。
4. **如何接近群管理员**：只有"找到管理员/版主、先给价值"的一般说法（`build-brand-mental-availability-zero-click-behavior/02 "Default owner types: host, editor, moderator, organizer."`），没有 Facebook 具体做法，也没有开场话术之外的东西。
5. **被踢、被举报的成员侧经验**：Meta 只讲管理员怎么处理；怎么不被处理，课程没讲。
6. **Facebook 群里放不放链接**：课程只有 LinkedIn 的"不放链接"，Facebook 没有；主页帖放不放链接同样没有。
7. **主页 B2B 效果**：课程没有 B2B 主页的发帖频率、触达、涨粉的数字；"没有粉丝时怎么起步"除了"邀请已有好友点赞"以外没有。LinkedIn 的"个人号 >> 公司页"（b2b-demand-generation-fix-your-b2b-playbook/10_bonus-linkedin-organic.transcript.txt）能否套到 Facebook 没有证据。
8. **主页从个人号（专业模式）还是 Page 发**：Meta 同时给了两条路（meta/facebook-pages-groups/01_facebook-creator-page.md），没讲 B2B 服务商该选哪个。
9. **Reels 长度矛盾**：同一批 Meta 页面里有 60 秒和 30 秒两个说法（见 3.4）。
10. **Meta Business Suite 的界面会变**：每课都有"UI may change"的声明；planner 是否能为业主个人号发群帖、群发帖排期的具体限制，课程只写到筛选项里有 Facebook Groups。
11. **没读的课**：facebook-pages-groups 05–07（变现，和本项目无关）；instagram-organic 03、05、07、08、09（涨粉、Stories、Live、账号和洞察，Instagram 专属，本稿没用）；business-online/01 只用到"选渠道"一段。
12. **CXL 的两门课没正文**：borrowed-attention… 和 b2b-ambassador-marketing…（见第 0 节）。
13. **平台条款**：自动读 Facebook 页面、把草稿打进输入框是否违反 Meta 条款，课程没讲，本笔记没核实；业主的规则是"慢速只读、不点发送、遇验证就停"。
14. **KB 卡片**：`D:/korey_seo/kb/cards` 只有 LinkedIn 品类（`dm-linkedin`，51 张），没有 Facebook 的卡片；`conflict-followup-stop` 里提到的 Facebook 来源 fb01 不在这批（业主流程）。
15. **两条每日流程不一致**（见 4.2 第 4 点）和**主页发帖草稿目前不在 growth-weekly 里**（见 4.1）：这是流程缺口，不是课程缺口，要业主定。

## 附：用到的来源清单

- Meta：`meta/facebook-pages-groups/01、02、03、04、08`；`meta/business-online/02`（01 只读了"选渠道"部分）；`meta/meta-business-suite/01、02`；`meta/video-tutorials/01、02、03、05`；`meta/instagram-organic/01、02、04`。
- CXL：`b2b-demand-generation-fix-your-b2b-playbook` 04、07、09、10；`content-strategy-demand-generation` 21；`build-brand-mental-availability-zero-click-behavior` 01、02、07、08；`b2b-gtm-strategy-get-10m-arr` 03、07、08；`growth-strategy` 24、25、26、28、30；`run-efficient-organic-and-paid-b2b-campaigns` 09、24（借用，业主流程已引）；`applied-consumer-psychology-cialdini` 01。
- 业主流程：`korey-dm` SKILL.md、`references/08、12、06`；`korey-topics` SKILL.md（只读描述，视频选题，不用于本稿）；`growth-daily-social`、`growth-weekly` SKILL.md；`growth-feasibility/references/social_owned.md` §2、§6；RHH 的 `channel_tests/facebook_groups.md`、`channel_scorecard.meta.md`、`loops.md`、`asset_portfolio.md`、`_weekly/20270111/fb_replies.md`；KB `cards/dm-linkedin` 的 `li-owner-drafts-only`、`li-owner-comment-limits`、`li-owner-browser-pace`、`li-hub-and-spoke`、`li-owner-analytics-small-sample`、`li-content-pillars-offer`、`li-track-daily-numbers`、`playbooks/linkedin-weekly.md`。
