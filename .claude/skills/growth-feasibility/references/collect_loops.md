# 原第 10 步 growth-channels 并入的做法（2026-12-13）

2026-12-13 起 growth-feasibility 是链条第 10 步，原第 10 步 growth-channels 退役（依据：Fable 评审 1.1 方案 A，业主 12-13"流程得梳理一下"）。这里放 growth-channels 独有、可行性原来没有的做法：取数词怎么推、ego lite 怎么跑、失败怎么办、几种特殊渠道的口径、循环设计、假设率表。打分量表两边本来逐字相同，只留 SKILL.md 那一份。测试卡的分批和"先有机后付费"两条交第 16 步 growth-channel-ops 写测试卡时用，放在本文末节。

引语都是 growth-channels 步骤表里已过 `tools/step_check.py` 的原句，搬过来没改；改动后用 `python tools/quote_check.py` 核对。

## 1. 怎么从 profile 推取数词

- **身份词**：`customer` 里的身份和 `search_seeds.customer`。
- **问句词（主）**：规则是"客户会怎么问自己的问题"：从 VoC 的 JTBD 和 FUD（`voc_report.md`）取问句，作为自动补全种子（例：`how to get my business recommended by …`），不套平台词模板。
- **平台词**：`search_seeds.platform` 有值（客户自己操作某平台）时才用，加 `tips / manage`；写"无"就跳过。
- **品类词**：`search_seeds.category`，用于自动补全和搜索结果页；引流品入口词再加引流品的叫法（审计类 free / check / audit / checker；参观、试用类按 `lead_magnet` 推，如 tour / trial）。
- 例子（rhh）：身份词 motel owner；平台词 Booking.com；品类词 OTA management。例子（dm）：无平台词，问句词取 VoC FUD 的"怎么被 ChatGPT 推荐"类问法。
- **渠道 × 词**：
  - LinkedIn：`site:linkedin.com/in "<身份词>"`、`site:linkedin.com/posts "<身份词>" <问句词或平台词>`、`site:linkedin.com/groups <身份词>`、`site:linkedin.com/company <竞品类目词>`。
  - Facebook 群：`site:facebook.com/groups "<身份词>"`；群规加 `"no promotion" OR "no self promotion"`；服务商动作加 `<品类词>`。VoC 报告里出现过的群名单独搜。
  - YouTube：`youtube.com/results?search_query=<问句词 / 身份词 / 品类词>`，每个词取前 20 个视频。
  - SEO：`suggestqueries.google.com/complete/search?client=firefox&q=<品类词或问句词>` 的自动补全；结果页看广告位、本地包和 People Also Ask：用 `page` job 读 `https://www.google.com/search?q=<词>&gl=<国家代码>` 的整页文字（maxChars 7000），`google` job 只存自然结果的标题和摘要，看不到广告和 PAA。
  - 引流品入口词（并进 SEO 一行的证据）：同上自动补全，词 = 品类词 + 引流品叫法。
  - 公开招标（`public_tenders`）：profile 或 VoC 里出现的招标门户的公开列表页（`page` job），或 `"<品类词>" tender OR RFP <地区>` 的搜索结果；要登录才看得到标书全文的只记列表页标题。
- 每个渠道 3–5 个词就够（课程没讲：Claude 规则（待找课），找课关键词：channel research query count; audience research search queries）。参照市场取 `markets.reference`（`gl` 取国家代码）。设了 `markets.primary` 时：取数国家 = 主市场第一个代码的国家，转小写（`CA-ON` → `ca`，即 `gops_params.market_rules()` 的 `search_country`），渠道证据（社区规模、买家每周出现）只算主市场的，补充市场的版块只当原话来源、不当渠道证据（`channels` 属主市场独占，见 growth-voc 文末"研究市场规则"）；没设照旧（课程没讲：业主原话，2026-12-13 按业务类型设研究市场）。下面示例里的 `<搜索国家>` 按这条填。
- 用自动补全找词：`ppc-marketing-era-ai-hyper-charged-or-overhyped/01 "start typing it into Google itself and see what the autocomplete suggests"`（讲找广告词）；搜工具的词 AI 摘要少、流量稳（免费材料）：`free/yt_ahrefs-keyword-research-google-ai-seo/00 "this isn't a blog post, it's a free tool"`。

