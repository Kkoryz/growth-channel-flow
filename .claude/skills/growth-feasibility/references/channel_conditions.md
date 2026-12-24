# 渠道适用条件和不适用条件（rubric 各渠道 `gate` 条件的来源）

2026-12-24 按课程改：第 10 步不再设打分前门槛。本文件的"该做 / 不该做"条件改作打分和品牌另评时看的条件：增长渠道打相关度、潜在触达时看，入围后算账判"受众太小"时也看；品牌渠道判"买家每周在、进得去"时看。下文"门槛"二字照旧保留，意思按这一条读（growth-feasibility SKILL F04、F07、F09）。

用途：给 rubric.yaml 里每个渠道的 `gate` 和 `signals` 提供课程里明确说过的"该做 / 不该做"条件。
规则：只收课程原话能支撑的条件；课程没讲的写"课程没讲：待找课"并给找课关键词，不拿推断顶替。免费材料（free/…）不是课，写"免费材料：…"；官方帮助文档和平台官方课写"平台官方说法"（2026-12-13 重找课补入）。
引语格式：`<slug>/<NN> "原文"`，原文逐字、不超过 15 个英文词；只有页面文字的课标"（页面）"。
说明：Meta、TikTok、Klaviyo、Whitespark、BrightLocal 是平台方或工具商自己的课，条件多为建议，不是对照实验。
渠道数：rubric 现有 40 个候选渠道（30 个通用渠道，加 10 个只在对应象限评的），2026-12-14 补了第 29–34 节的 6 个，2026-12-15 把第 34 节收窄成直邮和传单、补了第 35–40 节的 6 个传统（线下）渠道。传统渠道（rubric `digital: false`，含展会、自办活动和第 34–40 节）照常评（增长的打分、品牌的另评），结论一律"传统渠道参考"，不进推荐（课程没讲：业主规则（2026-12-15，只推荐数字渠道））。本文件的节号不和 rubric 一一对应：短信（第 26 节）、播客（第 27 节）是并进别的行的条件（短信算邮件那一行，播客算借势），合作和转介绍合写在第 19 节。2026-12-14 查缺时并进现有渠道的平台见文末"并进现有渠道的平台"。

## 通用门槛（所有渠道）

- 适用：入围后把渠道的成本和受众规模粗算一遍，太贵或受众太小才排除（2026-12-24 起放在打分之后，见 SKILL F09）。`growth-strategy/29 "Either the costs are too high or the audience is too small."`
- 适用：品牌渠道和增长渠道分开排，不放在一起比。`growth-strategy/26 "prioritize them separately and work on them separately"`
- 不适用：还没找到产品和市场的匹配，就不要直接选渠道。`growth-strategy/32 "don't skip this and go straight to the channels"`
- 不适用：付费类渠道，输光测试预算也不能接受的，不做。`plan-validate-and-scale-your-ppc-campaigns/16 "Don't play if you're not willing to lose."`
- 适用：能在这个渠道上定向到理想客户，就可以用（渠道评估先问这一条）。`b2b-demand-generation-fix-your-b2b-playbook/08 "If you can target your ICP on a specific channel, then you can use it"`
- 适用：付费渠道能装上转化追踪。`plan-validate-and-scale-your-ppc-campaigns/21 "Now the next step is a non-negotiable for us."`

## 1. SEO（自然搜索）

适用条件
- 要有现成的搜索需求。`bottom-funnel-seo-strategies-win-tough-niches/03 "do you even have demand out there for the thing that you offer?"`
- 搜索结果页要能打赢，不是被大站或官方文档占满。`bottom-funnel-seo-strategies-win-tough-niches/05 "Competition level in the market, are you up against results that are impossible to conquer?"`
- 选词先看搜索需求。`sg/ahrefs_seo_course_beginners_2021_all14/00 "we want keywords that have search demand"`
- 新站打不过大站的词。`sg/yt_surfer_seo_ai_seo_course_2026/00 "A brand new website is not going to outrank Amazon for running shoes"`

门槛（业主 2026-12-12 定"以课程为主"，按下面两句写）
- 几乎每家都该做 SEO，默认过门槛。`run-efficient-organic-and-paid-b2b-campaigns/09 "For almost every company, start with SEO, paid search, and an organic motion."`
- 只有全新、还没开张的业务先投广告验证报价，SEO 判 wait。`sg/yt_surfside_local_seo_course_2026/00 "for brand new business, is run paid advertising"`、同课 `"do we have a good offer for what we're offering"`
- 上面"适用条件"里的搜索需求、结果页难度改放进相关度和竞争能力打分，不再当门槛。

旧的不适用条件（保留记录，不再当门槛，只影响打分和预期）
- 讲师明说不是每家公司都该做 SEO。`bottom-funnel-seo-strategies-win-tough-niches/05 "I definitely don't think all companies need to do SEO."`
- 产品还只是假设时不做。`bottom-funnel-seo-strategies-win-tough-niches/03 "there's no point in doing SEO if you just have, like a hypothesis"`
- 见效慢，想短期出量的不适合。`b2b-gtm-strategy-get-10m-arr/09 "SEO can take 12–18 months."`、`sg/yt_surfside_local_seo_course_2026/00 "SEO is not the way to do it fast."`

## 2. AI 搜索（GEO）

适用条件
- 要先有可被引用的页面和 SEO 基础（对应 rubric"还没有网站时 wait"）。`sg/yt_ahrefs_aeo_course_full_86min/00 "SEO is the foundation of AEO"`
- 值不值得做的数据（Ahrefs 自家站，只支撑"值得做"，不支撑门槛）：`sg/yt_ahrefs_aeo_course_full_86min/00 "AI referral traffic accounts for about 0.25% of a site's total traffic"`、`"our AI visitors convert at 23 times the rate of organic search visitors"`；本地搜索：`whitespark/guides/03 "AI Overviews appear on ~68% of local searches"`
- 门槛（业主 2026-12-12 定"以课程为主"）：默认过门槛。依据偏弱：原文讲的是把产品页写全（规格、用法、材料）对哪类业务都管用，不是专门讲谁该做 GEO。`sg/yt_vasco_geo_beginner_full_course/00 "works for any niche honestly"`、同课 `"doesn't matter what you do, this works regardless."`
- 买家会不会问 AI 推荐服务商，放进相关度按证据打；还没有网站、没有可被引用的页面，放进资源匹配打低（不再判 wait）；资源不计总分（业主规则 2026-12-21），不压排名，只标"资源不够：缺什么"。
- 哪类业务该做、哪类不该做的专门依据：课程没讲：待找课。找课关键词：GEO who should invest、AI search not worth it、zero-click B2B when。

使用注意（不是门槛）
- 说法不能全信：AEO 圈很多说法是没验证的意见，先验证再用。`build-your-aeo-research-pipeline/02 "unverified opinion, or contradicts Google's own guidance"`（页面）
- 测量精度门槛：样本太小只能看方向。`ai-visibility-measurement/09 "Two mentions in five answers is 40%, give or take 43 points"`（页面）

## 3. Google 商家资料（GBP）

适用条件
- 要有当面服务（有门店或上门）。`whitespark/guides/11 "serves customers virtually instead of face-to-face, it is automatically ineligible"`
- 上门服务型生意可以做。`brightlocal/gbp-handbook/08 "A business that visits or delivers to customers directly"`、`whitespark/guides/11 "go to customers’ locations to serve them face-to-face"`
- 评论要持续有新的（看近 30 天新增五星评论）。`sg/yt_surfside_local_seo_course_2026/00 "How many new five-star reviews do you have in the last 30 days?"`

