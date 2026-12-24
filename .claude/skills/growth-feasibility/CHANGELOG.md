# growth-feasibility 变更历史

这里只记历史；现行规则以 SKILL.md 和 rubric.yaml 为准。

- 2026-12-14：候选渠道从 28 个补到 34 个（新增 lsa、display_video_ads、pr、own_events、affiliate、offline_ads；offline_ads 只评 CL/CE），12 个现有渠道在 signals 里写明并进来的平台（Bing/Apple 地图、Microsoft 广告、Yelp/BBB/Trustpilot/行业目录、Threads/Pinterest、Quora、短信/WhatsApp、Wikidata 等）；新渠道带 `added`，旧 csv 没有这几行时 `feasibility_score.py check` 只提示不判失败。royaloak、frontop、hotel_design、aloha 已零付费补评，结论不变。查缺记录 `D:/korey_seo/scratch_offload/channels_more_1214/report.md`。
- 2026-12-16：相关度证据从三类改四类，"相似受众竞品持续在做"（竞品主表 `channel_activity` 半年以上、或广告投放半年以上）和"竞品在"分开算；两家以上持续一年以上相关度至少 7 分；竞争能力不因此加分。业主 2026-12-16。已有产出不重跑。
- 2026-12-16（第二条）：相关度可用补充市场同行样本 `peer_activity.csv`：过半持续在做算一条间接证据，档内上调 0.5–1.0，不影响竞争能力；feasibility_score.py 上游表加 peer_activity.csv。业主 2026-12-16。
- 2026-12-24：按课程改（业主：和课程不一样的都按课程改；三项各 1.0–10.0、满分 30、资源单列不降档保持业主定）。① 不设打分前门槛（csv 删 `gate`、`gate_evidence`）：先打分排名，增长表名额内的入围渠道按 F09 算账，`cac_check` 写 ok / 成本太高 / 受众太小，后两种才不做（写 `trigger`）；② 品牌渠道另评（F04，csv 加 `fit`、`access`、`brand_evidence`）：不打三项分、不算账，只判买家每周在、进得去，不看规模，候选由 Claude 排主场先后，第 1 名本季做；LinkedIn、Facebook 群、微信改回品牌，报纸杂志归品牌、直邮传单归增长（这两条 Claude 规则）；③ AI 搜索先列 5–10 个问题；④ F09 合格线用获客成本和客户价值的比值，课程 1:5 只是一个品牌的例子；只算增长渠道；救的五个办法改引课程原话；⑤ F08 一进一出补"现有渠道都有效就不必出"、3–4 个是最终数；F12 去掉"维持"，补每次只加一两个新赌注、别永远否定；⑥ 一批没标的自定规则补标"Claude 规则（待找课）"。复评只做增长表。带 `gate` 列的旧表检查只提示、不重算（含 ind-hotel-management）。