## 2. ego lite 怎么跑

先运行 `ego-browser skill` 读当前版本规则。整步只用一个 space；一轮跑完再开下一轮（同一 space 不并发）。复用 voc 的脚本。`<仓库根目录>` 换成当前所在仓库的绝对路径（正斜杠；worktree 里就是 worktree 的路径），不照抄别的仓库路径：

```bash
ego-browser nodejs < round-01.mjs        # 文件放 scratchpad，内容如下
```

```js
globalThis.EGO_CFG = {
  spaceId: null,                    // 第 1 轮 null；补抓轮填第 1 轮打印的 taskSpaceId
  spaceName: "growth-feasibility <biz> <MMDD>",
  outDir: "<仓库根目录>/businesses/<biz>/raw/growth-feasibility/<run_id>",
  delayMs: 6000,                    // 同站间隔；Google 搜索多，放慢
  jobs: [
    // 词全部由上节推出；下面是形状示例
    { kind: "page", id: "ac_<词>", url: "https://suggestqueries.google.com/complete/search?client=firefox&hl=en&gl=<搜索国家>&q=<词>", maxChars: 3000 },
    { kind: "page", id: "yt_<词>", url: "https://www.youtube.com/results?search_query=<词>", itemSelector: "ytd-video-renderer", maxChars: 8000 },
    // 放轮末：Google 页最容易出验证码；同词的 ddg job 在 Google 被挡时补跑
    { kind: "google", id: "li_people_<词>", q: 'site:linkedin.com/in "<身份词>"', gl: "<搜索国家>" },
    { kind: "google", id: "fb_groups_<词>", q: 'site:facebook.com/groups "<身份词>"', gl: "<搜索国家>" },
  ],
};
await import("file:///<仓库根目录>/.claude/skills/growth-voc/ego/harvest.mjs");
```

- **LinkedIn、Facebook 一律不直接打开**：浏览器里可能是业主已登录的会话，打开看到的就不是公开视图。只读 Google 搜索结果里的公开摘要（人数、成员数、发帖时间、帖子标题）；证据网址记 Google 结果里的 linkedin.com / facebook.com 原网址，并注明"（搜索摘要）"。要进群、要登录才看得到的写 owner_queue（login），不阻塞。
- YouTube 搜索页和 Google 自动补全是公开页，直接读；页面若显示已登录账号信息，只存视频条目文字，不存账号区。
- AI 搜索免登录抽查（第 14 步还没跑时给 GEO 一行打分用）：复用 `../growth-geo/ego/baseline.mjs` 的免登录平台写法，先列 5–10 个买家问题（课程：`sg/yt_udacity_geo_course_2h/00 "first create a list of five to 10 questions"`），每题 1 次（课程没讲：Claude 规则（待找课）），只记点没点名服务商、引用了哪些站；要登录的平台不问。
- 脚本每页读完跳 `about:blank`，轮末关掉标签页；碰到验证码（`blocked`）就停掉该站本轮的其余页面，记 decisions，换来源或换天再搜，不绕。
- 全部读完后单独跑一次收尾：`const task = await taskSpace(<id>); await task.finish({ keep: [] });`。不要 Stop-Process。
- raw 只存文字。以前 growth-channels 跑过的 `raw/growth-channels/<run_id>/` 照样可以当证据复用（网址能在 raw 里找到就算采证）。

## 3. 失败怎么办

- DuckDuckGo 的人机验证页（正文有"bots use DuckDuckGo too"或"complete the following challenge"）脚本目前记成 flag=ok、0 条：`ddg_*.txt` 里结果为 0 条的都打开看一眼，是验证页就按被挡处理（停 ddg、记 decisions），不当"搜不到"。
- Google 被验证码挡：停 Google；同词改 `harvest.mjs` 的 `ddg` job（`html.duckduckgo.com/html/?q=…`）跑一次，换来源不绕验证码；再不够才用上游 raw 里已有的搜索摘要；仍缺的格子依据写"没查"或"判断"，不编数字。
- 某渠道公开数据确实没有（群全私密、平台不出人数）：相关度按 VoC 和竞品动作打，潜在触达写"未取到"并按 2 分以下打，依据给"看不到"的那个公开页（证明查过）。
- 竞品在该渠道的动作看不到：用 competitor_scan.csv 的 `channels_sources`。