不适用条件
- 纯线上、只发货不能做。`brightlocal/gbp-handbook/08 "only operate online, then you are not eligible"`
- 虚拟办公室和邮政信箱不行。`whitespark/guides/11 "Do not attempt to use virtual offices or P.O. boxes"`
- 地址在城市边界外会吃亏。`whitespark/guides/01 "A business address outside Google Maps city borders hurts rankings."`
- 隐藏地址（只填服务区）排名会偏低。`whitespark/guides/11 "Google ranking businesses lower when their addresses are hidden"`
- 离营业地点远的地区难排上去。`sg/yt_surfside_local_seo_course_2026/00 "outside of that, it can be more difficult to rank"`
- 灰区：纯线上顾问类按服务区登记可能被封。`whitespark/guides/11 "could encounter a listing suspension if Google questions the legitimacy of the operation"`

## 4. LinkedIn（自然内容）

适用条件
- 现有线索里 LinkedIn 来的有一定占比（Storylane 的做法依据）。`b2b-gtm-strategy-get-10m-arr/03 "we were getting 20% of our pipeline from LinkedIn"`
- 在自己的小圈子里做最可见的人，不必和大号比。`run-efficient-organic-and-paid-b2b-campaigns/23 "Think of LinkedIn not as one ocean but as many ponds."`
- 本地 B2B 品牌尤其适合。`whitespark/guides/05 "B2B local brands may find LinkedIn especially helpful"`
- 买家是个人消费者也不直接 fail：多数本地商家都该建一个 LinkedIn 页面，相关度照证据打（业主 2026-12-12 定"以课程为主"）。`whitespark/guides/05 "Most local businesses should create a LinkedIn page"`
- 要用个人号做，公司主页互动低。`b2b-gtm-strategy-get-10m-arr/10 "company pages get low engagement"`

不适用条件
- 不要按带来多少访问评价它。`content-strategy-demand-generation/13 "the traffic benefits are a bit overstated"`
- 付费放大要有最低网站流量，不到就先不放大。`run-efficient-organic-and-paid-b2b-campaigns/09 "Add retargeting as soon as you have ~300+ website visitors."`

## 5. Facebook 群

适用条件
- 群适合双向沟通，主页适合投广告。`meta/facebook-pages-groups/02 "consider using a Page for advertising and a group for two-way communication."`
- 本地消费者会在自己加的群里找推荐。`whitespark/guides/05 "an additional 20% count on the Facebook Groups they’ve joined"`
- 买家可能出没的地方要先画图再判断。`b2b-gtm-strategy-get-10m-arr/03 "List 10–20 places they could hang out."`

不适用条件
- 课程没讲：待找课（没讲哪类买家不适合）。找课关键词：Facebook groups B2B lead generation、community-led growth when not、Facebook group moderation rules。

## 6. Facebook 主页

适用条件
- 主页洞察要有一定粉丝才有用。`meta/video-tutorials/01 "Page insights are most useful for Pages with at least 100 likes."`
- 每周要有持续互动。`meta/facebook-pages-groups/08 "aim for at least 15 engagements per week"`
- 营业时间内一小时内回评论。`meta/facebook-pages-groups/08 "respond to any comments within an hour during business hours"`

不适用条件
- 维护不了就别开（对应 rubric"做不到时 wait"）。`whitespark/guides/05 "Don’t launch a social asset you can’t maintain"`
- 社媒很少是买家找服务的起点。`whitespark/guides/05 "just 1% of consumers start the local business discovery process on social media"`
- 哪类买家不该做：课程没讲：待找课。找课关键词：Facebook page B2B services、organic reach decline Facebook、small business Facebook page ROI。

## 7. YouTube

适用条件
- 买家会搜的题目（做"搜索型"而不是"爆款型"视频），对应 rubric"买家会搜怎么做类视频"。`sg/yt_ahrefs_aeo_course_full_86min/00 "you want to target what I call search hits, rather than viral hits"`
- 本地社区里视频可能是最强的触点。`whitespark/guides/05 "YouTube might be your strongest connector to the local community"`
- 发布频率（门槛按这条，业主 2026-12-12 定"以课程为主"，替换原来的 Claude 规则"至少每两周一条"）：每月一条、配一篇文章，视频描述里链网站、网站里嵌视频。`sg/yt_surfside_local_seo_course_2026/00 "publish one YouTube video a month that goes along with our blog article"`、同课 `"we link our website in the YouTube video description"`

不适用条件
- 免费材料（Ahrefs，只影响打分，不当门槛）：题目没有搜索量就没有搜索流量 `free/art_ahrefs-youtube-seo/00 "If you're not targeting keywords with search volume"`；小频道别去碰前几名都是大频道的词 `free/yt_ahrefs-youtube-seo-rank-videos/00 "it'll be a David and Goliath story"`。
- 发布频率说法不一：Ahrefs 自家频道每周一条（免费材料：`free/art_ahrefs-youtube-seo/00 "we publish one video per week"`），门槛仍按上面课程的每月一条。
- 课程没讲：待找课。B2B 自然流量的回报周期没有依据（唯一的 B2B 数字是讲师自述的付费 YouTube：`experimentation-led-gtm/19 "I'm not an organic YouTube marketer."`；免费材料里只有 Ahrefs 一个案例 `free/art_ahrefs-youtube-seo/00 "Within 7½ months, we achieved some killer rankings"`）。找课关键词：YouTube channel strategy B2B、video marketing ROI、YouTube payback period。

## 8. Instagram

适用条件
- 要有一个能长期维持的发布节奏。`meta/instagram-organic/01 "Set a schedule you can maintain."`
- 每周发帖次数有最低建议。`meta/instagram-organic/03 "Post at least 3 times a week to maintain an active online presence."`

不适用条件
- 当地买家不在 Instagram 时选别的平台。`whitespark/guides/05 "Instagram just isn’t the best fit"`
- B2B 或服务类是否适合：课程没讲：待找课。找课关键词：Instagram B2B services、Instagram for professional services、Instagram ROI local business。

## 9. TikTok

适用条件
- 要先有明确的内容定位。`tiktok/how-to-increase-engagement-on-tiktok/04 "I create [content] for [audience] who want [value]."`
- 平台说企业号也适合服务类（平台方说法）。`tiktok/getting-started-on-tiktok/06 "with your brand, retail shop, organization, or services"`

不适用条件
- 奖励计划只给个人账号，企业账号拿不到。`tiktok/getting-started-on-tiktok/06 "Exclusively for Personal Account holders"`
- 倾向（不是门槛）：用户刷 TikTok 时没带着找服务的目的。`content-strategy-demand-generation/11 "nobody goes to TikTok with a plan"`
- 课程没讲：待找课（没讲哪类买家不在 TikTok）。找课关键词：TikTok B2B、TikTok audience demographics business、TikTok for lead generation。

## 10. X

适用条件
- 只被列为可选的自然渠道之一，要由创始人或专家来做。`run-efficient-organic-and-paid-b2b-campaigns/09 "your organic channel could be Twitter/X, YouTube, or Facebook"`

不适用条件
- 带来的访问很少，课程不支持把它当流量渠道，只写最小动作（原"每天发一次"的引语不再当 X 的做法依据：那位讲师在别处说自己不做 X）。`content-strategy-demand-generation/13 "the traffic benefits are a bit overstated"`
- 平台上不能直接收线索。`experimentation-led-gtm/09 "X, for example, no longer has on platform leads."`

