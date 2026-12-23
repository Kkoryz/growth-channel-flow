---
skill: growth-feasibility
version: 1
run_id: 20261224-0117-growth-feasibility
created: 2026-12-24
status: approved
mode: industry_input
fetch: on   # 本次用 WebSearch、WebFetch 只读公开页代替 ego lite（任务指定），不登录、不付费
inputs:
  - profile.md@v1
  - workflows/_setup/setup.md@20261223-1735-growth-chain
  - workflows/00_intake/intake.md@20261223-1724-growth-intake
  - workflows/00_intake/hangouts/hangout_map.md@2026-12-23（无 run_id）
  - workflows/00_intake/hangouts/evidence.csv@2026-12-23（无 run_id）
  - workflows/00_intake/hangouts/llm_hypotheses.csv@2026-12-23（无 run_id）
  - raw/growth-feasibility/20261223-1737-growth-feasibility/collected_evidence.csv@20261223-1737-growth-feasibility
  - raw/growth-feasibility/20261224-0117-growth-feasibility/abm_rates_casl.txt@20261224-0117-growth-feasibility
outputs:
  - workflows/05_channels/channel_feasibility.csv
  - workflows/05_channels/rescore.csv
  - workflows/05_channels/loops.md
  - workflows/04_model/assumed_rates.csv
  - workflows/05_channels/feasibility_report.md
  - workflows/05_channels/export/feasibility_report.zh.html
unknowns:
  - Google 关键词规划工具里的月搜索量和点击单价（要登录；第 13 步付费查）
  - LinkedIn、Meta 广告按职位和兴趣能匹配多少人（要开户，login）
  - Facebook 业主群的成员数、近 30 天帖子和群规（要登录加群）
  - Meta 广告资料库、Google 广告透明中心里同行投不投（页面要脚本渲染，本次没采到）
  - 真 AI 搜索平台（ChatGPT、Perplexity 等）对买家问题点不点名服务商（本次用网页搜索代替，第 14 步复核）
  - SiteMinder 专家目录页（403）、Reddit（403）、加拿大反垃圾邮件法监管机构原页（403，只读了搜索摘要）
  - 播客各台集数、更新频率和收听量（只核了存在）
  - 现有少量客户是哪类酒店、在哪些城市（定向开发第一批熟账户名单从这里起，业主事实）
assumptions:
  - 经营阶段按行业输入模式默认：已有少量客户、还没有稳定的获客渠道；没有广告预算、没有专人做营销（假设，待业主一句话确认）
  - 远程线上交付，没有门店、不上门，所以 Google 商家资料和本地服务广告不做（假设，待业主一句话确认）
  - 托管月费估计 $500–$2,500、中档 $1,200，毛利五成，平均合作 20 个月（假设，待业主一句话确认）
  - 营销工时时薪估计 $35–$80、中档 $50（假设，待业主一句话确认）
  - 门槛里只因缺预算、缺人手、缺技能判 wait 的一律改 pass、资源打低（业主规则 2026-12-21；不是业主对本业务的确认）（假设，待业主一句话确认）
  - 美国证据也算渠道证据（markets.primary 写 CA US）（假设，待业主一句话确认）
  - 定向开发的触达由业主本人发出，我们只出名单、快照和草稿（假设，待业主一句话确认）
owner_gate: login
citations:
  - growth-strategy/24 "We're not going to prioritize anything yet."
  - growth-strategy/24 "There's five parts to it."
  - growth-strategy/24 "Note that I don't say competitor"
  - growth-strategy/24 "similar size, target audience, pricing, purchase journey"
  - growth-strategy/24 "seeing if there's any case studies online"
  - growth-strategy/24 "It doesn't mean it will work for us"
  - growth-strategy/24 "emerging channels can be a lot cheaper"
  - growth-strategy/24 "a new channel is not a loop"
  - growth-strategy/25 "were they product driven or non product driven"
  - growth-strategy/26 "prioritize them separately and work on them separately"
  - growth-strategy/27 "the more evidence there is, the higher we score it."
  - growth-strategy/27 "for bigger channels with high competition, we tend to score it as a lot lower"
  - growth-strategy/27 "strategically test one or two channels, then per quarter"
  - growth-strategy/27 "about three to four on the acquisition side eventually"
  - growth-strategy/27 "A channel isn't an individual part."
  - growth-strategy/27 "Loops require momentum."
  - growth-strategy/28 "what is the expected cost of acquisition?"
  - growth-strategy/28 "an extra 800 in extra costs"
  - growth-strategy/28 "starts a lot of good discussions"
  - growth-strategy/29 "Either the costs are too high or the audience is too small."
  - growth-strategy/29 "back-of-the-napkin math is often enough"
  - growth-strategy/29 "Time is money, too."
  - growth-strategy/29 "You need both."
  - growth-strategy/29 "As a startup, you’ll likely lean more on short-term experiments"
  - growth-strategy/29 "Once you’ve shortlisted a channel"
  - cro-and-experimentation/04 "less important that we're right about those rankings than we're consistent"
  - validate-scale-your-linkedin-ads/08 "between about 20,000 to 100,000, you're doing great"
  - abm-get-roi-6-weeks/01 "Second, is a lack of dedicated resources."
  - abm-get-roi-6-weeks/02 "it's likely better to start with Pipeline or customers"
  - abm-get-roi-6-weeks/06 "start ad programming one to two weeks before you start outbound"
  - abm-get-roi-6-weeks/09 "Prove the concept and then invest in the right tooling to scale it."
  - abm-get-roi-6-weeks/10 "there is an exponentially higher likelihood that they already know you exist"
  - build-all-bound-marketing-engine/08 "Standard cold outbound yields a 3% reply rate"
  - build-all-bound-marketing-engine/15 "Does it avoid asking for a meeting too early?"
