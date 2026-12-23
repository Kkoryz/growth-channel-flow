---
skill: growth-feasibility
run_id: 20261224-0117-growth-feasibility
created: 2026-12-24
status: approved
inputs:
  - profile.md@v1
  - workflows/00_intake/intake.md@20261223-1724-growth-intake
  - workflows/00_intake/hangouts/hangout_map.md@2026-12-23（无 run_id）
  - workflows/05_channels/channel_feasibility.csv@20261224-0117-growth-feasibility
outputs:
  - workflows/05_channels/loops.md
assumptions:
  - 经营阶段按行业输入模式默认：已有少量客户、还没有稳定的获客渠道（假设，待业主一句话确认）
  - 激活定义还没有（第 9 步没跑），转介绍循环的起点暂按"签约后第一个月线上收入或评分有可见改善"写（假设，待业主一句话确认）
owner_gate: none
citations:
  - growth-strategy/25 "A growth loop basically has four steps."
  - growth-strategy/25 "they miss that step between the result of it"
  - growth-strategy/25 "You have the creator"
  - growth-strategy/25 "a company that's working with content, in my opinion it isn't really loop"
  - growth-strategy/24 "that only works once you have your initial customer base"
  - growth-strategy/30 "It isn't relevant for every single business"
  - growth-strategy/25 "measure performance on a near-individual level"
  - growth-strategy/25 "layering them on each other"
  - growth-strategy/27 "reinvest any of that revenue back"
  - growth-strategy/27 "Loops require momentum."
  - abm-get-roi-6-weeks/02 "it's likely better to start with Pipeline or customers"
---

# 循环设计（酒店管理，行业输入模式试跑）

## 1. 客户去处地图

引用 `workflows/00_intake/hangouts/hangout_map.md`（18 处：印证 2、部分印证 7、仅LLM 9），不重写。本步用到的对应关系：

| 地图里的去处 | 证据档 | 对到哪一行 | 本步怎么用 |
|---|---|---|---|
| BiggerPockets 酒店/汽车旅馆论坛 | 印证 | reddit（Reddit 和论坛） | 相关度算直接证据；但采证看到酒店帖分散、不是每周有、说不出版主，门槛 wait |
| AAHOA | 印证 | borrowed、networking、trade_shows | 借势相关度算直接证据（E10、E11）；商会和展会是传统渠道，只作参考 |
| 省级酒店协会（BCHA、ORHMA） | 部分印证 | borrowed、networking、sponsorship | 相关度最高 6.0 的那条线只在只有部分印证时生效 |
| 酒店业主 Facebook 群 | 部分印证 | facebook_groups | 相关度 5.5（≤6.0） |
| Hospitalitynet | 部分印证 | borrowed（客座文章）、pr | PR 相关度 5.0 |
| Hotels Canada | 部分印证 | networking | 传统渠道参考 |
| CHIC 加拿大酒店投资大会 | 部分印证 | trade_shows、sponsorship | 传统渠道参考 |
| 经纪人网站和汽车旅馆经纪人 | 部分印证 | partners、affiliate | 复看后只算间接证据（E22、E23 是卖方讲店值，不是业主经经纪人找运营方） |
| Google 搜索 | 部分印证 | seo、google_ads | 相关度 6.0（部分印证 + 自动补全） |
| 其余 9 处（LinkedIn、Reddit 酒店版、微信群、HotelTechReport、软件厂商、顾问、旅游局、AHLA、移民顾问） | 仅LLM | linkedin、reviews、partners、wechat 等 | 只列出，不加分 |

## 2. 内容循环（围绕本季测试的借势、下季候选的 SEO）

1. 新用户看到产出：业主在播客、协会通讯、行业媒体客座文章里听到"独立酒店没有收益经理怎么办"这类话题（借势），或搜到对应问题页（SEO）。
2. 体验：读完或听完，点进免费线上经营体检。
3. 触发：体检报告里列出这家店在 OTA 上的具体问题；业主把报告转给合伙人、总经理或经纪人看。
4. 行动产生新产出：体检里常见的问题汇总成下一期播客话题、客座文章和问题页。
- 创作者是我们，分发者是播客主持人、协会和媒体：分发靠别人的受众，不靠用户自己再分享。按课程，公司自己写的内容多半只是线性渠道；这里的"触发"（业主把报告转给别人）没有证据，先当**线性渠道**用，等体检申请里出现"同事或合伙人转来"的来源，再算循环。
- 再投入：每季看询盘里自报来源是播客、文章还是搜索；带来签约的话题方向，把下季写稿工时的一半投回同方向。

## 3. 转介绍循环

- 适不适用：托管效果看得见（评分、OTA 排名、收入），业主之间互相打听运营方（E2 代管人是朋友推荐的，E5–E7 投资者在论坛问谁能管），价值强、好解释，适用。按默认经营阶段已有少量客户（2026-12-24 重判），门槛过了，但能推荐的人只有几位，增长表排在后面（待测清单）。
- 四步：签约客户线上收入或评分改善（激活，第 9 步没跑，暂按假设）→ 业主在协会、同乡群或经纪人那里提到 → 被提到的业主来要体检 → 签约后成为下一个能推荐的人。
- 现在怎么起步：不先搭线上推荐计划，先在本季定向开发里请已激活的现有客户各介绍一两家同行，算定向开发的熟账户（课程：第一个项目从已有客户和管道起步）；激活客户到 3–5 家后再做线上推荐计划（专属链接或推荐码、被推荐人落地页）。

## 4. 付费渠道算不算循环

Google 搜索广告（下季候选；LinkedIn 广告 2026-12-24 退回待测清单）按课程的四个条件：获客成本低到能放量（不确定，含工时获客成本估计约 $2,900，见报告粗算）、能近乎逐个衡量且客户旅程不长不复杂（不满足：B2B 托管要诊断通话、成交周期数周到数月）、有预算和自主权快速增减（不满足：刚起步没预算）、能近乎即时反应（不满足）。都当**线性渠道**用。

- 定向开发（本季测试）不是付费渠道，也不是循环：公司点名、公司发出，没有用户带来新用户的触发，按**线性渠道**用。
- 定向开发的再投入：每批 40 家跑完看回复率和哪类酒店有反应，下一批把名单往反应好的酒店类型集中；签约客户激活后请他们介绍同行，介绍来的进下一批熟账户（叠转介绍循环）。
- 能叠的循环：定向开发签的客户 → 转介绍循环；定向开发的一页快照里常见的问题 → 内容循环的话题来源。

- Google 搜索广告的再投入：第 2 个月起看每条询盘成本和签约，单客成本低于最高可接受获客成本时，每签一家把首月月费的一半加进下月预算。
- 能叠的循环：搜索广告带来的客户 → 转介绍循环；广告落地页的体检 → 内容循环的话题来源。

## 5. 组合复盘规则（F12）

每季度按"加码 / 疲软 / 白费时间 / 新想法"四个桶复盘：
- 加码：单客成本低于上限、签约在涨的渠道，预算或工时往上加；
- 疲软：有询盘但签约少，先改落地页和诊断话术，再看一季；
- 白费时间：一季没有合格询盘，停，换下季候选；
- 新想法：新冒出的去处（如酒店人—专家撮合平台）先过一遍门槛和打分，再进组合。
下季候选（Google 搜索广告、SEO）在季度复盘时决定进不进；Google 搜索广告定了测试预算可以提前。
