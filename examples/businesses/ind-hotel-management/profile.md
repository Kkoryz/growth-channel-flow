---
biz: ind-hotel-management
version: v1
updated: 2026-12-23
changes:
  - v1 all h=772933c6
owner_facts: 行业输入模式（业主 2026-12-23 只给行业名"酒店管理"），没有业主资料；事实全部是假设
---

# ind-hotel-management 业务档案（行业输入模式最小档）

行业输入模式（CLAUDE.md 1.6、growth-feasibility"输入"一节）：只写行业、市场、语言和 `business_model`，事实一律是假设，不写 `money.*`。无公司模式：`brand` 写 `无`，不做任何品牌名、公司名搜索。这是试跑档，不是客户交付。

## 1. 事实（只用这些，不得编造）

| key | id | 事实 | 值 | fact_status |
|---|---|---|---|---|
| brand | P01 | 对外品牌名 | `无`（无公司模式：业主只给了行业名） | assumption |
| what | P02 | 是什么 | 给独立酒店、汽车旅馆做线上运营托管的服务商：持续承接房价房量、OTA 资料、直订和线上口碑，不是整店管理、不卖软件（假设，待业主一句话确认） | assumption |
| customer | P03 | 客户 | 北美（以加拿大为主）的独立酒店业主或总经理、家庭自营汽车旅馆业主、缺席业主和投资者、2–5 家的小型多店经营公司；业主或经营负责人拍板（假设，待业主一句话确认；画像见 workflows/00_intake/intake.md） | assumption |
| business_model | P03b | 课程四象限（growth-intake 判定） | `BL`（11 个画像都是 B2B 获取线索，抄 intake front matter） | assumption |
| services | P04 | 服务范围 | 线上渠道和 OTA 资料维护、收益和定价、评分口碑回复、直订（官网预订）运营（假设，待业主一句话确认） | assumption |
| pricing_rule | P05 | 价格怎么写 | 无（有意：行业输入模式，价格不对外写；假设，待业主一句话确认） | assumption |
| lead_magnet | P06 | 引流品 | 免费线上经营体检（假设，待业主一句话确认） | assumption |
| lead_magnet_ask | P07 | 引流品要客户给什么 | 酒店名和 OTA 房源链接（假设，待业主一句话确认） | assumption |
| allowed_third_party_proof | P08 | 允许用的第三方证明 | 暂无（假设，待业主一句话确认） | assumption |
| never_say_facts | P09 | 不对外写的事实 | 规模、客户数、案例一律不写（假设，待业主一句话确认） | assumption |
| contact_channels | P10 | 联系方式 | 还没有 | assumption |
| spokesperson | P11 | 出面人 | 未定 | assumption |
| stage | P12 | 经营阶段 | 刚起步：已开业、还没有稳定客户群，没有广告预算、没有专人做营销（假设，待业主一句话确认；行业输入模式资源口径） | assumption |
| delivery | P13 | 交付方式 | 远程线上交付，没有门店、不上门（假设，待业主一句话确认） | assumption |
| website | P14 | 网站 | 还没有 | assumption |

## 2. 红线

1. 不编规模、年限、客户数、案例、成果（同通用红线 1，假设没确认前不进对外的事实性陈述）。
2. 价格、费用一律不对外写（pricing_rule 为无）。

## 3. 市场

| key | 值 | fact_status |
|---|---|---|
| markets.countries | 加拿大、美国（假设，待业主一句话确认） | assumption |
| markets.reference | 见 markets.primary | assumption |
| markets.primary | `CA` `US` 北美，以加拿大为主（加拿大放第一，搜索默认国家 ca；面向北美的远程服务按 growth-chain 第 1 步规则写 primary，假设，待业主一句话确认） | assumption |
| markets.supplementary | `无` | assumption |
| markets.segments | `segment_a: independent_hotel motel investor multi_property other` `segment_b: ca us other` | assumption |
| markets.decision_maker | 业主、总经理或小型集团的创始人和运营负责人（假设，待业主一句话确认） | assumption |

## 4. 语言

| key | 值 |
|---|---|
| language.internal | 简体中文 |
| language.external | 英文（北美；魁北克法语暂不覆盖，假设） |

## 5. 渠道

| key | 值 |
|---|---|
| channels.order_source | `assumption` |

| 顺序 | 渠道 | type | 说明 |
|---|---|---|---|
| 1 | 无 | community | 行业输入模式不写假设渠道表，第 10 步全部候选一视同仁地评 |

## 6. 角色

| key | 值 |
|---|---|
| roles.approver | 业主，只一人 |
| roles.driver | Claude |
| roles.contributors | WebSearch、WebFetch（只读公开页） |
| roles.informed | 无 |

## 7. 搜索种子

| key | 值 |
|---|---|
| search_seeds.brand | 无（无公司模式） |
| search_seeds.category | `hotel revenue management services` `motel management company` `OTA management for hotels` `outsourced hotel revenue management` |
| search_seeds.customer | `independent hotel owner` `motel owner` `hotel general manager` `hotel investor` |
| search_seeds.platform | `Booking.com` `Expedia` |
| search_seeds.service_words | 无 |
| search_seeds.communities | `biggerpockets.com/forums` |
| search_seeds.review_sites | 无 |
| search_seeds.behavior_trace | OTA 评论里的业主回复 |
| voc.target_speaker | 自述是酒店或汽车旅馆业主、总经理、投资者 |
| voc.not_target | 服务商、软件厂商、经纪人、找工作的人、住客 |
| voc.topics | 收益管理、OTA、交接、卖店、第三方管理 |
| competitors.known | 无 |
| competitors.min_overlap | 2 |
| competitors.exclude | 纯软件（PMS、渠道管理器）、经纪、OTA 本身 |

## 8. 对外写法

| key | 值 |
|---|---|
| copy.price_phrases | 无 |
| copy.allow | 无 |
| copy.banned_names | 无 |
| copy.fact_keywords | `Canad` |
| copy.banned_claims | 无 |
| copy.closer | 无 |
| copy.closer_depends | 无 |
| copy.report_title | 无（引流品不是报告：线上经营体检，形式待定） |
| copy.pending_pairs | 无 |