---

# 酒店线上运营托管：数字营销渠道可行性研究（试跑）

## 1. 一页结论

{.kpi}
| 评估渠道数 | 本季测试 | 下季候选 | 不做 |
|---|---|---|---|
| 34 | 2 | 2 | 4 |

- 本季先测两个：**定向开发**（增长：点名目标酒店，一对一发邮件、打电话或上门）和**借势**（品牌：业主常听的播客、协会通讯、行业媒体客座文章）。
- 下季候选：**Google 搜索广告**和 **SEO 自然搜索**。Google 搜索广告和定向开发只差 0.5 分，定了测试预算就可以提前。
- 不做：Google 商家资料、Google 本地服务广告（远程交付，没有当面服务地址）、B2B 平台（卖的是服务）、公开招标门户（买家是私营业主）。
- 这一版按"已有少量客户、还没有稳定的获客渠道"来评：要先有客户才能做的定向开发、客户转介绍、媒体报道都过了门槛，定向开发因此排到增长渠道第一。
- 所有渠道的资源都标了"资源不够"：按没有预算、没有专人来评。定向开发最先要补的是人手：名单、快照和草稿我们出，发送、打电话和上门要你们本人来。

## 2. 我们怎么评

- 先把 34 个可能的渠道全部列上，不预先排除，再逐个收窄。〔依据：growth-strategy/24 "We're not going to prioritize anything yet."〕
- 每个渠道先过门槛：成本明显太高或买家明显太少的不做；条件还没到的（还没有订阅名单、还没找到活跃版块、网站访客还太少）放进待测清单并写清什么时候再看；只是缺预算、缺人手、缺技能的照常打分，在资源格标"资源不够"。〔依据：growth-strategy/29 "Either the costs are too high or the audience is too small."〕
- 经营阶段按"已有少量客户、还没有稳定的获客渠道"评：门槛里要求"先有客户""先弄清哪类客户最合适"的渠道，按条件已到处理。你们的实际阶段不同，结论要重评。
- 过了门槛的打三项分，每项 1–10 分（可一位小数），总分满分 30：
  - 相关度：买家在这个渠道的证据越多越高（买家原话、平台数据、同类服务商在不在）；
  - 竞争能力：同类服务商越少、越容易被看到越高；
  - 潜在触达：能接触到的对口业主越多越高（企业客户按人数分档：2 万以上最高，300 人以下最低）。
  〔依据：growth-strategy/27 "the more evidence there is, the higher we score it."；validate-scale-your-linkedin-ads/08 "between about 20,000 to 100,000, you're doing great"〕
- 资源匹配也打分，但只作参考，不计入总分、不影响排名；低于 5 分的标"资源不够：缺什么"。
- 1–10 分每两分一档，每档都写了定义；同一张表所有渠道用同一把尺子，前后一致比打得准更要紧。〔依据：cro-and-experimentation/04 "less important that we're right about those rankings than we're consistent"〕
- 增长渠道（看询盘和签约）和品牌渠道（看认知、互动和品牌搜索）分两张表排，不跨表比。〔依据：growth-strategy/26 "prioritize them separately and work on them separately"〕
- 两张表的前三名请另一个人只看证据重打了一次，前两名和先后要一致才算定。
- "把握低"指这个分靠判断多、实测证据少（三项里有两项以上没有采到数据）。
- 线下渠道（展会、商会、赞助、自办活动、电话陌拜）照常打分，只作参考，不在我们的服务范围。