## 11. Reddit 和论坛

适用条件
- 选买家每周都会出现、并且能说出负责人的地方。`build-brand-mental-availability-zero-click-behavior/08 "pick where your ICP shows up weekly, and you can name the owner"`

不适用条件
- 有的子版块完全不许自我推广，先读版规。`whitespark/guides/05 "Some subreddits forbid all forms of self-promotion."`
- 不自建版块刷帖，要进到买家已有的讨论里。`borrowed-attention-winning-pipeline-zero-click-environment/01 "create your own subreddit and to post spammy stuff"`（讲的是别这样做）、同课 `"you need to find a way to be there"`
- 其余课程没讲：待找课（没有专门的 Reddit 课，没讲哪类买家不在 Reddit）。找课关键词：Reddit marketing、community marketing forums、Reddit ads B2B。
- 本地服务业务按服务区域内的买家判：本地版块（城市、地区版块）每周有买家才算，全球版块再活跃也只作 VoC 来源，不算过门槛。课程没讲：Claude 规则（待找课）。找课关键词：local business Reddit marketing、city subreddit promotion。

## 12. 小红书

CXL 和已购课程没有小红书课；下面是平台官方课（种草学《客资实战新手必修课》）和从业者文章。

适用条件
- 平台官方说法：课程对象是"线索行业"商家（靠私信、留资拿客户的生意）。`free/zcx-4249-5620/00 "线索行业的商家"`；从业者举例装修、婚摄、珠宝、旅游等：`free/art_woshipm-xhs-leads-lowcost/00 "通过笔记将客户引流到微信"`
- 平台官方说法：要投放（聚光）先认证企业号，企业号要工商资质。`free/zcx-4249-5778/00 "也需要先认证企业号"`、`free/zcx-4249-5620/00 "并能提供相关的工商信息资质证明"`。没有可认证主体的海外业务只能做自然笔记。
- 免费材料（B2B）：先定以线索为主还是声量为主，粉丝多不等于客户多。`free/art_woshipm-b2b-xiaohongshu/00 "核心目标是获取高质量的销售线索"`、`free/art_woshipm-b2b-xiaohongshu/00 "粉丝量≠客户量"`

不适用条件
- 平台官方说法：禁投行业不能投聚光（只影响投放，自然笔记照常评），和海外业务相关的有海外置业、投资移民。`free/zcx-4249-5778/00 "不可推广海外置业、法拍房"`、`free/zcx-4249-5778/00 "不可推广海外运产、投资移民"`
- 目标买家里没有说中文的群体就 fail：课程没讲：待找课（材料都只讲国内用户，没讲海外华人）。找课关键词：RedNote overseas Chinese audience、Xiaohongshu cross-border business、Chinese social media marketing outside China。
- 品牌还是增长：材料说企业号兼顾品牌宣传和线索（`free/art_woshipm-xhs-leads-lowcost/00 "作用：品牌宣传+线索转化"`），rubric 仍按课程把社媒归品牌渠道（`growth-strategy/26 "social media, PR, SEO, community, e-mail, newsletter"`），见冲突记录。

## 13. 微信

没有微信课；下面是企业微信官方帮助和从业者文章。

适用条件
- 免费材料：私域分复购型和深度服务型，ToB 服务属深度服务型（看咨询转化和转介绍）。`free/art_woshipm-private-domain-two-modes/00 "典型业务：ToB服务"`
- 平台官方说法（企业微信功能限制，只进 signals）：客户群最多 500 人。`free/doc_wecom-customer-groups/00 "客户群人数最高可达500人"`

不适用条件
- 目标买家里没有说中文的群体就 fail：课程没讲：待找课（材料没讲海外或华人）。找课关键词：WeChat for overseas Chinese、WeChat private domain B2B、WeChat group community。

## 14. Google 搜索广告

适用条件
- 要有测试预算。`plan-validate-and-scale-your-ppc-campaigns/03 "if you can't put any money behind these campaigns"`
- 高意图词至少要有一些搜索量。`b2b-demand-generation-fix-your-b2b-playbook/04 "make sure that there's at least some volume on high intent keywords"`
- 先在 Keyword Planner 里用常识词试，要看到有词有量。`plan-validate-and-scale-your-ppc-campaigns/12 "might mean that it's not really going to be a great channel for you here"`
- 适合新品牌、新产品、限时促销这类别人还搜不到的情形（课程列举的付费场景）。`plan-validate-and-scale-your-ppc-campaigns/02 "maybe you're launching a new product or service"`

不适用条件
- 输不起测试预算就不做。`plan-validate-and-scale-your-ppc-campaigns/16 "Don't play if you're not willing to lose."`
- 装不上追踪就不做。`plan-validate-and-scale-your-ppc-campaigns/21 "Now the next step is a non-negotiable for us."`
- 官网比竞品差时先改官网，别投。`b2b-demand-generation-fix-your-b2b-playbook/04 "be very honest with yourself, don't run Google Ads"`

## 15. Meta 广告

适用条件
- 平均订单金额 $75 以上（这是 B2C 电商的基准，不是硬门槛）。`validate-scale-your-meta-ads/17 "average order values over $75"`、`"mostly for B2C e-commerce brands"`
- 个人消费者类产品，Meta 上的受众够大。`plan-validate-and-scale-your-ppc-campaigns/12 "Meta ads is going to make a lot more sense"`

不适用条件
- 月花费低于 $2,000，不如用工具自动管理，不值得自己管。`validate-scale-your-meta-ads/02 "if you're spending under $2,000 dollars a month"`
- B2B 不因"按职位找到的人太少"直接不做（业主 2026-12-12 定"以课程为主"）：可以宽定向、靠素材把对的人筛出来，按证据打分。`b2b-demand-generation-fix-your-b2b-playbook/08 "targeting broad but having a super clear creative"`、同课 `"leverage the algorithm of Meta to deliver your ads to the right audience"`
- 只影响打分（潜在触达、竞争能力），不当门槛：按职位找企业买家时 Meta 受众太小。`plan-validate-and-scale-your-ppc-campaigns/12 "It's a pretty small audience when it comes to the meta ads platform."`

## 16. LinkedIn 广告

适用条件
- 客户终身价值约 $10,000 以上最合适；低于这个值不是不做，而是要测。`validate-scale-your-linkedin-ads/02 "a lifetime value over about $10,000"`、`"they may be successful or they may not"`
- 要能等 3 到 6 个月。`validate-scale-your-linkedin-ads/02 "set aside at least 3 to 6 months"`
- 月预算北美约 $5,000 起。`validate-scale-your-linkedin-ads/19 "starting around $5,000 per month"`
- 按职位和公司找买家的业务，值得测。`plan-validate-and-scale-your-ppc-campaigns/12 "LinkedIn is an absolute must to test"`

不适用条件
- 卖给个人消费者的产品，不是这个平台该做的事。`plan-validate-and-scale-your-ppc-campaigns/12 "LinkedIn isn't really the place to try and sell hiking boots"`
- 终身价值低于约 $5,000 风险就大了（新课，比上面"约 $10,000 最合适"更细）。`why-b2b-ads-fail-and-how-make-sure-yours-dont/01 "If it's below 5k, it starts to get dicey."`

