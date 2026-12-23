---
biz: <biz>
version: v1
updated: YYYY-MM-DD
changes:                 # 每次升版追加一行 "<新版本> <范围> h=<值哈希>"，范围见 CLAUDE.md 4.4 范围表（all / format / channels / brand / copy / moved），哈希用 python tools/gops_params.py hash <biz>
  - v1 all
owner_facts: <业主资料的路径或来源，可选>
---

# <biz> 业务档案（profile 模板）

新业务第 1 步 init 时复制本文件到 `businesses/<biz>/profile.md`，按业主资料填。**下游 skill 和脚本一律按 key 读**（`python tools/gops_params.py keys <biz>` 打印全部键；`python tools/gops_params.py check <biz>` 查必填键），不按节号、不按 P 编号读。P 编号只是事实表 `01_facts.csv` 的 `profile_id` 稳定引用，不表示含义；新增事实接着往后编号，不重排：`business_model` 固定 P03b（只有它带字母），自定义键从 P12 起顺编（P12、P13……，下表 P12 那行只是示例，换成第一个自定义键）。

填写规则：

- 节名固定（下面 8 节），节内顺序随意。key 表第一列必须叫 `key`，值列叫 `值`。
- `fact_status` 三档：
  - `confirmed`：业主原话确认，或公开可查的事实。可以进对外文案。
  - `provisional`：临时值（例如按竞品格式起草、等业主换成自己的）。对内当作可用的假设；**对外视同 assumption**：草稿里带 `*`，确认前不发布。
  - `assumption`：Claude 推断或缺事实时写的假设版，值里带"（假设，待业主一句话确认）"。对外同 provisional。
- 反引号里的是**逐字短语**（脚本按反引号取，一格多个用空格隔开）。没有就写"无"；有意没有的写"无（有意：<原因>）"，`gops_params check` 的"为空"提醒会把这句原样打出来，一眼看出不是漏填。
- 一行只有一个 `fact_status`。同一项里公开事实和对外规则确认程度不同时拆两行，各标各的：例 `contact_channels` 只写公开可查的联系方式（confirmed），`contact_rule` 写"对外只放几个"的规则（assumption）。
- 必填键（`gops_params.REQUIRED`）缺了，第 1 步不通过；缺事实不停，写假设版、fact_status 标 assumption。
- 改了任何值：`version` 加一，`changes[]` 追加一行写明范围（只改结构写 `format`，只改渠道写 `channels`，只改品牌名写 `brand`，只改第 8 节写 `copy`，把已在脚本或 skill 里执行的规则搬进来写 `moved`，其他写 `all`），并带上 `h=<值哈希>`。事实节和红线节算"值"：它们变了不能记 `format`。
- **无公司模式**（业主 2026-12-13："没有公司输入可以不做公司名搜索"）：业主没给真实公司名时，`brand` 的值写 `无`，或写"占位名 `<名字>`"（值里带"占位"二字），fact_status 写 assumption；没给网站时 `website` 的值写"还没有"或"无"（没有这个键也算没有）。`brand` 这样标的业务走无公司模式：不做任何品牌名、公司名搜索（第 3 步跳过品牌搜索、自家网站和品牌页、名字查重；第 14 步只测非品牌问题；其他步骤凡是拿 `brand` 或 `search_seeds.brand` 去搜的都跳过），第 2 步前提检查第六项"品牌名和网站"写"不适用"、不算缺。业主给了真实公司名后把值换成实名（升版记 `brand`），按 CLAUDE.md 4.4 补跑。判断只看这两个值，不另加键，已有 profile 的哈希不变。

## 1. 事实（只用这些，不得编造）