## 3. 增长渠道评分

{.score}
| 渠道 | 相关度 | 竞争能力 | 潜在触达 | 总分（满分 30） | 结论 | 资源匹配（参考） |
|---|---|---|---|---|---|---|
| 定向开发（ABM：点名目标客户 + 一对一触达） | 5.5 | 6.5 | 6.0 | 18.0 | 本季测试 | 3.0 资源不够：缺人手 |
| Google 搜索广告 | 6.0 | 6.0 | 5.5 | 17.5 | 下季候选 | 3.0 资源不够：缺预算 |
| 联盟和佣金推荐 | 5.5 | 7.0 | 4.0 | 16.5 | 待测清单（条件没到） | 4.0 资源不够：缺人手 |
| LinkedIn 广告 | 5.0 | 6.0 | 5.5 | 16.5 | 待测清单 | 2.0 资源不够：缺预算 |
| LinkedIn | 5.0 | 5.0 | 6.0 | 16.0 | 待测清单 | 3.5 资源不够：缺人手 |
| 评论和目录站 | 4.5 | 6.5 | 5.0 | 16.0 | 待测清单 | 4.0 资源不够：缺人手 |
| 电话陌拜和上门拜访 | 4.0 | 6.0 | 6.0 | 16.0 | 传统渠道参考 | 2.5 资源不够：缺人手 |
| Meta 广告 | 4.5 | 6.0 | 5.0 | 15.5 | 待测清单 | 2.5 资源不够：缺预算 |
| 客户转介绍（线上推荐计划） | 6.0 | 7.0 | 2.0 | 15.0 | 待测清单 | 4.0 资源不够：缺人手 |
| 展示、视频和其他平台广告 | 3.0 | 6.0 | 4.0 | 13.0 | 待测清单（条件没到） | 2.5 资源不够：缺预算 |
| Facebook 群 | 5.5 | 5.0 | 2.0 | 12.5 | 待测清单 | 3.0 资源不够：缺人手 |
| 微信（公众号、视频号、社群） | 3.0 | 7.0 | 2.5 | 12.5 | 待测清单（条件没到） | 3.0 资源不够：缺人手 |
| Google 商家资料 | — | — | — | — | 不做 | — |
| B2B 平台（阿里国际站等） | — | — | — | — | 不做 | — |
| 公开招标门户 | — | — | — | — | 不做 | — |
| Google 本地服务广告 | — | — | — | — | 不做 | — |

- **定向开发**：投资者在业主论坛里直接问"能不能推荐几家能管店的公司"、说"宁愿请专业管理"；加拿大独立酒店约 5,440 家，名字和联系方式大多公开，可以逐家点名；同类托管服务商很少这样一家一家开发。要你们本人发出和跟进，所以资源不够。
- **Google 搜索广告**：业主会上网搜管理公司（论坛里有人直接建议"去搜你所在地区的管理公司"），搜索自动补全里也有"收益管理公司""最好的收益管理公司"这类找服务商的词；自然结果被行业媒体和软件厂商占着，加拿大专做独立酒店托管的服务商站点很少。搜索量要开测时用关键词工具核。
- 两者接近，取定向开发是因为：你们已经有少量客户，说得出哪类酒店最合适，第一批名单可以从这些客户的同类酒店、同城同行和介绍人起步，回复会比陌生名单高；定向开发主要花人力，不用先拿出一笔输光也能接受的广告预算，而搜索广告现在正卡在没有测试预算上。定了测试预算，搜索广告可以提前上（见第 7 节）。
- **LinkedIn 广告**：能按业主、总经理、资产经理的职位定向，但没有业主在 LinkedIn 上找运营方的直接证据，每月要数千美元、撑几个月才看得出结果，先放待测清单。
- **客户转介绍**：业主找代管人常靠朋友推荐，同类服务商很少做线上推荐计划；但现在客户只有几家，能推荐的人少，排在后面。先在定向开发里请现有客户介绍同行，有了更多激活客户再搭推荐计划。
- **LinkedIn 自然内容**：酒店从业者群很大，但业主专群没找到，相关度只算间接证据。
- **评论和目录站**：有对口名单（酒店科技评测站的收益服务名单、外包代理评测站的酒店行业分类），名单上的服务商都没有评价，进去不难；但没有买家说选服务商前会看这些站。现有客户可以先请评价。
- **Meta 广告**：家庭汽车旅馆业主在 Facebook 上，但能不能按兴趣找到对口业主、同行投不投都没采到。
- **Facebook 群**：业主群存在，但成员数、群规要登录才看得到，触达按看不到打低。
- 门槛不过的四个见第 8 节。