使用注意（不是门槛）
- 受众规模：2–10 万很好，2 万以下也可以，至少 300 人。`validate-scale-your-linkedin-ads/08 "between about 20,000 to 100,000, you're doing great"`、同课 `"an audience size of at least 300 people"`。官方帮助建议 5 万以上（免费材料：`free/doc_linkedin-help-audience-size/00 "we suggest a minimum of 50,000 to drive results"`），按课程为主。
- 预算说法不一：思想领袖广告每月 $500–1,000 也能跑（`why-your-linkedin-ads-are-invisible-and-what-actually-works-now/01 "somewhere between 500 and a thousand dollars per month"`），小受众每月约 €2,500 能被看见（`b2b-demand-generation-fix-your-b2b-playbook/08 "expect to be spending about 2.5 k per month to be visible enough"`）。门槛仍按北美整套投放 $5,000 起，见冲突记录。

## 17. 邮件和通讯

归类：邮件订阅、通讯算品牌渠道；一对一的销售邮件、外联邮件算增长渠道，归"定向开发"（第 20 节）。`growth-strategy/26 "social media, PR, SEO, community, e-mail, newsletter"`、同课 `"more than, for example, sales emails"`

适用条件
- 名单上的人都主动同意过收营销邮件。`email-marketing-fundamentals/01 "everyone on this list already asked for marketing from us"`
- B2B 要先有线索培育序列再开表单。`email-marketing-fundamentals/07 "you better make sure that's in place before you launch the lead form"`

不适用条件
- 不买名单。`email-marketing-fundamentals/08 "Don't buy email lists."`
- 课程没讲：待找课（没讲名单多大才值得做）。找课关键词：email list size minimum、newsletter when to start、B2B email marketing small list。

## 18. 评论和目录站

适用条件
- 每次服务后及时、具体地请求评论。`brightlocal/review-handbook/08 "If you ask for a generic review, you'll get generic responses."`

不适用条件
- 只向满意客户要评论（筛选评论）违规，不能做。`brightlocal/review-handbook/24 "you must ask everyone for a review"`
- 自己这个行业没有评论平台，就不用评估这一项。`b2b-demand-generation-fix-your-b2b-playbook/04 "Are there any review platforms in your space?"`
- 平台要对口：服务类看 Clutch 这类。`b2b-demand-generation-fix-your-b2b-playbook/04 "Clutch mostly focuses on service businesses"`

## 19. 合作和转介绍

适用条件（合作）
- 对方是互补而不竞争的业务。`partner-customer-marketing/05 "a good partner is often a complimentary solution for a non-competitive business."`
- 要有长期打算。`partner-customer-marketing/05 "Long-term should always be the goal of partnerships."`

适用条件（转介绍）
- 要有忠实客户。`growth-strategy/30 "You need to have raving fans to refer."`
- 产品价格较低更容易有效。`growth-strategy/30 "a lower product cost tends to work better"`

不适用条件
- 对伙伴依赖度高。`partner-customer-marketing/05 "it's highly dependent on the partner"`
- 转介绍不是每个生意都适用。`growth-strategy/30 "It isn't relevant for every single business"`
- 要有客户基数，系数大于 1 才理想。`growth-strategy/30 "the ideal is more than one"`

## 20. 定向开发（ABM、外联）

适用条件
- 买家是公司里的一群人，不是个人冲动消费。`abm-get-roi-6-weeks/01 "Alliance marketing, sales and customer success teams around a set of shared target accounts."`（只支撑"面向目标公司"）；面对的是公司里的多人：`fix-abm-measurement-funnel-attribution-and-outcome-modeling/02 "In ABM, you’re dealing with accounts, not just individuals."`
- 账户少、单价高。`fix-abm-measurement-funnel-attribution-and-outcome-modeling/02 "ABM is often aimed at high value accounts, which means volume is low"`
- 有可用的第一方数据（老客户、已认识你的人）。`abm-get-roi-6-weeks/10 "there is an exponentially higher likelihood that they already know you exist"`
- 用 AI 选名单要有成交客户数据。`use-ai-abm-list-building-and-outreach/00 "you want to have at least 20 customers at a minimum"`
- 要能看到购买意图信号。`b2b-demand-generation-fix-your-b2b-playbook/04 "can you identify intent signals?"`
- 人工一对一触达由销售（本业务是业主本人）做，不由营销做。`b2b-demand-generation-fix-your-b2b-playbook/04 "Marketing shouldn't reach out to people manually."`

不适用条件
- 没有专人负责。`abm-get-roi-6-weeks/01 "Second, is a lack of dedicated resources."`
- 想短期出量。`abm-get-roi-6-weeks/09 "three to five month implementation process"`
- 买家是个人消费者（B2C）不做。`sales-marketing-leadership-and-25-revenue-gap/01 "it doesn't work in a b2c context"`
- 还没有产品市场匹配不做（wait）。`abm-roi-getting-started-and-seeing-results/01 "ABM is for companies that have found product market fit."`
- 客单价：课程讲适合的是平均合同额约 5 万美元、有销售在做外呼、能点名目标公司的业务。`sales-marketing-leadership-and-25-revenue-gap/01 "a fifty thousand dollar average contract value"`。免费材料（userled 自测文）更细：`free/art_userled-is-abm-right/00 "Below $30k ACV, the cost-per-account of running ABM rarely pays back."`；销售周期 8 周以上才适合：`free/art_userled-is-abm-right/00 "Your average cycle from first conversation to closed-won is 8+ weeks."`。客单价只影响打分，不当门槛（本业务的定向开发含业主一对一外联，不只是 ABM 项目）。
- 见效时间（免费材料）：第 3 个月看互动信号，第 9–12 个月看完整回报。`free/art_userled-is-abm-right/00 "Plan for engagement signals by Month 3 and full ROI by Month 9–12."`
- 外联回复率基准：整份名单 10% 回复是最低可接受线（讲 LinkedIn 和冷邮件外联）。`find-right-topics-get-higher-outbound-reply-rates/01 "minimum acceptable."`（前文 "if 10% of all of the contacts are replying"），可用作测试卡的成功标准参考。

## 21. 购物广告（含 Performance Max）

适用条件
- 平台官方说法：购物广告靠 Merchant Center 的商品数据投放，不靠关键词；要把 Google Ads 关联到 Merchant Center。`free/doc_googleads-shopping-ads/00 "Shopping ads use your existing Merchant Center product data (not keywords)"`、`free/doc_googleads-shopping-onboarding/00 "Link your Google Ads account to Merchant Center."`
- 平台官方说法：没开转化追踪会被限制花费。`free/doc_googleads-shopping-onboarding/00 "If conversion tracking is not active, Google Ads may limit your campaign spend."`
- PMax 要先有足够转化数据（课程讲 B2B 线索：每周 30–50 个转化）。`use-ai-max-and-pmax-b2b-without-losing-lead-quality/01 "Pmax is if you have enough data."`、同课 `"30 to 50 conversions a week"`；免费材料（Aaron Young）：一般不从 PMax 起步，先搜索、电商再加购物广告 `free/yt_aaronyoung-performance-max-setup-2026/00 "generally I wouldn't start off with performance max"`

不适用条件
- 没有商品数据、不能在线下单的（服务类、只收询盘的）做不了购物广告（由上面官方前提推出）。
- 最低预算、最低转化数：官方只给"推荐预算"不给金额；课程没讲：待找课。找课关键词：Shopping ads minimum budget、Performance Max conversion threshold。

## 22. 电商平台（如 Amazon）

适用条件
- 平台官方说法：做品牌备案要有注册商标或已提交申请（品牌方建议上架前先备案）。`free/yt_amazon-seller-university-beginner/00 "pending trademark application"`
- 复杂度常被低估，要当主要渠道、有人专门管。`growth-strategy/27 "underestimated in terms of complexity"`
- 哪类业务适合 Amazon、什么情况不该上：课程没讲：待找课。找课关键词：marketplace vs own store、Amazon seller marketing、Amazon PPC。