| key | id | 事实 | 值 | fact_status |
|---|---|---|---|---|
| brand | P01 | 对外品牌名 | `<品牌名>`（业主给了候选名但未定时 fact_status 写 assumption，growth-factsheet 走"查重名"分支；业主没给公司名时写 `无` 或"占位名 `<名字>`"，走上面的无公司模式，不查重） | confirmed |
| what | P02 | 是什么 | 一句话：什么公司、做什么 | confirmed |
| customer | P03 | 客户 | 谁买、在哪、决策人是谁 | confirmed |
| business_model | P03b | 课程四象限（growth-intake 判定） | 反引号里写代码，每个画像一个：`BL` B2B 获取线索、`BE` B2B 电商、`CL` B2C 获取线索、`CE` B2C 电商（例 `BL CL`）；分法来自 CXL PPC 课第 06–11 课。第 10 步按它决定评哪些象限专属渠道。可选键，没有时第 10 步只评通用渠道 | assumption |
| services | P04 | 服务范围 | 逐项列出 | confirmed |
| pricing_rule | P05 | 价格怎么写 | 对外允许的价格说法（原话）；分档的写"档位 × 包含项"，包含项未定时写"包含项待业主列" | confirmed |
| lead_magnet | P06 | 引流品 | 名称、免费还是收费；两版待业主选时写明两版 | confirmed |
| lead_magnet_ask | P07 | 引流品要客户给什么 | 例：公司名和网址；物业名和房源链接 | assumption |
| allowed_third_party_proof | P08 | 允许用的第三方证明 | 例：真实平台客人评论；客户书面同意公开的评价；没有写"暂无" | confirmed |
| never_say_facts | P09 | 不对外写的事实 | 例：办公室地址、临时的规模数字 | confirmed |
| contact_channels | P10 | 联系方式 | 渠道和"只放几个"的规则；值还没有就写"还没有" | confirmed |
| spokesperson | P11 | 出面人 | 姓名和身份；未定写"未定"（growth-weekly 走"出面人空缺"分支） | assumption |
| <自定义键> | P12 | … | 其余事实（交付方式、团队规模、响应时间、网站……），key 用小写英文和下划线 | confirmed |

## 2. 红线

业务专有红线，编号列出。CLAUDE.md 第 3 节的通用红线自动适用，这里只能加严。

1. 价格只写 pricing_rule 的说法……
2. ……

## 3. 市场

| key | 值 | fact_status |
|---|---|---|
| markets.countries | 国家 | confirmed |
| markets.reference | 参照市场（证据不足时用哪个市场的结论）（设了 markets.primary 后各 skill 不再读，可只写"见 markets.primary"） | confirmed |
| markets.primary | 可选。主市场：反引号里写 ISO 3166 代码，可带省或州（`CA-ON`、`US`、`CA`），多个用空格隔开，后面可跟中文说明。列多个国家时第一个是搜索和搜索量的默认国家。台账 `market` 列只记国家，省或州只另报"本地几条"。不写这一行 = 旧口径（各 skill 照旧读 countries、reference） | assumption |
| markets.supplementary | 可选。补充市场，写法同上；没有写 `无`。国家不能和主市场重叠 | assumption |
| markets.supplementary_scope | 可选。补充市场的证据能用在哪几类，只能从 `emotions`（买家情绪和顾虑）`decision_process`（决策过程：触发、比较和参观、搬不搬）`question_wording`（问法和用词）里选；有补充市场但不写 = 三类全给 | assumption |
| markets.primary_only | 可选，一般不写。只能由主市场提供的内容，默认五类：`pricing`（价格和付款方式）`terms_regulation`（术语和法规）`search_volume`（搜索量，含 Trends 热度）`competitors_listings`（竞品、目录站、商家资料）`channels`（渠道）；只能加严（可以多写，不能少写这五类），不能和 scope 重叠 | assumption |
| markets.segments | 两个分组维度，给 VoC 台账 `segment_a`、`segment_b` 列和文化校准表头用：`segment_a: <取值1> <取值2> …` `segment_b: <取值1> <取值2> …`（取值用小写英文，最后一个写 other 或 unknown） | confirmed |
| markets.decision_maker | 决策人 | confirmed |

## 4. 语言

| key | 值 |
|---|---|
| language.internal | 简体中文 |
| language.external | 英文（<市场>） |

## 5. 渠道

| key | 值 |
|---|---|
| channels.order_source | `owner`（业主定的顺序）或 `assumption`（Claude 起草）；owner 时评分只改投入强度、不改顺序 |

| 顺序 | 渠道 | type | 说明 |
|---|---|---|---|
| 1 | <渠道> | community | type 取值：`community`（人群聚集：社交平台、群、论坛）、`own_content`（自家网站和 SEO/GEO 内容）、`video`、`entry`（引流品入口）、`ads`、`tender`（公开招标门户，只在 BL 业务用） |

