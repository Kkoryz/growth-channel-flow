---
name: growth-channel-ops
description: 链条第 16 步，单渠道方案。第 10 步（渠道可行性）回答"做哪些、为什么"，这一步回答"选中的渠道具体怎么做"：本季测试的 1–2 个渠道各出一份 15 节的方案（结论和角色、目标和假设、受众和现状、选点、设置清单、内容和信息、渠道内的做法、节奏、投入、衡量和过线、停线和结果处理、风险和红线、业主要做的事、线索交接、第一批交付），下季候选出轻量版，业主点名的照做。每份出内部版（带课程出处）、客户版 HTML（A4 报告，不出现课程）、摘要五行（客户方案第 6、8、10 节逐字取）和第一批草稿（只到草稿，不发）。测试卡、品牌衡量方案、前 90 天做法都在这里（原第 18 步可行性的 F10/F10a/F11 挪来）。先用第 13、14 步数据复核 SEO、AI 搜索两行。第 10 步的 34 个数字和合作渠道都有渠道手册（references/ 下 10 本；2026-12-14 补 6 个；2026-12-15 补的 6 个传统渠道只作参考、不出单渠道方案）。触发话术："单渠道方案"、"运营方案"、"渠道怎么做"、"Facebook 怎么运营"、"SEO 方案"、"商家资料方案"、"channel ops"、"第 16 步"。
---

# growth-channel-ops（第 16 步：单渠道方案）

2026-12-13 进链条（主会话链条设计 `scratch_offload/flow_fix_1213/design.md`，依据 Fable 评审第二部分）。原来的"内部运营方案"并进这里；原第 18 步可行性挪到第 10 步，它的测试卡（F10）、品牌衡量方案（F10a）、前 90 天做法（F11）挪到这一步，同一个渠道只有一处测试卡。

- **范围**：第 10 步 `channel_feasibility.csv` 里"本季测试"的渠道必做完整方案（depth: full）；"下季候选"出轻量版（depth: light，只写第 1、2、10、11 节和触发条件）；业主点名的照做，front matter 写 `owner_requested: true`，第 1 节写明第 10 步结论。不假定渠道已定（业主 2026-12-11）。
- **内部版和客户版分开**：内部版 = `plans/<channel_id>.md` 原文，课程出处写在 `〔依据：…〕` 里或"依据："开头的行；客户版 = `plan_check.py` 导出的 HTML，自动去掉这两处和"## 给业主的说明"整节。正文写给客户的理由用我们自己的话（CLAUDE.md 第 3 节第 6 条）。
- **下游**：签约后才跑（2026-12-15 起客户方案第 17 步不再读这里的摘要五行，方案按诊断纪要和第 10 步写）；growth-weekly、growth-daily-social、growth-content-pipeline 的频率、群名单、停线、测试卡读这里。

## 输入

| 来自 | 文件（相对 `businesses/<biz>/`） | 用来写什么 |
|---|---|---|
| profile | 红线整节、`copy.*`、`spokesperson`、`roles.*`、`contact_channels`、`business_model`、`money` | 红线、谁出面、能说什么价 |
| 第 0 步 | `workflows/00_intake/intake.md` | 画像 |
| 第 3 步 | `workflows/12_geo/01_facts.csv` | 设置清单和草稿里的事实只引编号 |
| 第 4 步 | `workflows/01_voc/evidence_ledger.csv`（按来源筛本渠道的原话）、`voc_themes.md` | 受众在这个渠道说什么、首批选题 |
| 第 5 步 | `workflows/01_voc/competitor_scan.csv`、`borrowable_practices.md` | 同行在这个渠道怎么做 |
| 第 6、7 步 | `positioning_statement_v2.md`、`messaging_sot.md` | 支柱落成栏目、标题、行动按钮 |
| 第 10 步 | `workflows/05_channels/channel_feasibility.csv` 该行、`feasibility_report.md` 的"衡量方案""线索交接"两节、`loops.md`、`raw/growth-feasibility/<run_id>/collected_evidence.csv` | 结论、分数、证据、通用衡量和交接 |
| 第 11 步 | `workflows/04_model/assumed_rates.csv`、`growth_model.md`、`nsm.md` 口径 | 粗算和过线值用同一套比率 |
| 第 12 步 | `workflows/06_brand_mind/pov_90d.md`、`triggers.md` | 栏目和触发词 |
| 第 13 步 | `workflows/11_seo/seo_topic_sheet.csv`、`seo_url_map.csv`、`seo_content_calendar.csv`、`briefs/` | SEO、商家资料动态、搜索型视频的选题；复核 SEO 一行 |
| 第 14 步 | `workflows/12_geo/geo_baseline.csv`、`entity_plan.md`、`citable_pages.md` | AI 搜索、目录站改错清单；复核 AI 搜索一行 |
| 第 15 步 | `workflows/13_landing/landing_spec.md` | 这个渠道把人引到哪一页 |
| 本 skill | `references/<手册>.md` | 每节的做法和课程出处 |