不适用条件
- 在 Amazon 上没有站内广告就很难起势，要有人专门管。`growth-strategy/27 "not possible to really build a lot of momentum without also running Amazon ads"`

## 23. 达人合作

适用条件
- 达人粉丝量的甜点区间。`b2b-gtm-strategy-get-10m-arr/09 "Our sweet spot is 5K to 100K followers."`
- 先小规模试三个月。`b2b-gtm-strategy-get-10m-arr/09 "We run all new influencers through a three-month pilot."`

不适用条件
- 有些品类这条路走不通（课程举例居家服务）。`b2b-gtm-strategy-get-10m-arr/08 "In some categories — like home services — this won’t work."`
- 见效慢，要有耐心。`b2b-gtm-strategy-get-10m-arr/09 "Influencers take 5–6 months to show if it’s working."`

## 24. B2B 平台（如阿里巴巴国际站）

> 业主 2026-12-12：先暂停过，同日改为按下面的简单规则打开评分，rubric `models: [BL, BE]`。

课程没讲：Claude 规则（业主 2026-12-12：国际站用简单 AI 规则，不找课，不是优先）。

适用条件（三条都满足才评）
- 卖的是实物产品，买家是海外批发商、品牌方或采购（工厂、外贸公司）。
- 同类供应商在平台上有活跃店铺（免登录能看到店铺和询盘入口）。
- 业主愿意出平台年费和推广费（金额是业主事实，没定就 wait）。

不适用条件
- 服务类业务、只做国内或只做零售。

## 25. 展会

适用条件
- 买家会去的展会和会议，要确认。`build-optimized-b2b-content-funnels-ai/08 "These are the trade shows and conferences where your audience spends time"`
- 买家可能出席会议和看行业刊物时，值得列入。`plan-validate-and-scale-your-ppc-campaigns/10 "possibly goes to conventions or conferences"`

不适用条件
- 课程没讲：待找课（没讲费用和门槛）。找课关键词：trade show ROI、exhibit at conference B2B、event marketing budget。

## 26. 短信

适用条件
- 要把短信当高价值渠道，给订阅者独特好处。`klaviyo/best-practices-for-adding-sms-to-your-email-strategy/01 "SMS needs to be positioned as a high-value channel"`
- 最适合限时、紧急的通知。`klaviyo/best-practices-for-adding-sms-to-your-email-strategy/01 "Last-call messages are most effective through SMS because of the urgent nature of the channel"`

不适用条件
- 要按合规要求做双重确认。`klaviyo/best-practices-for-text-message-compliance/01 "Double opt-in may be required by carriers"`
- 美国发营销短信要事先书面明确同意（免费材料：律所文章，法规原文 47 CFR 64.1200）。`free/art_natlawreview-tcpa-consent-revocation/00 "Prior express written consent is required for calls or texts to cell phones"`；没有这种许可名单时 wait。
- 课程没讲：待找课（没讲 B2B 或服务类是否适合，也没讲名单门槛）。找课关键词：SMS marketing B2B、SMS list size minimum。

## 27. 播客

适用条件
- 去别人的播客做嘉宾：选已出至少 20 集、近一个月到一个半月内还在更新的。`seo-link-building/09 "at least 20 episodes published"`、同课 `"within the last month or month and a half"`
- 自己开播客、赞助播客的适用条件：课程没讲：待找课。找课关键词：start a podcast ROI、podcast sponsorship B2B。

不适用条件
- 听众数据很难追踪，不能拿它当可衡量的渠道。`abm-get-roi-6-weeks/06 "podcast listenership is incredibly difficult to track"`
- 自己开播客很少有人主动找到，要靠别的渠道带人。`b2b-demand-generation-fix-your-b2b-playbook/08 "not a lot of people that will find my podcast"`

## 28. 公开招标门户

> 2026-12-13 补进 rubric（`public_tenders`，`models: [BL]`）：Frontop 测试时，政府和交通机构靠公开招标采购，主获客入口进不了评分表。

课程没讲：Claude 规则（待找课）。课程里只有零星提到买家会出 RFP，没有讲把公开招标当获客渠道怎么评。找课关键词：public procurement marketing、government tender business development、RFP response strategy。

适用条件
- 买家（政府、公共机构、大型业主）按规定公开招标采购这类服务，服务区域内近一季有对口招标。
- 有投标资质（注册、保险、资格预审或进了供应商名录）和写标书的人手。

不适用条件
- 买家不走公开招标（fail）。
- 有对口招标但还没有资质或没进供应商名录（wait，触发条件：拿到资质或进了名录）。
- 点名开发的名单不算这里，归定向开发（abm）。

## 29. Google 本地服务广告

> 2026-12-14 补进 rubric（`lsa`）：施工、上门服务类常见，按线索付费，和 Google 搜索广告的按点击付费分开评。

适用条件
- 按真实来电或线索付费，不按点击：`brightlocal/academy-syllabus-login-required/04 "only pay when a real customer calls"`（页面，BrightLocal 课程大纲，面向水管、电工、HVAC、律师、清洁等本地服务商）。
- 开放了的行业里它占结果页顶部：`whitespark/local-search-ranking-factors-2026/01 "they dominate the top of the search results and steal a large share of clicks"`；同一节列了排名看预算和出价、评论、服务选择、响应速度。
- Google Guaranteed 的意思是 Google 为商家的服务兜底：`brightlocal/local-seo-handbook/29 "Google will back the work of the business"`。

不适用条件
- 没有当面服务地址或上门服务区（同 Google 商家资料，fail）。
- 品类或国家没开放（fail）；开放范围是平台官方说法，本地没有文件：课程没讲：待找课。找课关键词：Local Services Ads eligible categories Canada、LSA verification requirements。
- 没有预算、过不了资质审核（wait）。

## 30. 展示、视频和其他平台广告

> 2026-12-14 补进 rubric（`display_video_ads`）：再营销、Google 展示、YouTube 视频广告、TikTok、Pinterest、Quora、Reddit 广告合一行；搜索广告（含 Microsoft）留在 Google 搜索广告那一行。

适用条件
- 网站有一定流量才先做再营销，不直接打冷受众：`growing-appsumo-80m-performance-marketing/04 "minimum of 5,000 to 10,000 uniques a month"`、同课 `"I would go first to retargeting."`
- 冷受众可以在 YouTube 前贴片上打：同课 `"show YouTube ads. So pre role ads at the beginning of YouTube videos."`
- B2B 可以用展示和 YouTube 视频再营销：`b2b-demand-generation-fix-your-b2b-playbook/08 "retarget with display ads, but also with video content on YouTube"`
- 其他平台是主力付费渠道跑通后的扩量：`plan-validate-and-scale-your-ppc-campaigns/29 "have you considered looking at Snapchat, TikTok, Reddit, Quora."`

不适用条件
- 展示广告点击便宜但流量质量低：`growing-appsumo-80m-performance-marketing/04 "it can also lead to a lot lower source of traffic"`
- 从零起步没有暖受众：`run-efficient-organic-and-paid-b2b-campaigns/09 "you have no warm retargeting audiences"`（wait）。
- TikTok 这类广告是短期渠道，效果掉得快：`growth-strategy/29 "These can deliver quick boosts, but the results often drop off just as quickly."`
- TikTok、Pinterest 广告没有专门课：课程没讲：待找课。找课关键词：TikTok ads for local business、Pinterest ads lead generation。