## 4. 品牌渠道评分

{.score}
| 渠道 | 相关度 | 竞争能力 | 潜在触达 | 总分（满分 30） | 结论 | 资源匹配（参考） |
|---|---|---|---|---|---|---|
| 借势（播客、通讯、社区、活动） | 7.0 | 5.5 | 8.0 | 20.5 | 本季测试 | 3.5 资源不够：缺人手、缺预算 |
| 商会和线下人脉（商协会、BNI） | 7.5 | 6.0 | 6.0 | 19.5 | 传统渠道参考 | 3.0 资源不够：缺人手、缺预算 |
| SEO 自然搜索 | 6.0 | 6.5 | 5.5 | 18.0 | 下季候选 | 3.5 资源不够：缺人手、缺技能 |
| 合作伙伴 | 5.5 | 6.0 | 6.5 | 18.0 | 待测清单 | 3.5 资源不够：缺人手 |
| 展会和行业刊物 | 7.0 | 5.0 | 5.0 | 17.0 | 传统渠道参考 | 2.0 资源不够：缺预算 |
| Reddit 和论坛 | 6.5 | 7.0 | 3.0 | 16.5 | 待测清单（条件没到） | 4.0 资源不够：缺人手 |
| PR 和媒体报道 | 5.0 | 5.0 | 6.5 | 16.5 | 待测清单 | 3.0 资源不够：缺人手 |
| 赞助（社区活动、球队、展会） | 5.0 | 5.0 | 5.0 | 15.0 | 传统渠道参考 | 2.0 资源不够：缺预算 |
| YouTube | 4.0 | 7.0 | 4.0 | 15.0 | 待测清单 | 2.5 资源不够：缺人手、缺技能 |
| AI 搜索（GEO） | 4.0 | 6.0 | 4.0 | 14.0 | 待测清单 | 3.0 资源不够：缺人手、缺技能 |
| 自办活动和自建社群 | 4.0 | 6.0 | 4.0 | 14.0 | 传统渠道参考 | 2.5 资源不够：缺人手 |
| Facebook 主页 | 3.5 | 6.0 | 4.0 | 13.5 | 待测清单 | 3.0 资源不够：缺人手 |
| 达人和 UGC | 3.5 | 6.0 | 4.0 | 13.5 | 待测清单 | 3.0 资源不够：缺预算 |
| 小红书 | 2.5 | 8.0 | 2.0 | 12.5 | 待测清单（条件没到） | 3.0 资源不够：缺人手、缺技能 |
| 邮件订阅和通讯 | 4.0 | 6.0 | 2.0 | 12.0 | 待测清单（条件没到） | 4.5 资源不够：缺人手 |
| TikTok | 2.0 | 7.0 | 3.0 | 12.0 | 待测清单 | 2.5 资源不够：缺人手 |
| Instagram | 2.5 | 6.0 | 3.0 | 11.5 | 待测清单 | 3.0 资源不够：缺人手 |
| X | 2.0 | 6.0 | 2.5 | 10.5 | 待测清单 | 4.5 资源不够：缺人手 |

- **借势**：业主自己说协会是人脉和学习的资源、协会展会适合认识供应商；面向独立酒店业主的播客至少有六个在更新，加拿大和北美有行业媒体收客座文章。协会会员上万，触达最大。行业媒体发文要付年费，播客嘉宾位竞争一般。
- **SEO 自然搜索**：和 Google 搜索广告同一批找服务商的搜索词，结果页里专做独立酒店托管的服务商站点少；搜索量和 AI 回答的数据出来后复核。要先有网站，起效慢。
- **合作伙伴**：订房软件、渠道管理器、定价软件厂商都有服务伙伴目录和推荐计划，客户同是独立酒店、互补不竞争；但目录里已有上百家顾问，也没有业主经软件商找运营方的直接证据。和 SEO 同分，排在 SEO 后面是因为相关度证据更间接。
- **PR 和媒体报道**：已有客户的第一个项目、或体检里汇总出的行业数据都可以当新闻点；行业媒体有三分之一读者在酒店业。但要有人受访，客户故事对外前要客户同意，排在后面。
- **Reddit 和论坛**：业主确实在投资论坛里问过谁能管店，但酒店帖分散、不是每周都有、说不出负责的版块，先放待测清单。
- **AI 搜索**：用网页搜索代问了一题，回答多引用软件指南，点名的服务商少；真 AI 平台的回答出来后复核。
- 小红书、微信：说中文的汽车旅馆业主有迹象，没查实，放待测清单。

## 5. 组合检查