渠道 → 手册（`plan_check.py` 从各手册 front matter 的 `channels` 自动读，依据强弱读 `basis_<channel_id>`；一本多章的按章节标题找本渠道那章）：

| 手册 | 渠道（channel_id，按章序） | 草稿前缀 |
|---|---|---|
| `references/seo.md` | seo | `article_` |
| `references/ai_search.md` | geo | `article_`、`entity_` |
| `references/local.md` | gbp（A 章）、reviews（B 章） | `gbp_`、`reviews_` |
| `references/facebook.md` | facebook_groups、facebook_page | `fb_` |
| `references/linkedin.md` | linkedin（A）、x（B） | `li_`、`x_` |
| `references/borrowed.md` | borrowed（A）、influencer（B）、trade_shows（C）、pr（D）、own_events（E） | `bw_`、`inf_`、`ts_`、`pr_`、`ev_` |
| `references/paid.md` | google_ads（A）、meta_ads（B）、linkedin_ads（C）、shopping_ads（D）、lsa（E）、display_video_ads（F） | `gads_`、`mads_`、`lia_`、`shop_`、`lsa_`、`dva_` |
| `references/outbound.md` | abm、email、partners、referral、affiliate（E） | `abm_`、`email_`、`partners_`、`referral_`、`aff_` |
| `references/video.md` | youtube（A）、instagram（B）、tiktok（C） | `yt_`、`ig_`、`tt_` |
| `references/other.md` | reddit（A）、marketplace（B）、b2b_platforms（C）、xiaohongshu（D）、wechat（E）、public_tenders（F）、offline_ads（G） | `reddit_`、`mkt_`、`b2b_`、`xhs_`、`wx_`、`tender_`、`off_` |

- Reddit 只读，只出监听简报（`reddit_` 开头），不要求草稿目录；小红书、微信草稿正文写中文，不要求 `>` 英文块（`check_weekly.py` 按 `## ` 小节查依据标签和金额）。
- 2026-12-14 第 10 步并进现有渠道的平台按所并的那一行的手册做：Bing Places、Apple 商家资料按 `local.md` A 章；Yelp、BBB、行业目录、商会名录、Nextdoor 按 `local.md` B 章；Microsoft 广告按 `paid.md` A 章；短信、WhatsApp 群发按 `outbound.md` B 章；Quora 按 `other.md` A 章；Threads、Pinterest 自然内容按 `video.md` B 章；免费工具和计算器按 `seo.md`；演讲、客座文章按 `borrowed.md` A 章。
- 兜底：以后 rubric 新加的渠道还没有手册时，照骨架写，做法取 `growth-feasibility/references/` 对应一节的 c 项，课程依据不足的节照实标；`plan_check.py --selftest` 会报"rubric 渠道没有手册"。

采集：默认不采，只用上游和第 10 步已采的。第 4 节缺具体对象（群清单、目录站清单、地图包词）时才补采，上限 15 页，规则同第 10 步采证（只读公开页，见登录框即停该来源）。

