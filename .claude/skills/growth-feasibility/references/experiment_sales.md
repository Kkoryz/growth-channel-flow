# CXL 课程笔记：实验设计 + 销售与市场协同（线索交接）

用途：小型 B2B 服务商（民宿代运营、小型数字营销代理）"渠道可行性报告"里的"测试计划"和"线索交接"两节。

出处格式：`课程目录/文件名 "英文逐字引语"`。"（页面）"= 只有页面文字；"（推断）"= 课程没讲、我推的。课程里的数字都标明是谁的例子，不是本报告的建议值。

课程名简写：SRE = strategic-research-experimentation；AEM = advanced-experimentation-masterclass；STAT = statistics-ab-testing；GTM = experimentation-led-gtm；ALIGN = align-sales-marketing-and-leadership-b2b。

## 0. 先说结论：课程的适用边界

- 这批课的统计和优先级内容主要面向"网站 A/B 测试、流量成千上万"的 CRO 团队。民宿代运营和小代理的线索量很小，多数渠道测试做不了统计显著的 A/B。
- 对小团队最有用的是三块：(a) GTM 课的"最小可行冲刺（MVS）"（小预算、小受众、先淘汰）；(b) SRE 课的"假设写法 + 建议分类 + 一致的优先级框架"；(c) ALIGN 课的"统一词汇表、销售提成、反馈回路"。
- 课程里没有讲 SLA 式的"几分钟内必须回复"的硬指标，也没有给出小样本下的替代统计方法（见第 6 节缺口）。GTM 课只讲到"表单提交后几分钟内联系"，并且是 AI 外呼的演示。

## 1. 渠道测试计划怎么写

### 1.1 假设格式（四段式，以"because"开头）

- 假设有四部分：because（研究依据）、propose（做什么）、预期影响、怎么测。
  - SRE/10_generating-test-ideas-research-data.transcript.txt "There are four main parts to every hypothesis."
  - SRE/10_generating-test-ideas-research-data.transcript.txt "Should begin with the word, because"
  - SRE/10_generating-test-ideas-research-data.transcript.txt "we need to think about how we're going to measure this change"
- 讲师（Speero）自己的例子是网站导航改动（因为用户研究显示找不到定价页，所以在页头加定价按钮，用点击和访问定价页来测）。套到渠道上的写法（推断）：因为 [已有的访谈/竞品/搜索量依据]，所以我们在 [渠道] 试 [一种具体打法]，预期 [目标人群的某个行为变化]，用 [一两个指标] 衡量。
- 为什么必须有"because"：让每个测试都挂在已有证据上，防止"老板在火车上想到的点子"。
  - SRE/10_generating-test-ideas-research-data.transcript.txt "Hypothesis workshops also mitigate against random ideas that come from hippos and stakeholders."
- 一个假设就是一个小策略：
  - AEM/02_strategic-testing.transcript.txt "every hypothesis for a test is a small strategy in itself"

### 1.2 先判断"该不该做测试"：五类建议

- 每条建议分到五类：JDI（直接做，不测）、instrument（补埋点）、test、hypothesize（方向清楚但方案没定，要先头脑风暴）、investigate（要先做更多研究）。
  - SRE/10_generating-test-ideas-research-data.transcript.txt "should fit into one of these five buckets"
- 流量、技术、人手有限时，很多东西不该测，直接做：
  - SRE/10_generating-test-ideas-research-data.transcript.txt "traffic limitations, technical limitations, and just capacity mean that we can't test everything"
  - SRE/10_generating-test-ideas-research-data.transcript.txt "We're not all booking.com"
- 课程附了一张"该不该跑 A/B"的决策树，缺少条件就当 JDI：
  - SRE/10_generating-test-ideas-research-data.transcript.txt "this blueprint, should I run an AB test, is a simple decision tree"
  - SRE/10_generating-test-ideas-research-data.transcript.txt "If not, then the likelihood is that the change should be a JDI."
  - 决策树本身的内容不在逐字稿里（见缺口）。

### 1.3 渠道冷启动测试：最小可行冲刺（MVS，GTM 课，Crowd Tamers 的方法）

这是整批课程里最贴近"小团队、新渠道、预算小"的做法。以下数字全部是讲师 Trevor 的例子（以 Meta 广告和 SaaS/辅导类客户为背景），不是本报告的建议值。