## 31. PR 和媒体报道

> 2026-12-14 补进 rubric（`pr`）：和借势分开。借势是去别人已经聚好受众的播客、通讯、活动露面；PR 是争取编辑和记者的独立报道。AI 引用补充调研（`scratch_offload/social_geo_1214/research_more.md` 第 4 节，免费材料：Muck Rack 称 AI 引用里 earned media 约占 84%）显示第三方媒体是 AI 回答的主要来源，单列更清楚。

适用条件
- 课程把 PR 列为品牌渠道：`growth-strategy/26 "social media, PR, SEO, community, e-mail, newsletter"`；PR 也能带有转化意图的流量：同课 `"you can use PR to have very bottom of the funnel kind of articles"`
- 数字 PR 被低估：`content-strategy-demand-generation/04 "Digital PR is totally underrated."`
- 做 AI 搜索要加码数字 PR：`free-webinar-aeo-geo-best-practices-what-works-2026/01 "you have to double down on digital PR"`（CXL 免费研讨会）。
- 本地业务可以给小报纸写评论文章：`whitespark/local-search-ranking-factors-2026/01 "Consider doing op-eds for smaller local newspapers."`

不适用条件
- 通稿本身不是好内容：`content-strategy-demand-generation/14 "press releases are not good web content"`（讲者本人看法）；不买通稿和付费软文。
- 没有新闻点、没人受访时 wait：课程没讲：Claude 规则（待找课）。找课关键词：PR readiness small business、local media relations、when to start PR。

## 32. 自办活动和自建社群

> 2026-12-14 补进 rubric（`own_events`）：开放日、参观日、讲座、工作坊、网络研讨会和自建社群合一行；去别人的活动归借势，展会单列。

适用条件
- 自己办活动、自己建社群是借不到受众时的做法：`build-brand-mental-availability-zero-click-behavior/02 "organizing your own events, running communities, being present in communities"`；`borrowed-attention-winning-pipeline-zero-click-environment/01 "you could be running your own events"`
- 和合作伙伴联办研讨会：`partner-customer-marketing/03 "it's a great way to use content marketing as a partner marketer"`
- 线上线下活动把社区聚起来：`klaviyo/retain-customers-long-term/06 "Bring your community together in both online and offline events."`（留存角度，适合已有客户）。

不适用条件
- 没人能主讲或主持（wait）；自建社群要先有一批客户：课程没讲：Claude 规则（待找课）。找课关键词：event marketing small business ROI、open house lead generation、webinar for service business。

## 33. 联盟和佣金推荐

> 2026-12-14 补进 rubric（`affiliate`）：给第三方按成交付佣金，和不付佣金的老客户转介绍、互补公司的长期合作分开。

适用条件
- 课程把联盟归进付费循环：`growth-strategy/25 "paid media, affiliates, distribution partners"`
- 可以从转介绍起步再走到联盟：`growing-appsumo-80m-performance-marketing/02 "we went from referral to affiliate marketing"`
- 联盟和付费广告都是按结果付钱，差别在可控程度：`growing-appsumo-80m-performance-marketing/03 "the control that you have over the program"`

不适用条件
- 每单毛利撑不起佣金、没法追踪来源（fail）；找不到按佣金推荐的人、佣金没定（wait）：课程没讲：Claude 规则（待找课）。找课关键词：affiliate program for service business、referral fee B2B、affiliate commission margin。

## 34. 直邮和传单（`offline_ads`）

> 2026-12-14 补进 rubric（`offline_ads`，`models: [CL, CE]`），原来是直邮、报纸、广播、户外、流媒体电视合一行；2026-12-15 收窄成直邮和传单（id 不变，旧业务 csv 里有这行），其余拆成第 35–37 节，流媒体电视并进展示、视频和其他平台广告（第 30 节）。课程对照见 `scratch_offload/two_flows_1215/fill_A2_A4.md`"传统渠道对照表"。

范围：寄到服务区域住户的直邮明信片、传单、门挂、优惠券册。B2B 给重点客户寄东西归定向开发（第 20 节）。

课程只有零星几句（B2C 直邮和传单没有专门课）：
- 直邮周期长：`email-marketing-fundamentals/01 "It takes weeks to get printed, maybe another week in the mail"`
- 印刷物放二维码接到线上名单：`klaviyo/grow-your-mobile-messaging-strategy/02 "bridge the gap between physical touchpoints"`
- B2B 重点客户直邮有效（归定向开发）：`abm-get-roi-6-weeks/09 "high quality direct mail to key accounts"`
- 课程里的"flyer"只是比喻（把传单递给已经走进店里的人），不是讲线下渠道：`bottom-funnel-seo-strategies-win-tough-niches/03 "handing a flyer out to somebody that's already walking into the pizza shop"`

不适用条件
- 没有印刷和投递预算（wait）；没法用专属电话、二维码、优惠码追踪回应（wait）：课程没讲：Claude 规则（待找课）。找课关键词：direct mail ROI local business、door hanger marketing、flyer distribution local business。

## 35. 报纸、杂志和社区刊物（`offline_print`）

> 2026-12-15 补进 rubric（`models: [CL, CE]`）：在本地报纸、杂志、社区刊物上买广告位，含本地中文报纸、华人黄页这类纸媒。争取报道和评论文章归 PR（第 31 节），网上目录（含网上黄页）归评论和目录站（第 18 节），B2B 行业刊物广告归展会（第 25 节）。

课程只有零星几句：
- 纸媒付费位受篇幅限制：`content-strategy-demand-generation/03 "a magazine spot or newspaper, limited by space"`
- 先问买家读哪些刊物：`b2b-demand-generation-fix-your-b2b-playbook/02 "do they read any trade magazines"`
- 黄页在课程里只作网上目录之一：`sg/yt_surfside_local_seo_course_2026/00 "Yellow Pages"`；纸质黄页、中文报纸课程没讲。

不适用条件
- 服务区域里没有买家读的纸媒（fail）；没有预算、没法追踪回应（wait）：课程没讲：Claude 规则（待找课）。找课关键词：local newspaper advertising small business、community newspaper ad ROI、ethnic media advertising。

## 36. 广播和传统电视（`offline_broadcast`）

> 2026-12-15 补进 rubric（`models: [CL, CE]`，role brand）：本地电台、传统电视和有线电视的广告和冠名，含中文台。流媒体电视（联网电视）走广告平台买、能追踪，归展示、视频和其他平台广告（第 30 节）：`ppc-marketing-era-ai-hyper-charged-or-overhyped/01 "TV advertising with either Roku or Disney"`。

课程只有零星几句：
- 课程把电视、广播和社媒、PR、SEO 同列为品牌渠道，所以 role 写 brand，按认知和品牌搜索衡量：`growth-strategy/26 "sales emails, loyalty programs, partnerships, influencers, TV, radio."`
- 广播看频次：`design-content-strategy-ai-visibility/25 "frequency, the amount of time somebody hears a radio ad"`

不适用条件
- 服务区域里没有买家常听常看的台（fail）；没有预算（wait）：课程没讲：Claude 规则（待找课）。找课关键词：local radio advertising small business、broadcast TV advertising minimum budget、ethnic radio advertising。

## 37. 户外、车身、招牌和店面（`offline_outdoor`）

> 2026-12-15 补进 rubric（`models: [CL, CE]`，role brand）：户外广告牌、公交和候车亭广告、自家车身、门店招牌和店面、工地围挡牌。传单并进第 34 节，不并这里。