## 6. 角色

| key | 值 |
|---|---|
| roles.approver | 业主，只一人 |
| roles.driver | Claude |
| roles.contributors | ego lite（取数、填草稿）；其他人 |
| roles.informed | 无 |
| money.auto_approve_usd | （可选）付费接口单次自动放行额度，写业主原规则和出处，如 `2`（业主长期规则：付费先报价；单次 ≤ USD 2 可自动执行并记账）。没有这个键 = 一律不自动放行；Claude 不能自己填或调高 |
| chain.mode | （可选，一般不写）链条档位：`proposal` = 方案档（客户看了审计想聊后用：出方案前只跑第 0、1、3、4、5、10 步和第 14 步 quick，第 13 步可选；做诊断准备、业主通话、诊断纪要后跑第 2 步，客户确认诊断纪要再出第 17 步方案；第 6–9、11、12、15、16 步签约后跑；见 CLAUDE.md 1.4"方案档"）；`audit` = 审计档（见 CLAUDE.md 1.4"审计档"）；不写或写 `full` = 完整模式。写了这个键才算进 `gops_params hash`，改它按 CLAUDE.md 4.4 升版、范围记 `chain_mode` |

## 7. 搜索种子（给需要搜索的 skill 推词用）

| key | 值 |
|---|---|
| search_seeds.brand | 品牌搜索词：`"<品牌名>"` |
| search_seeds.category | 品类词：`<词1>` `<词2>` |
| search_seeds.customer | 客户自称：`<词>` |
| search_seeds.platform | 客户自己在操作的平台（只有客户拥有平台账号时填，否则写"无"） |
| search_seeds.service_words | 竞品官网服务页的网址或链接词（growth-competitors scan.mjs 用）：`<词>` |
| search_seeds.communities | VoC 社区来源（Reddit 版块、行业论坛）：`<r/版块>` `<论坛域名>` |
| search_seeds.review_sites | 评论站（看竞品客户评价）：`<域名>` |
| search_seeds.behavior_trace | 客户在公开平台留下的行为痕迹（例：酒店 = OTA 评论里的业主回复）；没有写"无" |
| voc.target_speaker | VoC 只收谁说的话（自述身份） |
| voc.not_target | VoC 不收谁（例：卖方、同行从业者、找工作的人） |
| voc.topics | 和研究问题相关的话题词 |
| competitors.known | 已知竞品 |
| competitors.min_overlap | 直接竞品至少重合几项服务（多服务公司建议 2） |
| competitors.exclude | 不算竞品的类型（工具、软件、目录站……） |

## 8. 对外写法（逐字，检查脚本读）

| key | 值 |
|---|---|
| copy.price_phrases | 对外允许出现的价格原话（英文逐字）：`<短语>`；检查脚本只放行这些金额 |
| copy.allow | 允许出现的规模数字原话（业主确认过的）：`<短语>`；没有写"无" |
| copy.scale_units | （可选）规模检查额外认的复数名词：`<名词>`；脚本自带 properties clients customers owners years reviews |
| copy.banned_names | 不得出现的旧名、别的实体名：`<名字>`（按整词匹配） |
| copy.fact_keywords | 出现就算"含事实的块"、要带 [Fxx] 的词（按词首匹配，`Canad` 能命中 Canada）：`<词>` |
| copy.banned_claims | 本业务专有的成果承诺说法（通用的 best、guarantee 等脚本自带）：`<短语>` |
| copy.closer | 固定收尾句（没有写"无"） |
| copy.closer_depends | 收尾句依赖的 profile 键（这些键不是 confirmed 时 check_weekly 提醒）：`<key>`；没有写"无" |
| copy.slogan | 口号（可选）：`<口号>` |
| copy.report_title | 引流品报告标题（样张里 `## <标题>` 之后算报告正文）：`<标题>`；引流品不是报告（例预约参观）写"无（引流品不是报告：<是什么>）"，键照样保留，check_landing 就把整份样张按报告正文查 |
| copy.pending_pairs | 待业主选的两版：`<名字>: <版本A> <版本B>`；文案里用【版本 A】【版本 B】成对写；没有写"无" |