- 目的：先搞清楚"受众是谁"，不是赚钱。
  - GTM/03_minimum-viable-sprint-mvs-framework.transcript.txt "You're paying to learn who's going to be engaged."
- 单次预算和结构：讲师例子是单次 100 美元、3-4 条广告、受众 5 万到 50 万。
  - GTM/04_workshop-mvs-buying-ad.transcript.txt "we're going to set a lifetime budget of $100"
  - GTM/04_workshop-mvs-buying-ad.transcript.txt "3 or 4 ads in the ad group, and no more"
  - GTM/04_workshop-mvs-buying-ad.transcript.txt "between 50 and 500 K is like good enough that we could learn something"
- 为什么不放图片、不做太多变体：避免污染结果；变体太少才看得出差别。
  - GTM/04_workshop-mvs-buying-ad.transcript.txt "we don't put any images on, otherwise we're polluting our results"
- 多个小冲刺并行，大部分结果会被丢弃，这是预期内的：
  - GTM/02_course-introduction.transcript.txt "we need to throw away most of the results"
  - GTM/03_minimum-viable-sprint-mvs-framework.transcript.txt "you're out 500 bucks"（讲师例子：两周跑五个冲刺约 500 美元）
- 测多久：讲师例子是开跑后约 48 小时就能看到足够多的信息；整条获客引擎从冲刺到规模化约 3-4 个月、几千美元。
  - GTM/04_workshop-mvs-buying-ad.transcript.txt "let it run 48 hours"
- 第一轮要"大步子"，别在相近的受众之间比（2026-12-12 起可行性 F10 按这条写；2026-12-13 起测试卡归第 16 步 growth-channel-ops：先测差别大的人群，再收窄）：
  - GTM/03_minimum-viable-sprint-mvs-framework.transcript.txt "begin with really big swings, really crazy. Different crowd."
  - GTM/03_minimum-viable-sprint-mvs-framework.transcript.txt "hit success twice before you declare a win"
  - GTM/02_course-introduction.transcript.txt "you want to make sure you've duplicated a result"

### 1.4 成功标准怎么定

课程给了两层标准，要区分清楚：

(a) GTM 课的"四个数字"（讲师 Trevor 凭个人经验给的参考线，不是行业通用标准，也不是民宿/代理场景的数字）：

- 兴趣：看到广告的人里至少 1% 愿意点进来。
  - GTM/02_course-introduction.transcript.txt "at least 1% of the people who are aware"
- 注册约 5%，激活（进入真实对话）约 20%，成交讲师说 50% 偏高，更常见 20-30%（后一句逐字稿有口误，不引用）。
  - GTM/02_course-introduction.transcript.txt "Now, 50% closed rate is pretty high"
- 平台内表单（Meta 即时表单）转化率，讲师"希望看到超过 10%"。
  - GTM/09_lead-gen-101-minimum-confidence-tests.transcript.txt "I like to see more than 10%"
- 另一个讲师经验：给销售少而精的线索，销售反而更满意。
  - GTM/02_course-introduction.transcript.txt "fewer prospects but better ones, they're actually happier"

(b) SRE/STAT 课的做法：成功标准 = 事先写好的主指标 + 护栏指标，并写好"最小有意义的效果"：

- 文档里必须先写主目标和护栏：
  - AEM/05_documentation-and-communication.transcript.txt "Your primary goal is the metric on which you will evaluate your tests."
  - AEM/05_documentation-and-communication.transcript.txt "The secondary goals are guardrail metrics"
- 最小效果要"在商业上可行且有意义"，要能回本：
  - STAT/03_statistical-power-sample-size-calculations.transcript.txt "wisely-chosen minimum effect of interest"
  - STAT/03_statistical-power-sample-size-calculations.transcript.txt "it has to be ROI positive"
- 如果变体有额外成本，"只要更好"不够，要超过一个门槛：
  - STAT/09_asking-right-questions.transcript.txt "simply being better, by no matter what extent, is not enough to implement the variant"
- 渠道测试里的对应写法（推断）：把"值得继续投入的最低线索数/最低合格率/最高单条合格线索成本"在测试开始前写下来，达不到就停。

### 1.5 测多久、什么时候停

- 开始前设死线：
  - STAT/11_planning-ab-test-0.transcript.txt "you should always have some kind of hard deadline in mind"
