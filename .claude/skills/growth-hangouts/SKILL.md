---
name: growth-hangouts
description: 新行业选渠道第 2 大步：客户在哪、听谁的。读第 0 步 growth-intake 的画像和变体表（只给行业名也能跑），先让两个模型（Claude、Codex astra）扮画像回答 growth-strategy/24 的 11 个渠道问题出假设，再用 ego lite 搜公开页面取证，每条假设标印证 / 部分印证 / 仅 LLM，产出 10–20 处的去处地图，交第 10 步 growth-feasibility 列渠道和打分。零付费、不登录。触发话术："客户在哪"、"他们听谁的"、"去处地图"、"hangout map"、"growth hangouts"。
---

# growth-hangouts（客户在哪、听谁的）

## 什么时候用

- 第 0 步 growth-intake 跑完之后、第 10 步 growth-feasibility 之前。只给行业名的新行业必跑；已建档的客户可以跳过（第 4 步 growth-voc 和第 10 步 F01 的三个桶已覆盖一部分），跑了第 10 步优先读这里的地图。
- 第 0 步画像或变体改了之后（本步变旧）。

## 输入

- `intake/<slug>.md`（或 `businesses/<biz>/workflows/00_intake/intake.md`）：每个画像的要办的事、需求层受众、认知阶段、去处种子；`## 变体` 表里选为画像那几行的触发时刻和四个情境。
- 只读公开页面：ego lite 用 growth-voc 的 `ego/harvest.mjs`（reddit、google、ddg、bing、page 五种 job），或网页搜索。不登录、不付费、不加群、不发帖。

## 输出

目录：只给行业名的写仓库根目录 `hangouts/<slug>/`；已建档的写 `businesses/<biz>/workflows/00_intake/hangouts/`。四个文件，格式以 `tools/hangouts.py` 文件头为准：

| 文件 | 格式 | 一行是什么 |
|---|---|---|
| `questions.md` | 每个画像一张表：`Q | 问题 | 搜法 | LLM 问法` | 一个问题 |
| `llm_hypotheses.csv` | `hid,persona,q,model,answer,hangout,status,eids` | 一个模型在一个问题里说出的一个去处 |
| `evidence.csv` | `eid,persona,q,hangout,quote,url,speaker,kind,date` | 一条公开原话 |
| `hangout_map.md` | 开头 front matter（`skill: growth-hangouts`、`run_id`、`created`、`inputs` 记 intake@run_id，供第 10 步 inputs 记版本、判 stale）；然后一张表：`去处 | 类型 | 画像 | 触发 | 认知阶段 | 证据档 | 证据 | 规模 | 免登录可见 | 我们在不在` | 一个去处 |

取值：`status` / `证据档` = 印证 | 部分印证 | 仅LLM；`speaker` = 买家本人 | 不明 | 卖方 | 媒体；`kind` = 做过 | 习惯 | 观点 | 假设；`类型` = 社群 | 内容 | 活动（课程三个桶；可加细分，如"社群：人""内容：搜索"；2026-12-25 前建的地图还认旧的"搜索""人"两类，只出提示）；`免登录可见` = 是 | 否：<原因>。

## 步骤