- 获客渠道数量：本季测 2 个，下季最多再加 2 个，最终获客渠道控制在 3–4 个。〔依据：growth-strategy/27 "about three to four on the acquisition side eventually"〕
- 长短搭配：本季两个都是中期渠道，没有短期渠道。还在起步阶段，应该偏短期测试，所以要注意两点：定向开发每批 3 条序列两三周就能看到回复率，可以当快速反馈用，但签约要一两个月；短期渠道 Google 搜索广告放在下季候选，一旦定了测试预算就提前上，补上短期这一块。〔依据：growth-strategy/29 "As a startup, you’ll likely lean more on short-term experiments"；growth-strategy/29 "You need both."〕
- 新兴和成熟：本季两个都是成熟渠道；AI 搜索、酒店人—专家撮合平台这类新兴去处先放待测清单，不全押新兴。
- 先线性后循环：两个本季渠道都按线性渠道用。转介绍现在过了门槛但能推荐的人少，先在定向开发里请现有客户介绍同行，等有一批激活客户再搭线上推荐计划。〔依据：growth-strategy/27 "Loops require momentum."〕
- 资源不够怎么补：
  - 定向开发缺人手：名单研究、一页线上经营快照、3 条序列草稿由我们出（每月约 20 小时）；发送、打电话、上门和诊断通话由你们本人来（每月约 10 小时）。先人工跑通，不先买名单工具。〔依据：abm-get-roi-6-weeks/01 "Second, is a lack of dedicated resources."；abm-get-roi-6-weeks/09 "Prove the concept and then invest in the right tooling to scale it."〕
  - 借势缺人手和写稿：你们每月出 2 次（一次播客、一篇客座文章），我们写提纲和初稿；行业媒体年费先不交，先投免费的协会通讯和播客。
- 渠道互相带：
  - 同一个人：定向开发和借势都要你们本人出面，合起来每月约十几个小时，开测前先排好时间。
  - 同一套素材：借势的话题、定向开发的快照、下季搜索广告的落地页和 SEO 的问题页，共用"独立酒店没有收益经理怎么办"这套内容和同一个免费线上经营体检。
  - 互相预热：没有广告预算做预热，就把借势的节目和文章当预热：先发给目标酒店，再开始一对一联系；定向开发的名单以后也能直接用作搜索广告、LinkedIn 广告的定向名单。下季新增的工时按少算。〔依据：growth-strategy/27 "A channel isn't an individual part."；abm-get-roi-6-weeks/06 "start ad programming one to two weeks before you start outbound"〕
- 线下的商会、展会和电话陌拜分数也不低，但不在我们的服务范围；定向开发里给已点名、已研究过的酒店打电话或上门，和随机陌拜不是一回事。

## 6. 本季测试的渠道：下一步

**定向开发（点名目标酒店，一对一触达）**：买家在论坛里直接要管理公司的名字，独立酒店名单公开、可以逐家点名，同类托管服务商很少这样做；你们已有少量客户，最合适的酒店类型说得出来，第一批名单可以先从认识你们的同行起步。测试规模估计每月约三十小时工时、不用广告费，估计，第一个月数据出来后替换。〔依据：abm-get-roi-6-weeks/02 "it's likely better to start with Pipeline or customers"；abm-get-roi-6-weeks/10 "there is an exponentially higher likelihood that they already know you exist"〕
- 下一步：出单渠道方案，先按现有客户的酒店类型列第一批 40 家（约 15 家是现有客户的同行或介绍、约 25 家是同类型的新酒店），每家做一页线上经营快照，写 3 条序列（第一条只给快照，第二条补证据，第三条问一个好回答的小问题，不急着约会面），由你们本人发出、打电话或上门。〔依据：build-all-bound-marketing-engine/15 "Does it avoid asking for a meeting too early?"〕
- 加拿大有反垃圾邮件法：一对一开发邮件只发给酒店官网或业主自己公开写出的业务邮箱，内容和对方经营相关，记下邮箱从哪里看到的，不从名录网站批量抓邮箱；开测前请懂这条法规的人核一次。

**借势（播客、协会通讯、行业媒体客座文章）**：业主自己说协会和协会展会是他们找人脉和供应商的地方，面向独立酒店业主的播客有好几个在更新，可借的受众最大。
- 下一步：出品牌衡量方案，先列 5 个业主播客和 3 份协会或行业媒体通讯，写好"独立酒店没有收益经理怎么办"的嘉宾提纲，由你们本人去联系；节目和文章出来后先发给定向开发的目标酒店。

## 7. 下季候选：下一步和触发条件