- 周期：讲师（Georgiev）说典型是 2 到 12 周，再长收益递减。回看基线数据至少两周。
  - STAT/11_planning-ab-test-0.transcript.txt "typically, you would be looking for this duration is between 2 and 12 weeks"
  - STAT/11_planning-ab-test-0.transcript.txt "sharply diminishing returns"
  - STAT/11_planning-ab-test-0.transcript.txt "maybe two weeks at the minimum"
- 提前停止/改期要在结果里说明，避免挑选结果：
  - STAT/14_analyzing-and-presenting-test-outcomes-0.transcript.txt "make sure that you are not really engaging in cherry-picking"
- 变体越多，需要的样本越大，所以别随便加变体：
  - STAT/04_multivariate-tests.transcript.txt "the more variants we add, the larger the sample size we need"

### 1.6 停止 / 加码 / 换方向的规则

课程没有给"一刀切"的规则，只有以下零散依据：

- 停止或换方向：
  - 例子里，讲师（Georgiev）转述某公司测了 70 多个转化测试只有 3 个显著赢家后停止测试，他的判断是样本量不足而不是点子太差（见 2.2）。说明"没赢"不等于"没效果"，要看当时的检出能力。
  - 一次测试的结论要写"下一步"：迭代、上线，还是先补研究。
    - AEM/05_documentation-and-communication.transcript.txt "Are you going to iterate? Are you going to implement"
  - 单次测试可能出错，要靠同一机会（opportunity）的多次测试汇总判断：
    - AEM/07_meta-analysis.transcript.txt "A single a B test can be prone to errors."
    - AEM/07_meta-analysis.transcript.txt "you can start getting an indication of it after just a few tests"（讲师 Ruben 的例子：同一机会测六次、四次正向，就值得继续）
- 加码：
  - GTM 课的路径是"一步成功后先重复验证，再进入下一阶段，再加预算"（见 1.3 的"hit success twice"）。
  - 问题类先于机会类：已知的漏斗问题（比如提案环节掉得多）优先修，没试过的渠道属于"机会"，是实验性质的。
    - ALIGN/10_accepting-responsibility.transcript.txt "Solve problems first, then explore opportunities."
    - ALIGN/10_accepting-responsibility.transcript.txt "Opportunities have potential returns."
- 改方向时要改大的，不要在末端调小参数：
  - GTM/18_workshop-lead-management-systems.transcript.txt "We want to make big changes first"
  - GTM/18_workshop-lead-management-systems.transcript.txt "the smallest change we can make earliest in the system"
- 具体的"几次后停止/加码"阈值，课程没给（推断：需要由两家公司自己在测试前约定，见 1.4）。

### 1.7 测试记录里必须有的字段

- 为什么测、假设、分流比例、设备/页面、跑多久、主次目标：
  - AEM/05_documentation-and-communication.transcript.txt "which page, how long the test is running"
- 结果之后要写"学到了什么"，不是只写"涨了多少"：
  - AEM/07_meta-analysis.transcript.txt "Learnings and results are very different."

## 2. 低流量、小样本怎么办

### 2.1 课程明确讲到的

- 先算再测：每次测试前都要算功效（power）和所需样本。
  - STAT/03_statistical-power-sample-size-calculations.transcript.txt "calculate power before each and every test you run"
- 低功效测试很常见，结果会误导，还会让团队放弃好点子：
  - STAT/03_statistical-power-sample-size-calculations.transcript.txt "Underpowered tests are actually very, very common"
  - 讲师用公开库里的两个例子说明：某个只加"menu"一词的按钮测试，每组约 1.2 万用户，按他的计划参数事后算需要约 20.6 万用户；另一个减表单字段的测试，约 3000 用户，事后算需要约 16 万。（Georgiev 的例子，非本报告数据）
  - STAT/03_statistical-power-sample-size-calculations.transcript.txt "206,000 users to detect such an effect reliably"
- 基线转化率低，所需样本更大。讲师举的数字也是他的例子。（同一节，无需再引。）
- 有些决定风险小，可以放宽置信度，讲师说 80% 是"底线"；高风险决定要更严：
  - STAT/11_planning-ab-test-0.transcript.txt "80% is a good sanitary minimum"
- 单侧检验：问题是"B 是否比 A 好"时可用单侧，讲师说样本量可以省不少（他的说法是约 17%-40%，视情况）。
  - STAT/09_asking-right-questions.transcript.txt "Here we're talking 40% smaller sample size"