课程只有零星几句：
- 买家常记不清是在哪看到的：`b2b-demand-generation-fix-your-b2b-playbook/09 "Is it their billboards that I saw last week"`
- 车身、工服上的名称要和商家资料一致，可拍进商家资料：`whitespark/guides/06 "Capture branded work vehicles, uniforms, invoices, and marketing materials."`

不适用条件
- 没有自己的门店、车辆或工地，也没有广告位预算（wait）；只有现有位置的按现有位置评：课程没讲：Claude 规则（待找课）。课程没讲怎么选位置、怎么追踪。找课关键词：out-of-home advertising local business、vehicle wrap marketing ROI、storefront signage lead generation。

## 38. 赞助（`sponsorship`）

> 2026-12-15 补进 rubric（不限象限，role brand）：出钱或出物换挂名，赞助社区活动、本地球队、慈善活动、展会和行业会议。去别人的活动露面、播客和通讯赞助位归借势（第 27 节和 rubric `borrowed`），在展会摆摊归展会（第 25 节）。

课程只提到、没讲门槛：
- 赞助是品牌计划的战术之一：`brand-strategy/04 "partnerships that you want to go and create, sponsorships, events"`
- 社区、活动、赞助都带同一个观点：`build-brand-mental-availability-zero-click-behavior/06 "Communities, events, put sponsorship"`
- 会议赞助作例子：`design-content-strategy-ai-visibility/22 "fall conference sponsorships"`

不适用条件
- 找不到买家常去的活动或团体、赞助费没定（wait）：课程没讲：Claude 规则（待找课）。找课关键词：sponsorship marketing small business、local event sponsorship ROI、youth sports sponsorship local business。

## 39. 商会和线下人脉（`networking`）

> 2026-12-15 补进 rubric（不限象限，role brand）：商会、行业协会、华人商会、BNI 这类商家人脉组，定期参加聚会。商会和协会网上名录里的资料和链接仍归评论和目录站（第 18 节），长期互补合作归合作（第 19 节）。

课程只提到、没讲门槛（讲的是它带来背书、链接和关系，不是直接获客）：
- 付费入会的商会和人脉组换来背书和链接：`sg/yt_surfside_local_seo_course_2026/00 "business networking groups"`
- 商会链接让商家在会员里被看到：`brightlocal/local-seo-handbook/11 "A link from a local chamber of commerce, for example"`
- 人脉是一对一建关系，不是广撒：`content-strategy-demand-generation/13 "Think about networking versus promotion."`

不适用条件
- 没人能每月固定参加、会费没定（wait）：课程没讲：Claude 规则（待找课）。找课关键词：chamber of commerce membership ROI、BNI referral networking small business、local business networking lead generation。

## 40. 电话陌拜和上门拜访（`cold_outreach`）

> 2026-12-15 补进 rubric（不限象限，role growth）：按区域或名录逐个打电话、逐户或逐店上门，不事先点名具体客户。B2B 一对一的点名开发仍归定向开发（第 20 节）。电话和上门由业主或销售本人做，我们只写名单和话术草稿（CLAUDE.md 第 3 节红线：只到草稿）。

课程没讲：Claude 规则（待找课）。全部课程和免费材料里没找到电话陌拜、上门拜访（见 `scratch_offload/two_flows_1215/fill_A2_A4.md` 传统渠道对照表）。

不适用条件
- 没人能亲自打电话或上门（wait）；给个人消费者打电话却查不了谢绝来电名单（wait）；当地限制上门推销时只评电话部分：课程没讲：Claude 规则（待找课）。找课关键词：cold calling B2B small business、door to door sales local service、outbound sales prospecting calls。

## 并进现有渠道的平台（2026-12-14 查缺）

| 平台 | 算哪一行 | 出处 |
|---|---|---|
| Bing Places、Apple 商家资料 | Google 商家资料 | `whitespark/guides/12 "is effectively the largest shareholder in OpenAI’s ChatGPT"`；`brightlocal/local-seo-handbook/29 "Apple Business Connect is to Apple Maps what Google Business Profile is to Google Maps"` |
| Microsoft 广告（Bing 搜索） | Google 搜索广告（扩量） | `plan-validate-and-scale-your-ppc-campaigns/29 "Maybe test out Microsoft ads with Microsoft search."` |
| Yelp、BBB、Trustpilot、Angi、HomeStars、Houzz、Caring.com、Thomasnet 等行业目录，商会和协会名录，Nextdoor 商家资料 | 评论和目录站 | `brightlocal/local-seo-handbook/20 "A roofer needs Angi and the BBB. A dentist needs Healthgrades."`；`brightlocal/review-handbook/06 "Almost one in three US households use Nextdoor"`；`brightlocal/local-seo-handbook/11 "A link from a local chamber of commerce, for example"` |
| 短信、WhatsApp 群发 | 邮件订阅和通讯 | `klaviyo/grow-your-mobile-messaging-strategy/06 "Use WhatsApp over other mobile channels when you need highly interactive, real-time"`；`klaviyo/best-practices-for-text-message-compliance/01 "It's required to receive explicit consent from all your subscribers"` |
| Quora 等问答站 | Reddit 和论坛 | `seo-link-building/04 "use it to answer similar questions on Quora"` |
| Threads、Pinterest 自然内容 | Instagram | `meta/instagram-organic/02 "cross-post content you create to Facebook, Instagram and Threads"`；`brightlocal/review-handbook/05 "Pinterest, for example, is used by people to find ideas they particularly like"` |
| 免费工具和计算器 | SEO | `seo-link-building/03 "Free tools is another type of content."` |
| 维基百科、Wikidata | AI 搜索（实体建设） | 课程没讲：免费材料 `scratch_offload/social_geo_1214/research_more.md` 第 1 节；找课关键词：Wikidata entity knowledge graph、Wikipedia notability brand page |
| 演讲、客座文章 | 借势 | `seo-link-building/10 "how to do guest blogging the right way"`；`borrowed-attention-winning-pipeline-zero-click-environment/01 "invited on podcast speaking at events"` |
| 应用商店广告 | 不加（四家都没有 App） | `growth-strategy/25 "app store ads"` |
| 流媒体电视（联网电视广告，2026-12-15） | 展示、视频和其他平台广告 | `ppc-marketing-era-ai-hyper-charged-or-overhyped/01 "TV advertising with either Roku or Disney"` |
| 纸质黄页、华人黄页（2026-12-15） | 报纸、杂志和社区刊物（网上黄页仍归评论和目录站） | 课程只把黄页当网上目录：`sg/yt_surfside_local_seo_course_2026/00 "Yellow Pages"`；纸质黄页课程没讲：Claude 规则（待找课），找课关键词：print directory advertising ROI、ethnic yellow pages advertising |

## 汇总表