**先查共用索引**：采之前先 `python tools/page_index.py lookup <网址> [<网址> ...] --days 14`（可一次查一批），14 天内有（输出 `HIT`）就直接读那份 raw，不再开页；补采的群清单、目录站清单取 14 天；runs.log 的 note 记复用几页。跨业务（别的 biz 采的）只复用公开页面原文，不复用别的业务的判断结论（workflows/ 下的产出）。

## 步骤

| 步 | 做什么 | 依据 |
|---|---|---|
| C01 | **定范围**：读第 10 步 csv，列本季测试（完整方案）、下季候选（轻量版）、业主点名（照做）；同时最多 1–2 个本季测试渠道，不多加 | `growth-strategy/27 "strategically test one or two channels, then per quarter"`；`growth-strategy/29 "Don't test too many channels at once."`；下季候选不永远放着：`b2b-gtm-strategy-get-10m-arr/07 "Don't discount channels forever"`；轻量版只写四节课程没讲：Fable 评审第二部分第 1 节（主会话链条设计 2026-12-13） |
| C02 | **复核 SEO、AI 搜索两行**：第 10 步这两行是免费信号打的分，标着"待第 13、14 步复核"。用第 13 步已付费查过的量和排名、第 14 步 AI 基线重看相关度和潜在触达；和第 10 步结论冲突（例：本季测试的 SEO 查下来成交词不到 15 个，或 AI 基线显示买家根本不问 AI；量够但词集中在副业务线、和第 6 步定位不一致也算，改主次时写明）就写 decisions 和 owner_queue，方案第 1 节标"复核：……，和第 10 步结论不一致，待业主定"，不自动改排名、不改 csv | 先问有没有需求：`bottom-funnel-seo-strategies-win-tough-niches/03 "do you even have demand out there for the thing that you offer?"`；不改排名、冲突交业主课程没讲：主会话链条设计 2026-12-13 |
| C03 | **第 1 节 结论和角色**：开头放 `{.score}` 表一行（渠道 / 相关度 / 竞争能力 / 潜在触达 / 总分（满分 30）/ 结论 / 资源匹配（参考，不计入总分）），和 csv 逐字一致，列序同第 10 步报告；资源格有"资源不够"的照抄；品牌渠道（2026-12-24 起第 10 步另评、不打分）这一行是 渠道 / 买家每周在 / 进得去 / 结论；写"增长渠道"或"品牌渠道"、和哪个渠道共用资源（第 10 步组合检查）、复核结论 | 增长和品牌指标不同：`growth-strategy/26 "Brand and growth have their own KPIs."`；测试期和常规渠道要分清：`growth-strategy/28 "when is the channel an ongoing channel"` |
| C04 | **第 2 节 目标和假设**：增长渠道写测试卡前半：**目标**（为什么测这个渠道）、**假设**（四段式："因为（已有证据）→ 我们在这个渠道试什么 → 预期谁的什么行为变化 → 用什么衡量"）、**测试时长**（1–3 个月，含启动、学习和购买周期；第几个月看什么按期限列，"第 2、3 个月"只是课程举例）。成交周期比测试期长时期限不变，成功标准改看先导指标和中间动作（约谈数、合格线索数）。品牌渠道写 **目标**（让哪些人知道我们、记住什么），不套增长测试卡 | 只用于增长渠道：`growth-strategy/28 "this is purely for the growth channels you want to try out"`、同课 `"Why are you testing this channel?"`；四段：`strategic-research-experimentation/10 "There are four main parts to every hypothesis."`；时长：`growth-strategy/28 "Are you going to give it one, two, three months?"`；时长里算进启动、学习和购买周期，成交周期长时改看先导指标：课程没讲期限和成交周期怎么挂钩：Claude 规则（待找课），找课关键词：long sales cycle channel test leading indicators; platform learning phase test duration；品牌另测：`growth-strategy/28 "they should be tested in a different way"` |
| C05 | **第 3 节 受众和现状**：画像在这个渠道的行为证据（第 4 步原话编号）、自家账号或页面现状（第 10 步采证，带采集日期）、同行在这里怎么做（第 5 步） | `b2b-gtm-strategy-get-10m-arr/03 "where does my ICP spend time?"`；看实际行为不靠自述：`borrowed-attention-winning-pipeline-zero-click-environment/01 "it's important to look at the reality of where people spend their time"` |
| C06 | **第 4 节 选点**：具体到名字（词和页面、类目和地图包词、目录站、群名、话题和人、目标名单），写成表，第一列是对象原文，每个都要能在上游产出或 raw 里找到；完整方案至少 5 个 | 选买家每周都在、说得出谁管的地方：`build-brand-mental-availability-zero-click-behavior/08 "pick where your ICP shows up weekly, and you can name the owner."`（页面）；不看规模看合不合适：`build-brand-mental-availability-zero-click-behavior/02 "Rule: ignore audience size. Choose fit and access."`（页面）；每个对象可追到上游课程没讲：Fable 评审第二部分第 5 节"不是模板"（Claude 规则（待找课），找课关键词：channel plan specificity; targeting list audit） |
| C07 | **第 5 节 设置清单**：账号、资料、追踪逐项成表，每行写谁做、要不要业主登录，内容引事实编号（F 开头）或写"待业主给" | 先列清单分清权限和责任：`cro-agency-masterclass/08 "Use a checklist for scope, access, tools, communication, and reporting."`（页面）；权限给够不给多：`meta/meta-business-suite/01 "Ensure people have the appropriate permissions to perform their tasks."`（页面）；事实只引编号课程没讲：CLAUDE.md 第 3 节通用红线 1、growth-weekly 草稿规则 |
| C08 | **第 6 节 内容和信息**：第 7 步支柱落成本渠道的栏目和格式；首批 8–12 个选题成表，每行挂选题编号（T）、原话编号（E）或事实编号（F）；挑已经有反响的内容换形式复用 | 买家反复问的变内容：`content-strategy-demand-generation/17 "What questions are you just sick and tired of answering?"`；复用见效的：`free-webinar-aeo-geo-best-practices-what-works-2026/01 "Take one piece of content that's working and repurpose it in different format."` |
| C09 | **第 7 节 渠道内的做法**（各渠道差别最大的一节，取手册第 7 节）：社区类写参与阶梯和回帖规则，搜索类写页面和资料优化，广告类写账户结构和出价，外联类写触达节奏。课程之间有冲突的写明选了哪种、为什么。各渠道照对应手册第 7 节（原 F11 的规则已并进手册：LinkedIn 以持续为主、不追爆款，前 90 天按先导指标判断；定向开发触达由业主本人发；X、Reddit 课程依据不足，只写最小动作（读群规、只读监听）） | 测试期按渠道专门课的起步顺序：`growth-strategy/28 "Don't get caught in optimization phase"`；LinkedIn 持续比爆款要紧：`free-webinar-aeo-geo-best-practices-what-works-2026/01 "virality here is not a major factor. Consistency is."`；LinkedIn 冷流量前 90 天转化少：`why-b2b-ads-fail-and-how-make-sure-yours-dont/01 "converting a ton of that traffic in the next 90 days"`；定向开发：`abm-get-roi-6-weeks/10 "there is an exponentially higher likelihood that they already know you exist"`；Reddit 先读群规：`whitespark/guides/05 "adhere carefully to guidelines published by the groups within Reddit"`（页面）；Reddit 只读监听：`build-brand-mental-availability-zero-click-behavior/07 "setting up alerts for discussion around trigger events"`；X 不当流量渠道：`content-strategy-demand-generation/13 "the traffic benefits are a bit overstated"`；B2B 视频回报周期、X 和 Reddit 起步顺序课程没讲：Claude 规则（待找课），找课关键词：B2B video ROI payback period; Reddit B2B marketing |
| C10 | **第 8 节 节奏**：90 天分周表；每周、每天谁做什么；哪些交给 growth-weekly（每周草稿）、哪些交给 growth-daily-social（每天扫、挑、填框） | 阶段节点：`growth-strategy/29 "after 2 months we expect X, after 3 months Y"`；批量写好存草稿：`meta/meta-business-suite/01 "create posts and stories in batches and save them as drafts"`（页面）；交给哪个 skill 课程没讲：growth-weekly、growth-daily-social 现有分工 |
| C11 | **第 9 节 投入**：我们和业主各自每周几小时；**预算和资源**：预算栏必填。每月测试预算直接抄第 10 步 F09 那行账（广告费 + 工时成本，同一个数），标"估计"，写依据（对手或行业数据、平台公开价、工时 × 时薪）和把握度高 / 中 / 低，测完用真实花费替换；金额、依据、把握度写在"## 给业主的说明"的"预算估计"一行（客户版不出金额，第 9 节只写"每月测试预算：开测前一起定，我们先给估计"）；付费渠道写清这笔测试预算输光也能接受，再加每日上限；工时按第 10 步 F09 的时薪折成钱，算进含工时获客成本（和 C12 粗算同一个数）。开测前把期限、预算、成功标准、前几周可能很差这四件事和业主过一遍，业主点头才开测 | 时间也算成本：`growth-strategy/29 "Time is money, too."`；付费测试要输得起：`plan-validate-and-scale-your-ppc-campaigns/16 "be willing to lose their entire ad budget on the test"`；预算开测前讲好：`growth-strategy/28 "which was really good to discuss upfront"`；和业主过一遍：`growth-strategy/28 "walk through with the stakeholders"`；预算标估计、写依据和把握度：课程没讲：业主 2026-12-23（替换 2026-12-11"方案不定预算"）；我们和业主分开写小时数、客户版不出金额、每日上限、预算直接抄 F09 那行账、业主点头才开测课程没讲：Claude 规则（待找课）（课程只说开测前带干系人过一遍、能减少担心），找课关键词：channel test budget approval; daily budget cap new campaign; stakeholder sign-off test plan |
| C12 | **第 10 节 衡量和过线**：增长渠道写 **成功标准**（开测前写死，主指标一个、次要一两个，按阶段分）、**合格线**（获客成本和客户价值的比值，取第 10 步 F09 ①，开测前和业主定好；用比值是因为客户价值会随数据变好，课程例子 1:5 只是一个品牌的数，不当默认值）、**每月获客成本目标**（期限几个月就列几个月，每月一个含工时获客成本目标，按合格线比值换算；成交周期比测试期长时改成每月单条合格线索成本目标；最后一个月接近最高可接受获客成本且在下降的算"再测一轮"，不算失败）、**阶段基准**（每月主指标到多少）、**粗算**（触达 → 线索 → 客户 + 每月工时，比率用第 11 步 `assumed_rates.csv`，客户版只写量级，不写"例子比率"）、先导指标和预期值。品牌渠道写 **衡量指标**（认知、互动、品牌搜索随时间变化、直接访问、提及、自报来源；转化只作参考）、**基线**（开始前记一次）、**复查节点**（第 3 个月看方向、第 6 个月定去留）。怎么记引第 10 步报告"衡量方案"一节，只写本渠道的差别。量小不做显著性检验：先导指标、业主的定性反馈、前后对比互证（前后对比的 20% 只是讲师对低流量客户的经验：变化 20% 以上大概率是改动带来的，只作参考、不当硬门槛） | 事先定标准：`strategic-analytics-framework-ga4/03 "Defining success at the end of the campaign is too late"`；预期值先写：`strategic-analytics-framework-ga4/03 "make these predictions before the campaign starts"`；每月获客成本目标：`growth-strategy/28 "with monthly cost of acquisition goals"`；合格线用比值：同课 `"framed this as a ratio rather than just the static cost of acquisition"`；中间几个月目标怎么递减、最后一个月和上限怎么比课程没讲：Claude 规则（待找课），找课关键词：ramp CAC target by month new channel test；测试期不求马上达标：`growth-strategy/28 "a week or two getting to a sustainable CAC"`；粗算：`growth-strategy/29 "back-of-the-napkin math is often enough"`；先导指标：`fix-abm-measurement-funnel-attribution-and-outcome-modeling/02 "Pick 3 to 5 leading indicators that show progress before revenue"`；流量小看小转化：`b2b-experimentation-overlooked-growth-lever/01 "optimize for micro conversions if you don't have enough traffic"`；前后对比门槛：`cro-agency-masterclass/11 "If it's 20% or more, it's probably because because of you"`；品牌指标：`growth-strategy/26 "looking at more awareness and engagement KPIs"`、同课 `"such as brand searches over time"`；替代指标：`borrowed-attention-winning-pipeline-zero-click-environment/01 "track proxies such as direct traffic branded search number of mentions"`；做前做后：`brand-strategy/04 "before we do an effort in a specific channel versus after"`；3–6 个月：`align-sales-marketing-and-leadership-b2b/02 "Brand recall takes three to six months of dedicated effort"`；三者怎么互证、主指标一个次要一两个、成交周期长改成单条合格线索成本目标、粗算比率只用第 11 步那张表、品牌第 3 个月看方向第 6 个月定去留课程没讲：Claude 规则（待找课）（课程只说品牌认知要 3–6 个月），找课关键词：low volume testing without statistical significance; triangulate qualitative quantitative; brand channel review cadence |
| C13 | **第 11 节 停线和结果处理**：**结果怎么处理** 写成表：高于、达标、低于各做什么。达到事先写好的成功标准 = 转成常规渠道（不再算测试），再排下一个测试；从小额测试进入正式投入前，同一结果复验一次。没达标不一定停：先导指标明显不行、或差得远时，退一步回到第 10 步的粗算，找出估错的那一项（点击单价、转化率……），做大的改动（换素材、换落地页、换报价）再测，不做小优化；大改之后仍明显不行才停。同测两个渠道时，第 6 周（课程例子，对应 3 个月期限）看哪个潜力大，集中到那一个。**怎么测**（增长）或 **怎么做**（品牌）写想法清单：把这个渠道里能试的各方面都列进去（不同格式、不同角度、同平台的其他广告形式），测期内都试到，第一招不灵就换下一招，免得期末才发现漏了一种打法；品牌渠道边做边调，不因前几个月没询价就停，允许更大胆的内容想法 | 成功就继续、转常规：`growth-strategy/28 "What does success really look like, and when will you continue it?"`、同课 `"is it still in the testing phase?"`；复验一次再进下一层（课程讲的是小额测试金字塔的每一层，不是渠道期末）：`experimentation-led-gtm/03 "just because you got success once doesn't mean you go on to the next stage"`；同测两个第 6 周切断：`growth-strategy/28 "which one showed the most potential at six weeks in"`；回到粗算找估错：`growth-strategy/28 "Go back to your initial calculations"`；不做小优化：`growth-strategy/28 "rather than just do small little optimizations"`；结论写下一步：`advanced-experimentation-masterclass/05 "Are you going to iterate? Are you going to implement"`；没达标不一定停：`growth-strategy/28 "You don't necessarily need to stop it."`；差远了退一步做大改：同课 `"really take a step back and make major improvements"`；各方面都试到：同课 `"you've really tried all the different areas"`；大改后仍明显不行才停：`b2b-experimentation-overlooked-growth-lever/01 "also pull the plug"`；先测差别大的人群再收窄（人群层，不是做法风险）：`experimentation-led-gtm/03 "begin with really big swings, really crazy. Different crowd."`；一次测试定不了生死：`growth-strategy/29 "One test doesn't determine whether a channel works for you."`；品牌边做边调：`brand-strategy/04 "test, learn and adjust your plan along the way"`；敢做大想法：`growth-strategy/26 "we'll be scared to do these bigger and riskier ideas"`；结果表的写法、复验一次的次数、大改之后仍不行才停、品牌不因前几个月没询价就停课程没讲：Claude 规则（待找课），找课关键词：channel test result decision table; when to kill a channel test |
| C14 | **第 12 节 风险和红线**：平台规则、身份、隐私、权限（手册第 12 节）+ profile 红线整节；我们不拿发布权限；客户版只写职务不写第三方姓名，不负面点名同行和第三方站 | 不冒充身份：`meta/facebook-pages-groups/03 "You can’t use Facebook to misrepresent who you are or what you’re doing."`（页面）；不点名个人：同课 `"Content can’t identify individuals by name, convey their personal information or facilitate identity theft."`；不拿发布权限、不负面点名课程没讲：业主红线（publish 硬停）、growth-proposal 不负面点名规则 |
| C15 | **第 13 节 业主要做的事**：登录、批准、出镜、给事实，逐条写每周花多少分钟；要业主登录的进 owner_queue（login） | `cro-agency-masterclass/08 "You cannot optimize if you don't have access to data."`；分钟数课程没讲：Claude 规则（待找课），找课关键词：client time commitment agency retainer; client onboarding responsibilities |
| C16 | **第 14 节 线索交接**：引第 10 步报告"线索交接"一节，只写本渠道入口的差别（电话、私信、表单、预约按钮）和谁几分钟内跟 | `experimentation-led-gtm/18 "within like 2 to 5 minutes"`；两三个筛选问题：`experimentation-led-gtm/18 "What are the 2 or 3 questions I could ask"`；自报来源开放填写：`b2b-gtm-strategy-get-10m-arr/08 "an open text field in our demo form"` |
| C17 | **第 15 节 第一批交付 + 草稿**：列文件清单；草稿放 `plans/<channel_id>_drafts/`，按 growth-weekly 格式（`>` 英文块 + `中文：` 行 + 依据标签），文件名按上面对照表的渠道前缀（`plan_check.py` 的 `DRAFT_PREFIX` 登记，前缀不对不过），过 `check_weekly.py`；Reddit 没有草稿目录。设置类文字（简介、描述、按钮、自动回复）也写成草稿，由业主自己去填 | 主页简介字数：`meta/facebook-pages-groups/01 "This section has space for 255 characters."`（页面）；商家资料描述字数：`brightlocal/gbp-handbook/10 "Do not exceed 750 characters in the description field."`；草稿格式和"业主自己去填"课程没讲：growth-weekly 草稿规则 + 业主 12-07（草稿只进输入框、不发送） |
| C18 | **客户版和摘要五行**：内部版写完后写 `plans/<channel_id>.summary.md`，正好五行：`做什么：`、`多久一次：`、`先交什么：`、`过线值：`、`你们要做的事：`，数字和客户版正文一致；profile 语言是英文的可另写 `<channel_id>.en.md`（客户版英文，可选，脚本有就一起查和导出；第 17 步出英文方案时再补） | 课程没讲：业主 2026-12-11（客户版不出现课程）；五行格式：Fable 评审第二部分第 2 节（客户方案第 6、8、10 节逐字取，脚本比对） |
| C19 | **扮业主读**：开一个子任务只给客户版正文，答三个问题：下周一我要做什么、每周花多久、怎么算成功；有一个答不出就改，最多两轮；三条答案写进 front matter `reader_check` | 课程没讲：growth-proposal P5 的扮客户读做法（Fable 评审第二部分第 5 节"读得懂"） |
| C20 | **检查和导出**：`python .claude/skills/growth-channel-ops/tools/plan_check.py <biz> <channel_id> [--agency <代理业务>]` 到 `RESULT PASS`（全过才导出 `plans/export/<channel_id>.zh.html`）；所有方案过后跑 `--all` 重写 `plans/_index.md`（链条表的状态文件）；台账照 CLAUDE.md 4.3 | `map-measure-and-prepare-workflows-ai/02 "QA checkpoints to protect the final output before launch"`（页面） |