- 热力图没有通用的最小样本数，取决于流量、需要的置信度和可接受误差：
  - SRE/07_session-recordings-heatmaps.transcript.txt "there is no magic number when it comes to sample size for heat maps"
- 在渠道测试里，GTM 课的最小样本线（Trevor 的例子，Meta 广告）：每条广告约 5000 个不同的人（触达人数，不是展示次数）。
  - GTM/09_lead-gen-101-minimum-confidence-tests.transcript.txt "we need to see about 5000 distinct people per ad"

### 2.2 课程给的替代方式

- 定性研究本来就是小样本，课程的态度是"可以做，但要标明样本少，不要当成比例"：
  - SRE/04_usability-studies.transcript.txt "the sample size is relatively low because we're dealing with qualitative data"
- 多源互证：用 3 到 5 种来源互相印证，找模式，而不是靠单个测试：
  - AEM/02_strategic-testing.transcript.txt "ideally from three to five different sources"
- 不做测试就直接改（JDI）和先做调研（investigate），见 1.2。
- B2B 的访谈对象难招，要提前考虑激励：
  - SRE/04_usability-studies.transcript.txt "It's going to be much harder to recruit effectively for that type of ICP"
- 渠道层面，GTM 课用"先用小预算淘汰、再放大"代替"一开始就追求统计显著"（1.3）。
- GTM 课反对"在各个小步骤上细抠"，要盯四个主要数字，不要陷入琐碎数据：
  - GTM/18_workshop-lead-management-systems.transcript.txt "What number of people go from stage one to stage three"（这是讲师列举的"容易迷失的小数据"之一，原句是疑问句）

### 2.3 课程没讲的（见缺口）

- 前后对比、先导指标、贝叶斯方法在逐字稿里没有展开（AEM/05 只在一句话里提到"Bayesian statistics"这个词，没有讲怎么用）。
- 线索数每月只有个位数时怎么下结论：课程没有给方法。

（推断）对线索量很小的公司：把"测试"理解为 GTM 课的"冲刺淘汰"（花小钱看谁有兴趣），而不是统计检验；结论用"是否值得继续/是否被淘汰"表达，并在报告里写明样本量小、不做显著性判断。这是我的推断，不是课程原话。

## 3. 测试想法优先级怎么打分

- 课程对比了几种框架：PIE（逐字稿里写成"Pi"）和 ICE 用得最广，但有主观性；PXL 用是/否问题，把研究证据放进打分。
  - SRE/10_generating-test-ideas-research-data.transcript.txt "Two of the most well known and typically used are Pi and Ice."
  - SRE/10_generating-test-ideas-research-data.transcript.txt "Is this change above the fold?"
  - SRE/10_generating-test-ideas-research-data.transcript.txt "tests that have more supporting data from research are being prioritized more highly"
  - 注：逐字稿把 PXL 转写成"Xl/Xcel/Pxl"等，我按上下文判断是 PXL；原模板在课程资源里，逐字稿不含具体问题清单。
- 使用原则：用任何框架，但要一致；所有来源的点子（包括老板的）用同一套；可以按业务改，但不要为了某个测试改规则；打分里要有"有多少研究/数据支持"。
  - SRE/10_generating-test-ideas-research-data.transcript.txt "any framework that is used consistently is better than nothing"
  - SRE/10_generating-test-ideas-research-data.transcript.txt "every test, regardless of its origin, should be subject to the same prioritization framework"
  - SRE/10_generating-test-ideas-research-data.transcript.txt "It's also important not to change it for every test."
  - SRE/10_generating-test-ideas-research-data.transcript.txt "make sure you're incorporating score of some description that relates back to the supporting data"
- 进阶（Online Dialogue 的做法）：用历史测试的"某机会 × 某页面"的胜率 × 平均提升做预期提升，作为优先级分。但要累计至少 40 个实验才可用，在此之前用 PXL 类框架。
  - AEM/07_meta-analysis.transcript.txt "win rate of that opportunity on that page times the average uplift"
  - AEM/07_meta-analysis.transcript.txt "the prioritization framework only works after running 40 experiments or more"
  - 小团队一年也达不到 40 次渠道测试，所以这个方法暂不适用（推断）。
