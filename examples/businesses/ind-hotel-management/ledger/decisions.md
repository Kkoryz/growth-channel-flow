# decisions

日期 | run_id | skill | 决定 | 理由
---|---|---|---|---
2026-12-23 | 20261223-1735-growth-chain | growth-chain | 行业输入模式建最小档 ind-hotel-management，profile 事实全部 assumption，不写 money.*，brand 写 `无` 走无公司模式 | CLAUDE.md 1.6、growth-feasibility"输入"一节行业输入模式；业主只给行业名
2026-12-23 | 20261223-1735-growth-chain | growth-chain | markets.primary 写 `CA` `US`（加拿大放第一），supplementary 写无 | growth-chain 第 1 步：面向北美的业务 primary = US CA；任务给"北美、以加拿大为主"，远程交付不是本地服务，所以美国证据也算渠道证据
2026-12-23 | 20261223-1735-growth-chain | growth-chain | 第 2–9 步不跑（第 4、5、7、8、9 步按行业输入模式不跑；第 2、3、6 步试跑范围外），第 0 步产出从 intake/hotel-management.md 复制、去处地图从 hangouts/hotel-management/ 复制 | 本次只试跑新行业选渠道第 3–5 大步
2026-12-23 | 20261223-1737-growth-feasibility | growth-feasibility | 采证用 WebSearch、WebFetch 只读公开页，不用 ego lite；raw 存文字摘要和网址（14 个 txt），collected_evidence.csv 汇总 | 任务指定；脚本只在 raw/**/*.txt、json 和上游表里找网址，所以每条采证网址都写进 txt
2026-12-23 | 20261223-1737-growth-feasibility | growth-feasibility | 刚起步没客户 → 定向开发（没验证产品市场匹配）、转介绍、邮件判 wait；没新闻点 → PR wait | rubric 门槛是"条件没到"不是缺资源；行业输入模式没说服务商有没有客户，按 profile stage 假设
2026-12-23 | 20261223-1737-growth-feasibility | growth-feasibility | 远程交付 → Google 商家资料、本地服务广告 fail | profile delivery 假设；业主能当面服务要重评
2026-12-23 | 20261223-1737-growth-feasibility | growth-feasibility | Google、Meta、LinkedIn 广告门槛里的"没预算 wait"按 F04 改 pass、资源打低（缺预算）；LinkedIn 广告 LTV 按月费区间估过 0,000，不 fail | SKILL F04 业主规则 2026-12-21
2026-12-23 | 20261223-1737-growth-feasibility | growth-feasibility | Reddit 和论坛判 wait：BiggerPockets 是去处地图印证，但最近帖子里酒店帖为 0、汽车旅馆帖分散在 6 个版块、说不出版主 | rubric 门槛"买家每周都在、能说出版主"没到；印证只说明买家去过，不说明每周在
2026-12-23 | 20261223-1737-growth-feasibility | growth-feasibility | AAHOA（印证）同时对到借势、商会、展会三行；经纪人（部分印证）对到合作伙伴和联盟 | 一个去处可对多行，F01 只说"每个去处对到 rubric 的一行"，按去处里的原话内容分（E10 人脉→商会、E11 展会→展会、协会活动和通讯→借势）
2026-12-23 | 20261223-1737-growth-feasibility | growth-feasibility | 复评第一轮不一致后主表改两格：合作伙伴相关度 6.0→5.5、LinkedIn 广告触达 6.0→5.5；第二轮复评一致 | 合作伙伴：E22、E23 是卖方讲店值和新移民，不是业主经经纪人找运营方，只算间接；LinkedIn 广告触达没有实数，取档内下半。没照抄复评分（复评把 LinkedIn 自然内容相关度打得比 Google 搜索高，和证据不符，主表没跟）
2026-12-23 | 20261223-1737-growth-feasibility | growth-feasibility | 增长表前两名 Google 搜索广告 17.5 和 LinkedIn 广告 16.5 差 1.0，报告写"两者接近"，取 Google 搜索广告因为证据更直接、起步预算低 | F07a 1.5 分差规则
2026-12-23 | 20261223-1737-growth-feasibility | growth-feasibility | F09 最高可接受获客成本 = 月费 × 毛利 × 月数 ÷ 3，时薪 0；全部按行业区间估计，把握低 | 业主没给价格和时薪；3 比 1 课程没讲：Claude 规则（待找课），找课关键词：LTV to CAC ratio benchmark; max allowable CAC
2026-12-23 | 20261223-1737-growth-feasibility | growth-feasibility | 借势、LinkedIn 广告含工时获客成本超过上限，各"救"一次后低于上限，不改判 fail | SKILL F09 五项各改一次重算
2026-12-23 | 20261223-1737-growth-feasibility | growth-feasibility | 美国证据（BiggerPockets、AAHOA）算渠道证据 | profile markets.primary 写 CA US
2026-12-24 | 20261224-0117-growth-feasibility | growth-feasibility | 按业主 2026-12-23 新定的行业输入模式默认经营阶段"已有少量客户、还没有稳定的获客渠道"重判门槛：abm（没验证匹配）、referral（没客户）由主会话改 pass；本次再改 pr 为 pass（原 wait 理由"没有可报道的项目或数据"本质是还没客户；"没人受访"是人手，F04 不判 wait），trigger 清空 | SKILL"输入"一节行业输入模式；F04
2026-12-24 | 20261224-0117-growth-feasibility | growth-feasibility | 其余 wait 不动：email（没许可名单，F04 把它和"还没客户"分开列；几家客户的邮箱不等于订阅名单）、reddit（版块不活跃）、affiliate（佣金没定、推荐人没找到）、display_video_ads（网站访客不够）、xiaohongshu、wechat（买家没查实） | 等待条件不是"还没客户 / 还没验证匹配"
2026-12-24 | 20261224-0117-growth-feasibility | growth-feasibility | referral 触达依据去掉"还没有客户，能推荐的人为零"，改成按默认阶段只有几家客户、B2B 不到 300 档，分数 2.0 不变 | 依据和新默认阶段对齐，不改分
2026-12-24 | 20261224-0117-growth-feasibility | growth-feasibility | 增长表新前三名 abm、google_ads、linkedin_ads 复评第一轮：复评 abm 7.0/8.0/5.8（20.8）、google_ads 5.0/5.0/4.8（14.8）、linkedin_ads 5.0/5.5/5.0（15.5），前两名 abm、linkedin_ads，和主表 abm、google_ads 不一致 | F07a
2026-12-24 | 20261224-0117-growth-feasibility | growth-feasibility | 回看相差的格子后主表不改分：google_ads 相关度 6.0 有两条间接证据（E25 部分印证：论坛回帖建议去 Google 搜所在地区的管理公司；自动补全有 companies、top ... companies 等找服务商的词），linkedin_ads 只有泛酒店从业者群、去处地图仅LLM，主表高 1 分有依据；google_ads 触达 5.5 和 seo 行同一份证据，上一版品牌复评 seo 触达也是 5.5，保持一致；竞争两行同在"常规在做"档，都 6.0。abm 相关度 5.5（复评 7.0）：E5、E6 印证的是 BiggerPockets 这个去处（对到 reddit 行）和买家要找管理公司的需求，不是买家对一对一开发的反应，对 abm 行只算间接；abm 竞争 6.5（复评 8.0）：托管服务商很少点名开发，但 OTA 和软件厂商常给酒店打电话发邮件（cold_outreach 行同一判断），取 5–6 档上沿以上；这两格不影响先后 | 不照抄复评分
2026-12-24 | 20261224-0117-growth-feasibility | growth-feasibility | 复评第二轮只给子任务补了依据里引用的证据编号原文（E5、E6、E25）和自动补全原文，没给分数；结果 abm 7.0/7.0/5.5（19.5）、google_ads 5.8/5.0/5.0（15.8）、linkedin_ads 4.5/4.5/5.0（14.0），前两名和先后与主表一致。rescore.csv 里 google_ads、linkedin_ads 两行换成第二轮，加 abm；旧行（上一版第二轮）备份在 scratchpad rescore_before_abm.csv | F07a 最多两轮
2026-12-24 | 20261224-0117-growth-feasibility | growth-feasibility | 本季测试按脚本：增长表 abm（18.0）、品牌表 borrowed（20.5）；下季候选 google_ads（17.5）、seo（18.0）。abm 和 google_ads 差 0.5（<1.5），报告写"两者接近，取定向开发是因为"：已有少量客户能说出最合适的酒店类型、第一批名单从熟账户起步；只花人力，搜索广告卡在没有测试预算。品牌表差 2.5 不用写 | F07、F07a；结论只由分数算，不手改
2026-12-24 | 20261224-0117-growth-feasibility | growth-feasibility | F08 组合：本季两个都是中期渠道，没有短期渠道，报告写提醒：定向开发每批两三周看回复率当快速反馈，google_ads 定了预算就提前；定向开发缺人手按"我们出名单快照草稿约 20 小时、业主本人发送和打电话约 10 小时"补；没有广告预算做预热，用借势的节目和文章当预热 | SKILL F08；预热课程 abm-get-roi-6-weeks/06
2026-12-24 | 20261224-0117-growth-feasibility | growth-feasibility | F09 定向开发一行账：比率加 R16–R24（全部估计，把握低）；冷账户回复中档 5% 取公开冷邮件基准 3%–5%（发信工具和服务商报告，raw abm_rates_casl.txt），熟账户 12% 是估计（课程只说已认识的账户回复可能性高得多，没数字）。基准含工时获客成本约 $10,000 > $4,000，五项各改一次：提量 $9,600、提转化 $6,800、提线索质量 $7,100、降工时 $6,000、提客户价值只抬上限；组合提转化 + 降工时 + 提线索质量约 $3,000（0.53 家/月），每月测试预算约 $1,600（约 30 小时，无广告费）；低档约 $20,000、高档约 $1,200；没到救不回，不改判 fail | SKILL F09
2026-12-24 | 20261224-0117-growth-feasibility | growth-feasibility | 报告第 6 节加加拿大反垃圾邮件法提醒（只发对方公开写出的业务邮箱、内容和经营相关、记来源、不从名录站批量抓邮箱，开测前找懂法规的人核）；监管机构原页 403，只用搜索摘要，不当法律意见 | 定向开发涉及加拿大商业邮件
2026-12-24 | 20261224-0117-growth-feasibility | growth-feasibility | profile P12 写"刚起步：已开业、还没有稳定客户群"，和新默认"已有少量客户"不冲突，本版不改 profile、不升版；要不要把 P12 改成新默认说法留给主会话 | 任务范围不含 profile 改版；改 profile 要升版并让下游 stale