## 方案文件格式（`workflows/05_channels/plans/<channel_id>.md`）

front matter 照 CLAUDE.md 4.2，另加：

```
channel: gbp
depth: full                 # full | light
role: growth                # 和第 10 步 csv 一致：growth | brand
handbook: local#gbp
owner_requested: false
owner_gate: publish
weak_reason:                # 只在 approved_weak 时写：owner_facts | evidence | quality
reader_check:
  - 下周一要做什么：……
  - 每周花多久：……
  - 怎么算成功：……
```

正文：`# <品牌> <渠道名>方案`，然后 `## 1. 结论和角色` … `## 15. 第一批交付`（名称和顺序固定，轻量版只写 1、2、10、11 节），最后 `## 给业主的说明`（数据路径、估计项、复核冲突，导出时整节去掉）。

写法：
- 写给客户，称"你们"。正文不出现文件路径、字段名、"第 N 步"、"推断""猜测""例子比率"；估计的数写"估计，第一个月数据出来后替换"。课程出处只在〔依据：…〕里。
- 第 4、5、6 节用表格（plan_check 按表格查对象、事实编号、选题编号）。表格第一列写对象原文（词、站名、群名），不加修饰。F、E、T 编号写在单元格里的〔依据：…〕中，检查认、客户版不显示。
- "课程没讲：…"同样写在〔依据：…〕里（写在外面会被客户版的课程说法检查拦下）。〔依据〕单独成一个列表项时，导出后会留下空项，plan_check 会报，改成跟在正文句子后面。
- 数字只用上游产出、profile、手册里有的；粗算结果客户版只写量级。
- 不点名第三方个人（只写职务），不负面点名同行和第三方站（写"其中一个目录站"）。
- 客户版是 A4 分页的报告，6–10 页，不做幻灯片。