- 把"问题"和"机会"分开排：已知漏斗问题先修，新渠道是机会，放后面（见 1.6）。
- 把点子做成一个季度的策略：几个主题 + 允许根据首批测试结果调整：
  - AEM/02_strategic-testing.transcript.txt "Your initial A/B tests may reveal new directions to pursue"

## 4. 线索定义与交接

### 4.1 课程对"线索定义"的态度：先对齐词汇，不是给一个标准定义

- 问题的根源：双方用同一个词，意思不同。
  - ALIGN/07_seeing-through-sales-eyes-and-bridging-goals.transcript.txt "we say the same words, but we mean different things"
- 做法：建一个术语表，把 lead / contact / MQL / SQL / opportunity / campaign / program 讲清楚，并且把方案画出来。
  - ALIGN/07_seeing-through-sales-eyes-and-bridging-goals.transcript.txt "we are developing a glossary of terms"
  - ALIGN/07_seeing-through-sales-eyes-and-bridging-goals.transcript.txt "You have to build programs in a way that makes them visual"
  - ALIGN/17_build-your-alignment-brief-leadership-and-sales.page.txt "Propose a shared glossary that covers lead, contact, MQL, SQL, opportunity, campaign, and program"（页面）
- 课上学员给出的定义只是讨论素材，讲师没有定稿，不能当课程标准。例如学员回答的 SQL：
  - ALIGN/07_seeing-through-sales-eyes-and-bridging-goals.transcript.txt "Two or more BANT qualifiers identified."（学员发言）
  - ALIGN/07_seeing-through-sales-eyes-and-bridging-goals.transcript.txt "Someone who has been vetted and is qualified enough for sales to reach out."（学员发言）

### 4.2 "合格线索"靠"最佳客户画像"而不是打分

- 合格 = 像"最赚钱的客户"。讲师（Mason Cosby，ScrappyABM）的算法是按客户分群算 LTGP:CAC（生命周期毛利/获客成本），排名最高的一群就是最佳客户；毛利不是收入。
  - ALIGN/03_find-and-prove-your-best-customers.transcript.txt 里有完整讲解（页面 14 的练习把它变成了五步：拉近 12-24 个月数据、分群算比值、取前 20%、标出不要的群、写一句定义）。
  - ALIGN/14_build-your-current-customer-profitability-map.page.txt "Draft a one-sentence, data-backed definition of your “best customer.”"（页面，含弯引号）
- 小公司的现实做法：没有完整财务数据时，用留存时间长、转介绍多、案例相似度来近似：
  - ALIGN/04_validate-and-refine-your-icp.transcript.txt "One of the most underutilized ICP tracking components is: which customers refer us more business?"
- 也要定"负面信号"（排除条件）。讲师自己的例子（他的服务公司，ABM 项目）：
  - ALIGN/04_validate-and-refine-your-icp.transcript.txt "if a company wants to close in two weeks or less"（该句前面的上下文是：他们把"想两周内成交"加进了客户画像的"减分项"，因为这类客户对项目期望不现实。）
- 过滤问题：GTM 课（Trevor）的做法是在表单之后再用 2-3 个"能淘汰不合适的人"的问题，通过短信/电话由 AI 或人来问；例子里的问题是客户数量、有没有标准流程、为什么增长不了。
  - GTM/18_workshop-lead-management-systems.transcript.txt "What are the 2 or 3 questions I could ask"
  - GTM/09_lead-gen-101-minimum-confidence-tests.transcript.txt "you need to have systems built in to filter out the low quality leads"
- 打分（lead scoring）：讲师说开始时可以只有"合格/不合格"，之后再根据网站访问等加权重；权重一开始靠猜，要看转化数据再改。
  - GTM/18_workshop-lead-management-systems.transcript.txt "basically our lead score was purely pass or fail"
- 质量比数量：
  - GTM/19_allbound-marketing-scale.transcript.txt "I would way rather have 80 really good conversations than 150 pretty mediocre ones"
  - （讲师例子：用 AI 把 800 个潜在线索筛到 80 个。）

### 4.3 响应时限（谁跟、多快跟）

- 课程只给了一个方向：表单提交后几分钟内联系。
  - GTM/17_lead-management-systems.transcript.txt "within a couple of minutes of you filling a form out"
  - GTM/18_workshop-lead-management-systems.transcript.txt 的演示里，表单提交后约 2-5 分钟在 CRM 里创建联系人并发短信，问"现在方便聊吗"，对方回复才打电话。（讲师演示的工具流程，不是 SLA。）