| 渠道 | 课程有适用条件吗（有 / 部分 / 没有） | 最关键的一条条件（中文） | 出处 |
|---|---|---|---|
| SEO | 有 | 几乎每家都过；只有全新、还没开张的先投广告验证报价（wait）；搜索需求进打分 | run-efficient-organic-and-paid-b2b-campaigns/09；sg/yt_surfside_local_seo_course_2026 |
| AI 搜索（GEO） | 部分 | 默认过门槛（依据偏弱）；买家会不会问 AI 进相关度打分 | sg/yt_vasco_geo_beginner_full_course |
| Google 商家资料 | 有 | 必须有当面服务，纯线上和虚拟办公室不行 | whitespark/guides/11 |
| LinkedIn | 部分 | 不设 fail：B2B 照常评，本地商家也建页面；付费放大要有约 300 访客 | whitespark/guides/05；run-efficient-organic-and-paid-b2b-campaigns/09 |
| Facebook 群 | 部分 | 群用于双向沟通；本地买家会在群里找推荐 | meta/facebook-pages-groups/02；whitespark/guides/05 |
| Facebook 主页 | 部分 | 维护不了就别开；每周互动、一小时内回评论 | whitespark/guides/05；meta/facebook-pages-groups/08 |
| YouTube | 部分 | 做买家会搜的题目（搜索型视频），每月一条配文章；回报周期没讲 | sg/yt_ahrefs_aeo_course_full_86min；sg/yt_surfside_local_seo_course_2026 |
| Instagram | 部分 | 发布节奏要能长期维持，每周至少 3 次 | meta/instagram-organic/01、03 |
| TikTok | 部分 | 先有内容定位；奖励只给个人账号 | tiktok/how-to-increase-engagement-on-tiktok/04 |
| X | 部分 | 不是流量渠道，只作可选的创始人渠道 | content-strategy-demand-generation/13 |
| Reddit 和论坛 | 部分 | 只选买家每周都在、能说出负责人的地方 | build-brand-mental-availability-zero-click-behavior/08 |
| 小红书 | 部分（平台官方说法） | 投聚光要先认证企业号（要工商资质），禁投行业不能投；"没有说中文的群体就 fail"仍待找课 | free/zcx-4249-5620、5778 |
| 微信 | 没有课（只有免费材料） | ToB 服务属深度服务型私域；客户群最多 500 人；门槛仍待找课 | free/art_woshipm-private-domain-two-modes、doc_wecom-customer-groups |
| Google 搜索广告 | 有 | 有测试预算、装得上追踪、关键词有量 | plan-validate-and-scale-your-ppc-campaigns/03、12、21 |
| Meta 广告 | 有 | 订单均值 $75 以上（B2C 电商基准）；月花费不到 $2,000 用工具自动管，不值得请人管；B2B 可宽定向靠素材筛人 | validate-scale-your-meta-ads/02、17；b2b-demand-generation-fix-your-b2b-playbook/08 |
| LinkedIn 广告 | 有 | 终身价值约 $10,000 以上最合适（低于要测，低于约 $5,000 风险大），月预算约 $5,000，撑 3–6 个月；受众 2–10 万、至少 300 人 | validate-scale-your-linkedin-ads/02、19 |
| 邮件和通讯 | 部分 | 品牌渠道；只用主动同意的名单，不买名单；销售、外联邮件归定向开发 | email-marketing-fundamentals/01、08；growth-strategy/26 |
| 评论和目录站 | 有 | 行业里有评论平台才做；及时具体地请求评论，不筛选 | b2b-demand-generation-fix-your-b2b-playbook/04；brightlocal/review-handbook/08、24 |
| 合作和转介绍 | 有 | 合作要互补不竞争；转介绍要有忠实客户、价格低 | partner-customer-marketing/05；growth-strategy/30 |
| 定向开发（ABM、外联） | 有 | 高价值少量账户（平均合同额约 5 万美元适合），有专人和第一方数据；B2C 不做，没有产品市场匹配先等 | abm-get-roi-6-weeks/01、10；sales-marketing-leadership-and-25-revenue-gap/01；abm-roi-getting-started-and-seeing-results/01 |
| 购物广告 | 部分（课程 + 平台官方说法） | 要有 Merchant Center 商品数据、能在线下单、装转化追踪；PMax 要先有足够转化 | doc_googleads-shopping-*；use-ai-max-and-pmax-b2b-without-losing-lead-quality/01 |
| 电商平台（Amazon） | 部分 | 没有站内广告很难起势，复杂度常被低估；品牌备案要商标（官方） | growth-strategy/27；free/yt_amazon-seller-university-beginner |
| 达人合作 | 部分 | 粉丝 5K–100K，先试三个月，有些品类不行 | b2b-gtm-strategy-get-10m-arr/08、09 |
| B2B 平台 | 没有 | 课程没讲 | Claude 规则（不找课） |
| 展会 | 部分 | 只说确认买家去哪些展会，没讲门槛 | build-optimized-b2b-content-funnels-ai/08 |
| 短信 | 部分 | 当高价值渠道，用于紧急通知，要双重确认；美国营销短信要事先书面同意（法规） | klaviyo/best-practices-for-adding-sms-to-your-email-strategy/01 |
| 播客 | 部分 | 听众难追踪，不能当可衡量渠道；做嘉宾选 ≥20 集、近一个半月有更新的 | abm-get-roi-6-weeks/06；seo-link-building/09 |
| 公开招标门户 | 没有 | 买家走公开招标、有资质和写标书的人手才做；潜在触达按一季对口招标数 | Claude 规则（待找课） |
| Google 本地服务广告 | 部分 | 要有当面服务、品类和国家开放；按线索付费；没预算或资质没过先等 | brightlocal/academy-syllabus-login-required/04；whitespark/local-search-ranking-factors-2026/01 |
| 展示、视频和其他平台广告 | 部分 | 月独立访客约 5,000–10,000 以上先做再营销；其他平台当扩量；没预算先等 | growing-appsumo-80m-performance-marketing/04；plan-validate-and-scale-your-ppc-campaigns/29 |
| PR 和媒体报道 | 部分 | 品牌渠道，数字 PR 被低估、AI 搜索要加码；有新闻点和受访人才做（待找课） | growth-strategy/26；content-strategy-demand-generation/04 |
| 自办活动和自建社群 | 部分 | 借不到受众时自己办；有主讲人才做，社群要先有客户（待找课） | build-brand-mental-availability-zero-click-behavior/02 |
| 联盟和佣金推荐 | 部分 | 课程归付费循环；毛利撑得起佣金、能追踪才做（待找课） | growth-strategy/25；growing-appsumo-80m-performance-marketing/02、03 |
| 直邮和传单（传统） | 没有 | 只在 B2C 评；要印刷投递预算和可追踪的回应方式 | Claude 规则（待找课） |
| 报纸、杂志和社区刊物（传统） | 没有 | 只在 B2C 评；服务区域要有买家读的纸媒（含中文报纸、华人黄页），要预算和可追踪的回应方式 | Claude 规则（待找课） |
| 广播和传统电视（传统） | 没有 | 只在 B2C 评；品牌渠道；要有买家常听常看的台和预算 | Claude 规则（待找课）；growth-strategy/26 列为品牌渠道 |
| 户外、车身、招牌和店面（传统） | 没有 | 只在 B2C 评；有门店、车辆、工地先用现有位置，广告位要预算 | Claude 规则（待找课） |
| 赞助（传统） | 没有（只提到） | 要找到买家常去的活动或团体、定了赞助费 | Claude 规则（待找课）；brand-strategy/04 列为品牌战术 |
| 商会和线下人脉（传统） | 没有（只提到） | 要有人每月固定参加、定了会费；带来背书和关系，不是直接获客 | Claude 规则（待找课） |
| 电话陌拜和上门拜访（传统） | 没有 | 要有人亲自打和上门；给个人消费者打电话先查谢绝来电名单 | Claude 规则（待找课） |
| 传统渠道的结论 | 没有 | 照常评（增长的打分、品牌的另评），结论一律"传统渠道参考"，不进推荐 | 课程没讲：业主规则（2026-12-15，只推荐数字渠道） |
