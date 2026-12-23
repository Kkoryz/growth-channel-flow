---
skill: growth-chain
version: 1
run_id: 20261223-1735-growth-chain
created: 2026-12-23
status: approved
inputs:
  - profile.md@v1
  - workflows/00_intake/intake.md@20261223-1724-growth-intake
outputs:
  - profile.md
  - workflows/_setup/setup.md
  - workflows/00_intake/intake.md
  - workflows/00_intake/hangouts/
  - ledger/decisions.md
  - ledger/owner_queue.md
  - ledger/runs.log
  - ledger/citations.csv
unknowns: []
assumptions:
  - profile 事实全部是行业输入模式的假设版（假设，待业主一句话确认）
owner_gate: none
citations:
  - map-measure-and-prepare-workflows-ai/05 "Every workflow starts with a trigger."
---

# 建档（行业输入模式最小档）

- 行业：酒店管理（给独立酒店、汽车旅馆做线上运营托管的服务商），市场北美、以加拿大为主，`business_model: BL`（抄 intake）。
- 第 0 步产出：`workflows/00_intake/intake.md`（复制自 `intake/hotel-management.md`，run_id 20261223-1724-growth-intake，status draft）；去处地图：`workflows/00_intake/hangouts/`（复制自 `hangouts/hotel-management/`，四个文件没有 front matter 和 run_id）。
- 第 2–9 步不跑：本档只试跑第 10 步 F01–F09。
- 台账四个齐全；`gops_params check` 缺必填键 0。