- 没有"销售在 X 小时内必须跟进，否则回流市场"之类的规则（缺口）。
- 谁跟：课程的原型是"AI 外呼/短信先筛，合适的才交给人"。
  - GTM/18_workshop-lead-management-systems.transcript.txt "the ones that are good fit get passed off to a human"
  - 同一节里，讲师说他的演示等同于一个销售开发（SDR）；对小公司来说，这个人可以是创始人或市场负责人。
- 没成交的线索不丢：约 90% 的买家当下没准备好，要设定"两个月后再联系"的提醒。
  - GTM/18_workshop-lead-management-systems.transcript.txt "something like 90% of buyers aren't ready to buy right now"（讲师引的"通用说法"，没给来源）
  - GTM/18_workshop-lead-management-systems.transcript.txt "that doesn't mean they're never a good fit"
- 讲师在这里特别提醒：不要对没有来往过的人自动外呼，多数地区违法；不要同一天发多封重复信息。
  - GTM/18_workshop-lead-management-systems.transcript.txt "pick 3 to 5 random contacts and just see what their message flow"（每周抽 3-5 个联系人，看他们实际收到了什么。）

### 4.4 交接字段

- 逐字稿没有给"交接单字段清单"。能引的依据：
  - 线索进来就要写进 CRM，并保留来源，方便以后按来源筛掉低质量：
    - GTM/09_lead-gen-101-minimum-confidence-tests.transcript.txt "as the lead comes in, put it right into your CRM"
  - 平台内表单的问题数量：Meta 最多 4 个，讲师一般不超过 2 个，第一次投放不加问题（GTM/09，同一节），这些问题就是交接时最先拿到的字段。
  - 营销活动要标记：活动标签、活动名称、阶段规则，并且在"账户"层面而不只是联系人层面看进展。
    - ALIGN/16_design-4-d-sales-activation-play-near-term-pipeline.page.txt "Make sure you can see direction at account level, not only at contact level."（页面）
  - 衡量指标：
    - ALIGN/16_design-4-d-sales-activation-play-near-term-pipeline.page.txt "accounts enrolled, meetings booked, opportunities created, and revenue influenced"（页面）
  - 活动里营销和销售各管什么要写清楚：
    - ALIGN/16_design-4-d-sales-activation-play-near-term-pipeline.page.txt "assign clear ownership between marketing and sales so the play does not stall"（页面）
- （推断）一个最小交接字段：来源渠道/活动、提交时间、联系方式、过滤问题的回答、是否符合客户画像、下一步和负责人。课程没有给这张表。

### 4.5 销售反馈怎么回到市场

- 学员在课上说希望从销售拿到什么：
  - ALIGN/02_why-alignment-matters.transcript.txt "Feedback from sales on what's working and what isn't."（学员发言，讲师逐条念出）
- 反馈回流到客户画像：成交后看留存、复购、转介绍、NPS，用它们更新"最佳客户"定义。画像要定期更新，有检查点，否则就是一张没人碰的表。
  - ALIGN/04_validate-and-refine-your-icp.transcript.txt "If we don’t see data updating, if there are no checkpoints"
  - ALIGN/04_validate-and-refine-your-icp.transcript.txt "Who has built a target account list that now lives in a spreadsheet"
  - ALIGN/04_validate-and-refine-your-icp.transcript.txt "Data decays quickly."（讲师给的数据衰减约 22.5%/年，来源未说明）
- 页面练习要求：约定销售日历（定期的管道评审、给营销的外联时间）：
  - ALIGN/17_build-your-alignment-brief-leadership-and-sales.page.txt "pipeline reviews, time for outbound on your tiers"（页面）
- 营销侧要主动承担：
  - ALIGN/10_accepting-responsibility.transcript.txt "it's in your control to fix it"
  - 讲师教的开场话术（页面和逐字稿都有）：先承认现在需要管道，再说现在能做什么、有什么风险。
- 时间线差异：双方要的东西一样，只是时间尺度不同：
  - ALIGN/02_why-alignment-matters.transcript.txt "we want the same things but on different time horizons"

### 4.6 销售激励

- 销售愿不愿意跟营销线索，取决于提成：
  - ALIGN/12_closing-thoughts.transcript.txt "if a seller makes more money working with marketing, they will work with marketing"
  - ALIGN/12_closing-thoughts.transcript.txt "do you know how your sellers make their commissions?"