## 产出

- `workflows/05_channels/plans/<channel_id>.md`：内部版（状态信息在 front matter）。
- `workflows/05_channels/plans/<channel_id>.summary.md`：摘要五行（客户方案读）。
- `workflows/05_channels/plans/<channel_id>_drafts/`：第一批草稿和设置文字。
- `workflows/05_channels/plans/export/<channel_id>.zh.html`（另有 `.en.html`）：客户版。什么时候给客户（随方案当附件，还是签约后第一周交）待业主定。
- `workflows/05_channels/plans/_index.md`：链条表第 16 步的状态文件，`plan_check.py --all` 生成。
- 台账：`ledger/runs.log` 一行；引用进 `citations.csv`；估计项、复核结论、取舍进 `decisions.md`；要业主做的（登录、加群、批准、给事实）和复核冲突进 `owner_queue.md`。

## 硬停

- publish：只到草稿。ego lite 只能把字填进输入框，不按发送、不点发布、不点 Schedule。发给客户也是 publish。
- login：不替业主登录、注册、认领档案、加群、答入群问题。
- 不编经历、案例、数字；事实只引事实表编号；价格只用 `copy.price_phrases`。

## 自动通过条件

- 本季测试的每个渠道都有完整方案，`plan_check.py <biz> <channel_id>` 输出 `RESULT PASS`（渠道合法、15 节齐全、字段齐全、和第 10 步一致、每节有出处且引语核对通过、不是模板、客户版干净、数字有来源、两家不雷同、草稿过 check_weekly、扮业主读三问答上、摘要五行）；`plan_check.py <biz> --all` 输出 `RESULT PASS`。
- SEO、AI 搜索的方案第 1 节写了复核结论；和第 10 步冲突的已写 decisions 和 owner_queue。
- 只差"依据不足"（手册"没有课"的节加方案里只有 Claude 规则的节超过 6 节）或卡在业主事实时设 `approved_weak`，写 `weak_reason`。

## 边界

- 只读：不加群、不关注、不点赞、不评论、不发帖、不私信、不建档案。
- 不用付费接口：搜索量只用第 13 步已查过的。
- 不改第 10 步的 csv 和排名；复核冲突交业主。
