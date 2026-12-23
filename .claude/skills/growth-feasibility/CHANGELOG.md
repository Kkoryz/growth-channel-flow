# growth-feasibility 变更历史

这里只记历史；现行规则以 SKILL.md 和 rubric.yaml 为准。

- 2026-12-14：候选渠道从 28 个补到 34 个（新增 lsa、display_video_ads、pr、own_events、affiliate、offline_ads；offline_ads 只评 CL/CE），12 个现有渠道在 signals 里写明并进来的平台（Bing/Apple 地图、Microsoft 广告、Yelp/BBB/Trustpilot/行业目录、Threads/Pinterest、Quora、短信/WhatsApp、Wikidata 等）；新渠道带 `added`，旧 csv 没有这几行时 `feasibility_score.py check` 只提示不判失败。royaloak、frontop、hotel_design、aloha 已零付费补评，结论不变。查缺记录 `D:/korey_seo/scratch_offload/channels_more_1214/report.md`。
- 2026-12-16：相关度证据从三类改四类，"相似受众竞品持续在做"（竞品主表 `channel_activity` 半年以上、或广告投放半年以上）和"竞品在"分开算；两家以上持续一年以上相关度至少 7 分；竞争能力不因此加分。业主 2026-12-16。已有产出不重跑。
- 2026-12-16（第二条）：相关度可用补充市场同行样本 `peer_activity.csv`：过半持续在做算一条间接证据，档内上调 0.5–1.0，不影响竞争能力；feasibility_score.py 上游表加 peer_activity.csv。业主 2026-12-16。