- 营销改不了提成，只能用自己预算做短期补贴：
  - ALIGN/12_closing-thoughts.transcript.txt "Marketing cannot change sales compensation."
  - ALIGN/12_closing-thoughts.transcript.txt "marketing will pay an extra incentive out of its own budget"
- 讲师自己的例子：他公司的销售拿开票收入的 5%，不管线索谁来的，有 60 天退出条款（Mason 的例子）。小公司（一两个人）里"销售"往往就是老板，这一节的价值主要是"别让提成设计和线索来源冲突"（推断）。

## 5. 小团队怎么跑节奏

- 课程没有专门为"一两个人的团队"设计节奏，下面是可引的零散依据：
- 文档用最简单的工具即可，表格就是好的起点：
  - AEM/05_documentation-and-communication.transcript.txt "this is also a great place to start"
  - 讲师（Ruben）提到的 Airtable 可以算胜率、做每周会议用的看板，免去手写文档。
- 周会：大团队的做法是每周例会汇报测试报告，复盘时请负责人讲测试简报、评审小组提问。
  - AEM/05_documentation-and-communication.transcript.txt "weekly meetings where you share test reports"
  - AEM/06_engaging-workshops.transcript.txt "all hands weekly meeting"
- 记录为什么要做：人会走，需要有地方积累输赢的经验。
  - AEM/05_documentation-and-communication.transcript.txt "First of all, people leave."
- 每次测试结束回答五个问题（假设对不对、与已知研究是否一致、说明了什么需求、下次改什么、后续实验）。
  - AEM/07_meta-analysis.transcript.txt "what are good follow-up experiments?"
- GTM 课的节奏：先几天内的小冲刺，再几周的表单测试，再几个月的规模化；每周抽查联系人收到的信息（见 4.3）。
- ALIGN 课的节奏：一页对齐简报 + 60 分钟会议议程；活动用"四周搭建计划"：第 1 周对齐和数据，第 2 周内容和运营搭建，第 3 周测试和文档，第 4 周上线和培训（页面练习）。
  - ALIGN/16_design-4-d-sales-activation-play-near-term-pipeline.page.txt "alignment and data in week 1, content and ops build in week 2"（页面，后两周见页面原文）
- 其余（例如每周几分钟的站会、每月复盘一次）课程没有给，属于（推断），建议写成"季度初约定、每周更新一张表、每个测试结束写一页记录"。

## 6. 资料缺口

1. 三个 B2B 实验网络研讨会（b2b-experimentation-overlooked-growth-lever、unlocking-growth-b2b-experimentation、best-marketers-dont-guess-they-test）和销售市场 25% 收入缺口的网络研讨会（sales-marketing-leadership-and-25-revenue-gap）：课程目录是空的，只有 intro 里的简介页，没有内容可引。
2. 没有"小样本/低线索量"的专门课程：没有讲先导指标、前后对比、贝叶斯、序贯检验的实际操作；STAT 课假设流量是几十万。
3. "该不该跑 A/B"的决策树和"如何验证网站改动"的蓝图，只在逐字稿里被提到，内容在资源文件里，没有读到。
4. PXL 的具体问题清单在课程模板里，逐字稿没有；PXL/ICE/PIE 的转写有误。
5. 没有线索 SLA 的硬指标，也没有交接字段表、销售退回线索的流程、反馈回路的频率。ALIGN 课的重点是客户画像、目标账户、提成和话术，不是线索运营；GTM 课的线索管理偏 AI 外呼工具演示。
6. 课程语境是 SaaS/辅导/ABM 和电商，没有民宿代运营或小型代理的例子；所有数字都来自讲师自己的客户，不能直接当作两家公司的目标值。
7. ALIGN 课的页面 13-17 是练习说明（页面），没有视频逐字稿；工作簿 _doc 文件我只抽查了关键词，没有逐行通读。
8. GTM 的 05/08/12/16 等课只有页面没有逐字稿；15 号（落地页优化）和 10/11（Facebook 表单/创意）只读了与本任务相关的开头或片段，没有通读。
9. 没有读 experimentation-program-management（只有 intro 简介），AEM 课的 03 想法产生、04 变更管理、10-11 成熟度与卓越中心只做了关键词检索，没有通读。