## 4. 几种渠道的特殊口径

- **本地服务的潜在触达**（买家都在服务区域内，B2C 本地）没有大社群时，用"服务区域内每月相关搜索次数"（单位：次/月，写明是哪些词、哪个地区、数据来源），按 B2C 档；城市人口只作背景，不当触达。第一轮没有搜索量时依据写"判断：…，待第 13、14 步复核"（课程没讲：Claude 规则（待找课），找课关键词：local service channel reach; local search volume audience size）。
- **引流品入口词**：相关度看补全和结果页里"品类词 + 引流品叫法"的证据（再加 VoC 里要引流品这类东西的原话），竞争看结果页里免费工具和同类免费审计的多少；并进 SEO 一行，不单列渠道（课程没讲：Claude 规则（待找课），找课关键词：free tool keyword research; lead magnet search demand）。
- **公开招标**：潜在触达按"一季内服务区域里对口的公开招标数"打，档位见 rubric `public_tenders` 的 signals。
- **捕获还是生成**（组合检查可顺带写，不进 csv）：买家正在搜、正在比较时出现 = 捕获（搜索、评价和对比站、落地页）；给"没在找"的人持续看内容 = 生成（LinkedIn 内容、群、视频）。服务型的免费引流品（审计、检查）算试用，不算"资料换邮箱"。依据：`b2b-demand-generation-fix-your-b2b-playbook/04 "assess the potential for demand capture"`；`b2b-demand-generation-fix-your-b2b-playbook/01 "gated content lead generation"`。

## 5. 循环设计（`05_channels/loops.md`，SKILL F08a）

- 开头引用 growth-hangouts 的 `hangout_map.md`，不重写；没有地图时才写客户去处地图（F01 三个桶：社区、内容、活动；每处记规模和"免登录能不能看到"）。
- 每个循环按四步写：新用户看到产出 → 体验 → 触发 → 行动产生新产出；写清"触发"是什么、谁是创作者和分发者、价值是什么；判断是真循环还是只是线性渠道（公司自己发的内容多数只是线性渠道）。至少写内容循环和转介绍循环；转介绍循环要等有客户、激活之后才转（激活定义取第 9 步 `retention_definitions.md`）。
- 末节写组合复盘规则（同 SKILL F12）。
- 依据：`growth-strategy/25 "A growth loop basically has four steps."`；没有触发就不是循环：同课 `"they miss that step between the result of it"`；内容循环三角色：同课 `"You have the creator"`；公司自产内容多半不成循环：同课 `"a company that's working with content, in my opinion it isn't really loop"`；转介绍要先有客户：`growth-strategy/24 "that only works once you have your initial customer base"`。

## 6. 假设率表（`04_model/assumed_rates.csv`，SKILL F09）

- 列：`rate_id, 名称, 低, 中, 高, 来源, 定值步骤`。第 10 步先建（中档值，来源写依据，定值步骤写 11）；粗算行写明引用的 rate_id；第 11 步只改值并按新值重算粗算行。
- 依据：`growth-strategy/28 "what is the expected cost of acquisition?"`；时间也算钱：`growth-strategy/29 "Time is money, too."`。

## 7. 给第 16 步写测试卡用（原 growth-channels C10、C11）

- **分批测**：同时在测的新渠道最多 2 个，下一批接在上一批第 2 个月节点之后；共用同一落地页的渠道排同一批。`growth-strategy/27 "strategically test one or two channels, then per quarter"`；具体怎么分批课程没讲：Claude 规则（待找课），找课关键词：channel test sequencing; staggered channel tests。
- **先有机、后付费**：测试只用有机内容；自然发布就表现好的帖子将来才考虑付费放大（视频看完率 ≥20% 才算表现好），自然发布没人理的不拿广告硬推（付费是硬停 money，不写金额）。`run-efficient-organic-and-paid-b2b-campaigns/09 "I'd begin with organic: it costs time, not budget."`、`"lean on paid to amplify"`；`why-your-linkedin-ads-are-invisible-and-what-actually-works-now/01 "if it does poorly there, when you just force it with ads"`；看完率 20% 线：`find-right-topics-get-higher-outbound-reply-rates/01 "the videos that organically, perform at least 20% on the view through rate"`。