**Google 搜索广告**
- 下一步：用关键词工具核"管理公司、收益外包、OTA 托管"这批词的搜索量和点击单价，再搭一页带免费线上经营体检的落地页。
- 提前条件：定了一笔输光也能接受的测试预算（估计每月一千多美元广告费加管理工时），就提前到本季和定向开发一起测。

**SEO 自然搜索**
- 下一步：搭网站时先写 4 个成交页（收益外包、OTA 托管、交接期托管、卖店前整备），用定向开发和搜索广告里反应好的说法和词。
- 提前条件：网站已经上线，或者搜索广告里某几个词持续带来询盘。

## 8. 待测清单和不做

**待测清单（条件没到，写了什么时候再看）**
- 联盟和佣金推荐：定了佣金比例、找到愿意推荐的经纪人或顾问后。
- 展示、视频和其他平台广告：网站月访客到约 5,000 后先做再营销。
- 邮件订阅和通讯：有了愿意收通讯的订阅名单后（不买名单）。
- Reddit 和论坛：找到业主每周发帖、说得出负责人的版块后。
- 小红书、微信：查实华人汽车旅馆业主在这两个平台活跃后。

**待测清单（过了门槛、排在后面）**：LinkedIn 广告、LinkedIn 自然内容、评论和目录站、Meta 广告、客户转介绍、Facebook 群、合作伙伴、PR 和媒体报道、YouTube、AI 搜索、Facebook 主页、达人、TikTok、Instagram、X。每季复盘时按分数和新证据再排。

**不做**
- Google 商家资料、Google 本地服务广告：远程交付、没有当面服务地址，不符合平台要求。
- B2B 平台：卖的是服务，不是实物。
- 公开招标门户：买家是私营酒店业主和投资者，不走公开招标。

**传统渠道（只作参考，不在我们的服务范围）**
- 商会和线下人脉：协会是业主证据最多的去处；自己去时选省级酒店协会，每月固定参加才见效。
- 展会和行业刊物：投资大会和协会年会能见到业主和投资者；摊位费和差旅要先算。
- 赞助：只挂名换不来对话，和展会、讲座搭着做。
- 自办活动和自建社群：先和软件厂商联办线上讲座，自己的社群等客户多了再建。
- 电话陌拜和上门拜访：打给酒店前台很难找到决策人，先打给定向开发里已经点名研究过的目标酒店。

## 9. 衡量方案

| 目标 | 指标 | 怎么记 | 预期值 | 多久看一次 |
|---|---|---|---|---|
| 定向开发推进目标酒店 | 每批触达家数、回复率、诊断通话数、合格商机数 | 表格按家记：触达日期、哪一条序列回复、下一步和负责人；邮件链接加小写的来源标记 | 估计，第一个月数据出来后替换 | 每周看回复和通话，每月看签约 |
| 借势带来认知 | 露面次数、自报来源是播客或文章的询盘、品牌搜索趋势 | 表单加开放填写的"你是怎么知道我们的" | 估计，第一个月数据出来后替换 | 每月看，3 个月和 6 个月复查 |
| 询盘变签约 | 诊断通话数、签约数、单客成本（含工时） | 表格记每条线索的来源、阶段和负责人 | 估计，第一个月数据出来后替换 | 每月 |

- 最低设置：体检感谢页记线索；来源标记一律小写、命名固定；表单开放填写来源，整理时再归类（AI 工具、播客名、群名单独计数）；没有客户管理系统就用表格，每条线索记来源。〔依据：strategic-analytics-framework-ga4/03 "Defining success at the end of the campaign is too late"；google-tag-manager-beginners/26 "just make them lower case"；b2b-gtm-strategy-get-10m-arr/08 "an open text field in our demo form"〕
- 定向开发按阶段看：先看触达了几家、几家有回复和互动，再看诊断通话和合格商机，最后才看签约；头一两个月不只盯签约数。
- 归因：样本小、周期长，用网站数据、平台后台数、自报来源三路互相印证。〔依据：live-ama-b2b-marketing-campaigns/01 "try to triangulate the truth from there"〕
- 复盘节奏：每周看运营指标，每月看结果趋势，每季度深度复盘；记一份变更日志。〔依据：fix-abm-measurement-funnel-attribution-and-outcome-modeling/02 "weekly for operational metrics, monthly for outcome trends, quarterly for deeper analysis"〕

## 10. 线索交接