| 步 | 做什么 | 课程出处 |
|---|---|---|
| H1 | **问题包**：每个画像套 11 题，写进 `questions.md`，每题写搜法（全网怎么找）和 LLM 问法（只问最近一次具体经历）。Q1 从哪第一次听说这类东西；Q2 遇到问题先去哪找办法；Q3 搜了什么词、看了哪些站；Q4 常用哪些平台、多久去一次、在上面做什么；Q5 关注哪些人或博主；Q6 在哪些社群或论坛、是问是答还是只看；Q7 看博客、播客还是视频；Q8 谁或什么影响他的决定、信不信推荐；Q9 以前用过什么办法、哪里不满意；Q10 说的和做的差在哪（核对题，不单独问 LLM）；Q11 还有哪些想不到的地方（让模型照"去哪学、去哪交流"列全，见 H2 的去处表）。搜法里带上画像的触发时刻（例："<触发> forum"、"<触发> reddit"） | `growth-strategy/24 "where they heard about us originally"`；`growth-strategy/24 "Where have they tried to look to solve that job to be done?"`；`growth-strategy/24 "what kind of searches they did, which websites they looked at"`；`growth-strategy/24 "which platforms they use regularly"`、同课 `"their actual frequency and how they use each of those platforms"`；`growth-strategy/24 "follow any specific influencers or thought leaders"`；`growth-strategy/24 "Are they also part of any communities or forums that they use?"`；`growth-strategy/24 "Is it more blogs or podcasts or videos?"`；`growth-strategy/24 "the factors that influence their decision-making"`；`growth-strategy/11 "You'll discover what alternatives users considered"`；`growth-strategy/11 "People often say one thing and do another."`；补漏题 Q11 找想不到的去处：`build-brand-mental-availability-zero-click-behavior/01 "source of where your people spend their time"`。课程没讲：Claude 规则（待找课）：题数定为 11、Q9–Q11 是在 growth-strategy/24 之外补的；"搜法"一列（把访谈题变成能搜的）和搜法里带触发时刻（触发来自第 1 步 N00b）。找课关键词：interview questions to social listening queries; channel discovery question bank |
| H2 | **LLM 出假设（两个模型各答一遍）**：① 先让模型照课程的"watering holes"提示词，给每个画像出一张去处表（行业协会、活动和展会、媒体和刊物、论坛和社群、影响者、播客和网络研讨会），只当线索，H5 再核准确性；② 再把画像整节（含触发和四个情境）当提示词，让模型以这个人的身份答 Q1–Q9、Q11，每题只讲最近一次具体经历，说出具体去处名字（版块、群、网站、节目、人、活动），也问他关注哪些账号、搜什么词。Claude（本会话或子 agent）答一遍，Codex astra（`codex exec -m gpt-6-astra`，提示词写文件）答一遍，两份互相不看。每个去处一行进 `llm_hypotheses.csv`，`model` 写 claude / astra，`status` 先写"仅LLM"。两个模型都说到的去处在 H3 排前面（只作排列参考，不算证据） | 让 AI 列去处表、再核准确性：`build-optimized-b2b-content-funnels-ai/08 "asked the AI to make a table that identifies where these people go"`、`build-optimized-b2b-content-funnels-ai/08 "Double check for accuracy and ignore the ones you already knew."`；AI 搭画像、问他关注谁、搜什么：`build-optimized-b2b-content-funnels-ai/13 "Build me a persona of a job title at an industry"`、`build-optimized-b2b-content-funnels-ai/13 "What keywords might Marcus use?"`；AI 画像只是假设：`content-strategy-demand-generation/05 "AI might as well stand for, assuming correct."`、`content-strategy-demand-generation/05 "Go check this with your customers"`；多个模型各跑一遍（课程语境是评论分析，借来出假设）：`buyer-research-and-cro-tactics-work-ai-search/01 "run it a few times, you know, in Claude, in Perplexity, in ChatGPT"`；只问过去（课程讲的是真人访谈，这里借来约束模型；模型讲的经历是编的，所以 H5 必须拿原话印证）：`growth-strategy/11 "Always anchor the conversation in the past, not hypothetical futures"`；模型回答只当假设、要拿公开数据检验：`using-ai-audience-research-and-social-listening/01 "go and check those hypotheses and test them using social scraping"`。业主定（2026-12-23）：用 LLM 扮画像 + 全网找原话，代替课程的真人访谈（`growth-strategy/24 "conduct specific user research with that target audience"`）。课程没讲：Claude 规则（待找课）：两个模型互不看、模型名和命令、csv 字段；两个模型都说到的排前面。找课关键词：multi-model synthetic persona agreement; LLM audience research triangulation |
| H3 | **列全去处**：把 H2 的去处表和画像答案、画像的去处种子、按触发时刻搜到的地方合并去重，得 10–20 处。按课程分三个桶，"类型"列写桶名：**社群**（论坛、群、协会、行业组织；中介和守门人如经纪、会计、协会负责人，课程说影响者可归社群或内容，这里放社群，写"社群：人"）；**内容**（博客、媒体刊物、YouTube、播客、短视频；买家搜索的地方如 Google、AI 搜索也归这里，写"内容：搜索"）；**活动**（展会、行业大会、线下聚会、网络研讨会）。不到 10 处就用 Q11 的搜法再搜一轮；超过 20 处只留和画像、触发最相关的 20 处，其余写在地图下面"其他线索"（不删） | 先列全：`b2b-gtm-strategy-get-10m-arr/03 "where does my ICP spend time?"`；列 10–20 处：`b2b-gtm-strategy-get-10m-arr/03 "List 10–20 places they could hang out."`；三个桶：`b2b-gtm-strategy-get-10m-arr/03 "Create three buckets: Communities, Content, Events."`（页面）；搜索算在内容里：`b2b-gtm-strategy-get-10m-arr/03 "They're searching for information on Google, ChatGPT, or other LLMs."`；影响者可归社群或内容：`b2b-gtm-strategy-get-10m-arr/03 "They could sit under content consumption or communities."`。课程没讲：Claude 规则（待找课）：桶下面的细分"社群：人""内容：搜索"；不到 10 处补搜一轮、超过 20 处只留 20 处其余进"其他线索"。找课关键词：ICP watering holes list; where buyers hang out mapping |
| H4 | **全网取证**：每个去处、每个画像至少搜一次，读原文，把相关原话逐字抄进 `evidence.csv`，写网址、说话人（买家本人 = 原话里看得出他自己在经营或买这类东西，如"我的店""我们旅馆"；看不出身份的记"不明"；卖方、媒体照记）、证据类型（做过 = 说自己在那里做过某事；习惯 = 说自己常去；观点 = 只说"有这些地方"或评价，没说自己用；假设）。要登录才能看的不绕，记"免登录可见：否：<原因>"。同站两次请求间隔照 harvest.mjs 默认 4 秒 | 先出假设再用公开抓取检验：`using-ai-audience-research-and-social-listening/01 "go and check those hypotheses and test them using social scraping"`；只抓公开的：`using-ai-audience-research-and-social-listening/01 "anything you can view without needing a password"`；原话逐字：`sales-copywriting-product-messaging/02 "collect specific messages and verbatim copy swipes in an organized way"`。课程没讲：Claude 规则（待找课）：每个去处、每个画像至少搜一次；证据表字段；说话人四类（买家本人、不明、卖方、媒体）和"买家本人"的认法；证据类型四类（做过、习惯、观点、假设）；登录墙不绕并记录；同站间隔 4 秒（工具默认和业主 2026-12-24"别连发搜索"）。找课关键词：social listening evidence coding; verbatim source credibility levels |
| H5 | **印证**：`llm_hypotheses.csv` 每行对 `evidence.csv`：印证 = 这一处有同一画像（或同一买家类型）买家本人的"做过 / 习惯"原话；部分印证 = 有人（买家观点、不明身份、卖方、媒体都行）**明说这类买家在这里或用这里**（如"很多旅馆业主在这个群里问"）；只是这个网站上有相关文章、或网址来自第 1 步画像自己的依据，不算，仍记仅LLM。证据来自别的市场（如美国论坛印证加拿大画像）照算，地图"触发"列后注"证据来自 <国家>"；`eids` 写对上的证据号。同时过 Q10：同一个人说法和做法对不上的，在证据 `kind` 里标"观点"而不是"做过"。H2 去处表里的条目也这样核一遍准确性 | 核准确性：`build-optimized-b2b-content-funnels-ai/08 "Double check for accuracy and ignore the ones you already knew."`；说的和做的不一样：`growth-strategy/11 "People often say one thing and do another."`。课程没讲：Claude 规则（待找课）：印证三档的划法；部分印证放宽到卖方、媒体的说法；只有相关文章或网址来自画像依据的不算；别的市场的证据照算（地图注明国家）；说法做法不一致降为"观点"。业主 2026-12-23 同意"模型回答只当假设、要原话印证才算证据"。找课关键词：AI synthetic persona validation; triangulate AI research with real data |
| H6 | **去处地图定稿**：`hangout_map.md` 一张表，每处一行：类型（三个桶，见 H3）、对哪个画像（写画像编号）、和哪个触发有关、主要认知阶段、证据档（取这一处在 H5 里最强的一档；模型没说、搜出来的去处直接按证据定档）、证据号（仅LLM 的写"搜过：<搜索词>"或"没搜"）、规模（成员数、帖子数、订阅数等公开数字，看不到写"看不到"）、免登录可见、我们在不在（有客户品牌时填"在 / 不在"，只给行业名时写"—"）。仅LLM 的去处也留在地图里。地图下面写三段：看不到的地方（如 LinkedIn、私密 Facebook 群）不等于没人；两个模型说法不一致的地方；提醒：地图是列全用的，不是每处都去做，落地时（第 10、16 步）挑一两处合适的，找管这处的人一对一建关系，别对着整张表群发 | 标出在不在场：`b2b-gtm-strategy-get-10m-arr/03 "Mark where you’re visible and where you’re not"`（页面）；先不排优先级：`growth-strategy/24 "we're not going to prioritize anything yet"`；别做满一张表、挑一两个人一对一：`build-brand-mental-availability-zero-click-behavior/01 "have a spreadsheet full of channels and like subreddits and forums"`、`build-brand-mental-availability-zero-click-behavior/01 "just focus on 1 or 2 people"`。课程没讲：Claude 规则（待找课）：画像、触发、认知阶段、证据档、证据、规模、免登录可见几列；证据档取最强一档；仅LLM 留在地图里；地图下面"看不到的地方""两个模型不一致"两段。找课关键词：audience channel map template; community size evaluation |
| H7 | **交接**：跑 `python .claude/skills/growth-hangouts/tools/hangouts.py <目录>` 通过。第 10 步 F01 读 `hangout_map.md`，把每处对到 rubric 的渠道行，对不上的写"其他去处"；第 0 步按 N08 回填：去处种子换成地图里印证过的去处，认知阶段按证据重估 | 回填：`plan-validate-and-scale-your-ppc-campaigns/08 "persona work is never one and done"`。课程没讲：Claude 规则（待找课）：校验脚本、F01 对 rubric 渠道行、回填哪几列（链路内部约定）。找课关键词：persona refresh cadence; channel map to channel scoring handoff |

## 通过条件（`tools/hangouts.py` 检查）

- 四个文件都在，列名对；取值在上面的范围里。
- 每个画像 Q1–Q11 在 `questions.md` 都有；每个画像在 `llm_hypotheses.csv` 里两个模型都有回答。
- 地图 10–20 行；类型以社群、内容、活动三个桶之一开头；地图里每个证据号在 `evidence.csv` 里有；证据档是"印证"的那行至少有一条 `speaker` = 买家本人。
- `evidence.csv` 每行 quote 和 url 都不空。原话逐字可核：url 能打开、quote 能在页面里找到，脚本不联网，由跑的人抽查 5 条写进 `hangout_map.md` 末尾"抽查"一段。
- 只有"印证"和"部分印证"在第 10 步打相关度时算证据，"仅LLM"只列出来、不加分（业主 2026-12-23）。

## 和其他步的关系

- 第 0 步 growth-intake：读它的画像、变体、去处种子；本步跑完回填它（N08）。
- 第 4 步 growth-voc：取数脚本、原话逐字的规矩同它；本步只找"在哪、听谁的"，不编痛点主题。
- 第 10 步 growth-feasibility：F01 读地图列候选，打相关度时只认印证和部分印证。