- 先定义：线索 = 提交了体检申请、留了联系方式、或在定向开发里回复了的酒店方；合格线索 = 业主、总经理或经营负责人本人，独立酒店或汽车旅馆（或 2–5 家的小集团），在北美，有线上渠道要人持续管。
- 谁跟、多快跟：表单进来或收到回复后几分钟内回复，先问两三个问题（几间房、现在谁管线上、最急的事），合格的交你们本人约诊断通话，暂时不合格的设提醒、约两个月后再联系。〔依据：experimentation-led-gtm/18 "within like 2 to 5 minutes"；experimentation-led-gtm/18 "What are the 2 or 3 questions I could ask"〕
- 交接字段：来源渠道、提交时间、联系方式、筛选问题答案、是否符合画像、有没有预算、下一步和负责人、你们在通话前后各打一次线索质量分。
- 反馈回路：每周把花费（含工时）→ 询盘 → 通话 → 质量分 → 签约连成一张表回看，没签的原因一起记，按它调整画像和渠道判断；通话数降了但质量升了，算方向对。〔依据：live-ama-b2b-marketing-campaigns/01 "even if I see my call bookings drop, but the quality is improved"〕

## 11. 还没测的数据

- 要登录或开户：关键词工具的搜索量和点击单价、LinkedIn 和 Meta 广告的匹配人数、Facebook 业主群的规模和群规、真 AI 平台的回答。
- 要你们补：现有客户是哪类酒店、在哪些城市（定向开发第一批名单从这里起）、真实价格和合同期、有没有广告预算、谁出面上播客和打诊断电话、是否能当面服务。
- 采不到：同行在 Meta 和 Google 的广告投放情况、软件厂商专家目录页、Reddit 原页、加拿大反垃圾邮件法监管机构的原页（只读到摘要）。

## 给业主的说明

- 这是行业输入模式试跑（只给行业名），不是客户交付。本版（20261224-0117）是 20261223-1737 那版按新默认经营阶段重判后的版本。数据路径：打分表 `workflows/05_channels/channel_feasibility.csv`，复评 `rescore.csv`，循环 `loops.md`，假设率 `workflows/04_model/assumed_rates.csv`（本版加 R16–R24），采证原文 `raw/growth-feasibility/20261223-1737-growth-feasibility/`（14 个 txt + collected_evidence.csv）和 `raw/growth-feasibility/20261224-0117-growth-feasibility/abm_rates_casl.txt`（冷外联回复率基准、加拿大反垃圾邮件法摘要）。采证用 WebSearch、WebFetch 代替 ego lite，没登录、没付费。
- 和上一版的差别：
  - 业主 2026-12-23 定行业输入模式默认经营阶段"已有少量客户、还没有稳定的获客渠道"，门槛里"还没客户""还没验证产品市场匹配"按已满足判。改 pass 的三行：定向开发（原 wait：没验证匹配）、客户转介绍（原 wait：没客户）、PR（原 wait：没有可讲的项目；"没人受访"是人手，按 F04 不判 wait）。转介绍触达依据去掉"还没有客户"的说法，分数 2.0 不变（几家客户，B2B 不到 300 档）。
  - 其余 wait 不动：邮件订阅（没许可名单，F04 单列的真条件，几家客户的邮箱不等于订阅名单）、Reddit 和论坛（版块不活跃）、联盟（佣金没定、推荐人没找到）、展示广告（网站访客不够）、小红书和微信（买家没查实）。
  - 结论变化：本季测试 Google 搜索广告 → 定向开发；下季候选 LinkedIn 广告 → Google 搜索广告；LinkedIn 广告回到待测清单；SEO 仍下季候选，借势仍本季测试。
- 复评：增长表新前三名（定向开发、Google 搜索广告、LinkedIn 广告）请 Sonnet 子任务只看依据重打。第一轮复评前两名是定向开发、LinkedIn 广告（三项总分 20.8、15.5，Google 搜索广告 14.8），和主表第二名不一致；回看相差的格子后主表不改分（理由见 decisions），第二轮只附上依据里引用的证据编号原文（E5、E6、E25 和自动补全原文），复评 19.5、15.8、14.0，前两名和先后与主表一致。品牌表前三名没变，沿用上一版复评（一致）。第一轮原始分只记在 decisions。
- 判断项（主要）：
  - 默认阶段"已有少量客户"是规则假设，不是业主事实：真实没有客户的话，定向开发、转介绍、PR 要退回 wait，本季测试回到 Google 搜索广告。
  - 远程交付 → 商家资料、本地服务广告 fail；业主如能当面服务要重评。
  - 定向开发门槛里"没人专门负责"按 F04 当资源问题，资源 3.0 标缺人手；触达由业主本人发出（profile 红线：我们只出草稿）。
  - 定向开发和 Google 搜索广告只差 0.5，结论由脚本按分数算，报告写了取定向开发的业务理由。
- 粗算（一页账，全部是估计，把握低；比率见 assumed_rates.csv，第 11 步定值）：
  - 最高可接受获客成本 = 月费 × 毛利 × 合作月数 ÷ 3（R01–R04）：中档 $1,200 × 0.5 × 20 ÷ 3 ≈ **$4,000**（低 $800，高 $15,000），把握低。时薪中档 $50（R05，区间 $35–80），把握低。
  - 定向开发（本季）：
    - 基准（每月 40 家全是冷账户，中档）：40 家（R16）× 回复 5%（R18）= 2.0 条回复 × 50%（R20）= 1.0 次诊断通话 × 25%（R21）= 0.25 家/月。工时：40 家 × 1.0 小时（R17）+ 2.0 条 × 2 小时跟进（R22）+ 固定 4 小时（R23）= 48 小时 × $50 = $2,400，工具 $100（R24）。**含工时获客成本 ≈ $2,500 ÷ 0.25 ≈ $10,000**，高于上限。
    - 救一次（五项各改一次）：提量到 60 家 ≈ $9,600（工时跟着涨，几乎没用）；提转化（第一批 15 家熟账户按 R19 12%，25 家冷账户）≈ $6,800；提线索质量（只挑和现有客户同类的酒店，签约率取 R21 高档 35%）≈ $7,100；降工时（快照用模板，每家 0.5 小时）≈ $6,000；提客户价值（优先 2–5 家的小集团）抬高上限、没算数。组合"提转化 + 降工时"≈ $4,200，再加"提线索质量"：回复 3.05 条 → 通话 1.5 次 → **0.53 家/月**，工时 30 小时 × $50 + 工具 $100 = $1,600，**含工时获客成本 ≈ $3,000**，低于 $4,000。同一做法低档比率约 $20,000（高于上限）、高档约 $1,200。
    - **每月测试预算 ≈ $1,600（全是工时，约 30 小时：我们约 20 小时做名单、快照和草稿，业主本人约 10 小时发送、打电话和诊断通话；没有广告费）**。约每季 1.6 家，配得上这份力气，但前两个月主要看回复率和哪类酒店有反应。把握低。
  - Google 搜索广告（下季）：广告费 $1,500/月 ÷ 点击单价 $7（R06）≈ 214 次点击 × 5%（R07）≈ 10.7 条询盘 × 10%（R08）≈ 1.07 家/月；广告获客成本约 $1,400。工时：管理 20 小时 + 询盘跟进约 10 小时 ≈ 30 小时 × $50 = $1,500，工具 $100。**含工时获客成本 ≈ $3,100 ÷ 1.07 ≈ $2,900**，低于 $4,000；低档比率下约 $14,900（高于上限），高档约 $900。**每月测试预算 ≈ $3,100（广告 $1,500 + 工时 $1,500 + 工具 $100）**。把握低。
  - 借势（本季）：每月 2 次露面，写稿和上节目 16 小时 × $50 = $800，行业媒体年费摊 $200；询盘 2 条（R12）× 10%（R08）= 0.2 家；含工时获客成本 ≈ $5,000，高于上限 → 救一次：降工时（一份素材拆成播客和文章，10 小时 = $500）+ 提转化（节目说明挂免费体检，按熟介绍 15% 低档，R13）→ 0.3 家/月，**含工时获客成本 ≈ $2,300**（不交媒体年费约 $1,700）。**每月测试预算 ≈ $700–1,000（全是工时，媒体年费可后交）**。品牌渠道主要看认知，这行账只作参考。把握低。
  - SEO（下季）：每月写作和建站 30 小时 × $50 + 工具 $100 = $1,600；第 6 个月起每月对口访问 150（R14）× 3%（R15）= 4.5 条 × 10% = 0.45 家，**稳定后含工时获客成本 ≈ $3,600**；前 5 个月几乎没有签约。**每月测试预算 ≈ $1,600（全是工时）**。把握低。
  - LinkedIn 广告退回待测清单，账不再列（上一版：救一次后约 $3,400，每月测试预算约 $6,800）。
  - 都没有到"救不回"的程度，没有改判 fail。
- 和 profile 渠道表的差别：profile 渠道表写"无"（行业输入模式不写假设渠道），没有差别可提醒。profile P12 写"刚起步：已开业、还没有稳定客户群"，和新默认"已有少量客户"不冲突，本版按新默认判；要不要把 P12 改成新默认的说法、升 profile 版本，留给主会话定。
- 第三方姓名：报告正文没写个人姓名；BiggerPockets 帖里的用户名只留在去处地图的 evidence.csv。
