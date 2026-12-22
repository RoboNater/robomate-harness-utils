# OpenCode Go $10 plan: monthly token equivalents

Checked 20 December 2026 (console Go tab); live Go model-list API rechecked 21 December 2026 with unchanged ids. Token rows are unchanged in the 21 December update. Source: [OpenCode Go pricing and usage limits](https://dev.opencode.ai/docs/console/go/). Values use the base Go tab (at https://opencode.ai/console/go), not Go Plus or Go Teams; the live Go model-list API is used for the three fast endpoints and for the Muse Spark removal check.

**Million tokens per month = model's monthly dollar allowance ÷ dollar price per million tokens.**

Each column is an alternative maximum, using the entire allowance for that token type. They are not additive allocations. Real requests mix input, output and cache charges. Model allowances are accounting denominators, not separate cash wallets to sum. Values are rounded to two decimal places; sorting uses unrounded output totals.

The main paid-row table is printed twice below, with Rank and Score as the left-most columns. Both columns are taken from the main table in [AgenticModels-ranking.md](AgenticModels-ranking.md): for a model with several measured configurations they are the values for its highest measured effort, so context-tier and peak/off-peak rows for one model share a rank and score, and a model with no measured configuration there (provisional only, or unranked) shows “—” in both columns. The first copy is sorted by Rank ascending, with “—” rows last; rows sharing a rank (including the “—” rows) keep the Output M/month descending order of the second copy.

| Rank | Score | Model / pricing tier | Usage allowance | Input M/month | Output M/month | Cache read M/month |
| ---: | ---: | --- | ---: | ---: | ---: | ---: |
| 41 | 42.6 | Kimi K3.1 Pro | $60 | 30 | 6 | 300 |
| 44 | 42.2 | MiniMax M4 | $15 | 18.75 | 4.84 | 300 |
| 50 | 39.4 | Muse Ember 1.1 | $60 | 857.14 | 171.43 | 30,000 |
| 53 | 38.7 | Gemini 4 Argon | $15 | 3.75 | 0.75 | 75 |
| 54 | 38.2 | DeepSeek V4.1 Flash 1214 — off-peak | $100 | 666.67 | 166.67 | 33,333.33 |
| 54 | 38.2 | DeepSeek V4.1 Flash 1214 — peak | $100 | 333.33 | 83.33 | 16,666.67 |
| 58 | 35.5 | GLM-5.4 | $15 | 10.71 | 3.41 | 57.69 |
| 60 | 34.9 | Qwen4 Max | $15 | 10 | 3.33 | 200 |
| 61 | 34.3 | Claude Haiku 5.5 (≤100K) | $15 | 150 | 30 | 1,500 |
| 61 | 34.3 | Claude Haiku 5.5 (>100K) | $15 | 30 | 6 | 300 |
| 63 | 33.9 | Hy4 | $60 | 71.94 | 23.99 | 1,428.57 |
| 68 | 32.8 | Step 5 | $60 | 60 | 22.22 | 600 |
| 71 | 29.7 | Qwen3.8 Max | $15 | 7.5 | 2.5 | 60 |
| 75 | 29.3 | GLM-5.3 | $200 | 142.86 | 45.45 | 769.23 |
| 77 | 28.6 | MiMo-V2.6-Pro | $15 | 34.48 | 17.24 | 4,137.93 |
| 79 | 27.0 | Grok 4.7 (≤200K) | $15 | 7.5 | 2.5 | 30 |
| 79 | 27.0 | Grok 4.7 (>200K) | $15 | 3.75 | 1.25 | 15 |
| 81 | 23.4 | GLM-5.3-Flash | $60 | 400 | 120 | 2,000 |
| 83 | 22.8 | MiniMax M3.1 Flash | $20 | 133.33 | 33.33 | 1,333.33 |
| 84 | 22.4 | MiMo-V2.6-Flash | $60 | 428.57 | 214.29 | 21,428.57 |
| 88 | 20.2 | GPT-6 Luna (≤272K) | $15 | 150 | 30 | 1,500 |
| 88 | 20.2 | GPT-6 Luna (>272K) | $15 | 75 | 20 | 750 |
| 89 | 18.9 | Hy4 flash | $100 | 1,428.57 | 355.87 | 33,333.33 |
| 93 | 15.9 | DeepSeek V4 Pro — off-peak | $15 | 22.73 | 7.58 | 681.82 |
| 93 | 15.9 | DeepSeek V4 Pro — peak | $15 | 11.36 | 3.79 | 340.91 |
| 95 | 15.2 | GPT-5.6 Luna (≤272K) | $15 | 75 | 12.5 | 750 |
| 95 | 15.2 | GPT-5.6 Luna (>272K) | $15 | 37.5 | 8.33 | 375 |
| 96 | 14.6 | MiniMax M3 (≤512K) | $60 | 200 | 50 | 1,000 |
| 96 | 14.6 | MiniMax M3 (>512K) | $60 | 100 | 25 | 500 |
| — | — | Qwen3.8 Flash | $30 | 200 | 63.83 | 1,875 |
| — | — | LongCat-2.5 | $60 | 200 | 50 | 10,000 |
| — | — | Qwen3.7 Plus (≤256K) | $60 | 150 | 37.5 | 1,500 |
| — | — | Qwen3.7 Plus (>256K) | $60 | 50 | 12.5 | 500 |
| — | — | Kimi K3 | $15 | 5 | 1 | 50 |

The same rows sorted by Output M/month descending:

| Rank | Score | Model / pricing tier | Usage allowance | Input M/month | **Output M/month ↓** | Cache read M/month |
| ---: | ---: | --- | ---: | ---: | ---: | ---: |
| 89 | 18.9 | Hy4 flash | $100 | 1,428.57 | **355.87** | 33,333.33 |
| 84 | 22.4 | MiMo-V2.6-Flash | $60 | 428.57 | **214.29** | 21,428.57 |
| 50 | 39.4 | Muse Ember 1.1 | $60 | 857.14 | **171.43** | 30,000 |
| 54 | 38.2 | DeepSeek V4.1 Flash 1214 — off-peak | $100 | 666.67 | **166.67** | 33,333.33 |
| 81 | 23.4 | GLM-5.3-Flash | $60 | 400 | **120** | 2,000 |
| 54 | 38.2 | DeepSeek V4.1 Flash 1214 — peak | $100 | 333.33 | **83.33** | 16,666.67 |
| — | — | Qwen3.8 Flash | $30 | 200 | **63.83** | 1,875 |
| — | — | LongCat-2.5 | $60 | 200 | **50** | 10,000 |
| 96 | 14.6 | MiniMax M3 (≤512K) | $60 | 200 | **50** | 1,000 |
| 75 | 29.3 | GLM-5.3 | $200 | 142.86 | **45.45** | 769.23 |
| — | — | Qwen3.7 Plus (≤256K) | $60 | 150 | **37.5** | 1,500 |
| 83 | 22.8 | MiniMax M3.1 Flash | $20 | 133.33 | **33.33** | 1,333.33 |
| 61 | 34.3 | Claude Haiku 5.5 (≤100K) | $15 | 150 | **30** | 1,500 |
| 88 | 20.2 | GPT-6 Luna (≤272K) | $15 | 150 | **30** | 1,500 |
| 96 | 14.6 | MiniMax M3 (>512K) | $60 | 100 | **25** | 500 |
| 63 | 33.9 | Hy4 | $60 | 71.94 | **23.99** | 1,428.57 |
| 68 | 32.8 | Step 5 | $60 | 60 | **22.22** | 600 |
| 88 | 20.2 | GPT-6 Luna (>272K) | $15 | 75 | **20** | 750 |
| 77 | 28.6 | MiMo-V2.6-Pro | $15 | 34.48 | **17.24** | 4,137.93 |
| 95 | 15.2 | GPT-5.6 Luna (≤272K) | $15 | 75 | **12.5** | 750 |
| — | — | Qwen3.7 Plus (>256K) | $60 | 50 | **12.5** | 500 |
| 95 | 15.2 | GPT-5.6 Luna (>272K) | $15 | 37.5 | **8.33** | 375 |
| 93 | 15.9 | DeepSeek V4 Pro — off-peak | $15 | 22.73 | **7.58** | 681.82 |
| 61 | 34.3 | Claude Haiku 5.5 (>100K) | $15 | 30 | **6** | 300 |
| 41 | 42.6 | Kimi K3.1 Pro | $60 | 30 | **6** | 300 |
| 44 | 42.2 | MiniMax M4 | $15 | 18.75 | **4.84** | 300 |
| 93 | 15.9 | DeepSeek V4 Pro — peak | $15 | 11.36 | **3.79** | 340.91 |
| 58 | 35.5 | GLM-5.4 | $15 | 10.71 | **3.41** | 57.69 |
| 60 | 34.9 | Qwen4 Max | $15 | 10 | **3.33** | 200 |
| 79 | 27.0 | Grok 4.7 (≤200K) | $15 | 7.5 | **2.5** | 30 |
| 71 | 29.7 | Qwen3.8 Max | $15 | 7.5 | **2.5** | 60 |
| 79 | 27.0 | Grok 4.7 (>200K) | $15 | 3.75 | **1.25** | 15 |
| — | — | Kimi K3 | $15 | 5 | **1** | 50 |
| 53 | 38.7 | Gemini 4 Argon | $15 | 3.75 | **0.75** | 75 |

## Upstream-removed console-only entries (not usable)

Meta's [Muse Spark page](https://dev.meta.ai/docs/muse-spark) states that `muse-spark-1.3-contributor` and `muse-spark-1.2-contributor` were removed from Model API and Muse Code pay-as-you-go on **2026-12-16**, and requests to them fail. The live Go model list ([https://opencode.ai/inference/go/v1/models](https://opencode.ai/inference/go/v1/models), 40 entries checked 2026-12-20) omits both IDs, although the console Go tab still displays these two rows with $60 allowances. They are excluded from the main table above and listed here only for reconciliation:

| Model / pricing tier | Console allowance | Input rate | Output rate | Cache read rate | Input M/month | Output M/month | Cache read M/month |
|---|---:|---:|---:|---:|---:|---:|---:|
| Muse Spark 1.2 Contributor | $60 | $0.1 | $0.2 | $0.002 | 600 | 300 | 30,000 |
| Muse Spark 1.3 Contributor | $60 | $0.1 | $0.2 | $0.002 | 600 | 300 | 30,000 |

## Fast endpoints in live model-list API (absent from console Go tab)

The same 2026-12-20 [live Go model-list API](https://opencode.ai/inference/go/v1/models) exposes three fast endpoints that do not appear in the console Go usage table. Each carries `go.monthly_usage.go = 20` in that API and is quantified separately here (the DeepSeek fast endpoint also has the weekday peak multiplier). These rows are not included in the base-tab table above.

| Model / pricing tier | Go allowance | Input rate | Output rate | Cache read rate | Input M/month | Output M/month | Cache read M/month |
|---|---:|---:|---:|---:|---:|---:|---:|
| DeepSeek V4.1 Flash 1214 Fast — off-peak | $20 | $0.3 | $1.2 | $0.006 | 66.67 | 16.67 | 3,333.33 |
| DeepSeek V4.1 Flash 1214 Fast — peak | $20 | $0.6 | $2.4 | $0.012 | 33.33 | 8.33 | 1,666.67 |
| GLM-5.3 Fast | $20 | $2.8 | $8.8 | $0.52 | 7.14 | 2.27 | 38.46 |
| Kimi K3.1 Pro Fast | $20 | $4 | $20 | $0.4 | 5 | 1 | 50 |

## Free models

| Model | Input | Output | Cache read |
|---|---|---|---|
| Beam Contributor | Unlimited* | Unlimited* | Unlimited* |
| Iceman Contributor Free | Unlimited* | Unlimited* | Unlimited* |
| SubQ Savant 1.4 Free | Unlimited* | Unlimited* | Unlimited* |

*Listed by OpenCode as free/unlimited (the Go table shows ∞; some are limited-time offers and region-restricted). Availability and service restrictions still apply; zero-price division is not a finite token allocation.

## Conditions and coverage

- Context-tier labels reproduce the website's pricing thresholds, not monthly usage thresholds. Different tiers for one model are alternatives, not additional allowances.
- DeepSeek peak applies on weekdays 01:00–04:00 and 06:00–10:00 UTC; otherwise off-peak. This applies to DeepSeek V4.1 Flash 1214, DeepSeek V4 Pro and the DeepSeek V4.1 Flash 1214 Fast endpoint.
- Step 5 currently shows a limited-time higher usage limit of $60 on Go (Go Plus $180); the checked page also carries a limited-time promotion banner for Step 5.
- GLM-5.3's checked Go monthly limit is $200 (Go Plus $400).
- Gemini 4 Argon's earlier 50% discount expired on 30 November 2026; the table now uses its list rate of $4 input / $20 output per million tokens (cache read $0.2).
- Five-hour and weekly caps are 20% and 50% of the monthly allowance.
- Cache-write charges, where applicable, consume allowance but are not a requested output column; for example, Qwen4 Max lists cache-write rates for 5m and 1h caches.
- Covers the 31 console Go-tab models as 29 serviceable listings (26 paid models in 34 paid rows after splitting context and peak tiers, plus three free listings: Beam Contributor, Iceman Contributor Free and SubQ Savant 1.4 Free) plus the two upstream-removed console-only Muse Spark Contributor entries listed separately. The live model-list API also contains decision and embedding endpoints not covered by this text-token report.
- Three fast text endpoints appear in the live Go model-list API but not in the console Go tab; they carry a $20 Go allowance in the API and are quantified separately above. Deprecated catalog entries are not quantified.
- The seven non-Go comparator models in the capability report are excluded.

## Source rates for audit

Prices below are USD per million tokens. Monthly allowance is the denominator used above. Rates for the upstream-removed console-only rows and the fast endpoints appear in their separate tables above.

| Model / tier | Monthly allowance | Input rate | Output rate | Cache read rate |
|---|---:|---:|---:|---:|
| Hy4 flash | $100 | $0.07 | $0.281 | $0.003 |
| MiMo-V2.6-Flash | $60 | $0.14 | $0.28 | $0.0028 |
| Muse Ember 1.1 | $60 | $0.07 | $0.35 | $0.002 |
| DeepSeek V4.1 Flash 1214 — off-peak | $100 | $0.15 | $0.6 | $0.003 |
| GLM-5.3-Flash | $60 | $0.15 | $0.5 | $0.03 |
| DeepSeek V4.1 Flash 1214 — peak | $100 | $0.3 | $1.2 | $0.006 |
| Qwen3.8 Flash | $30 | $0.15 | $0.47 | $0.016 |
| LongCat-2.5 | $60 | $0.3 | $1.2 | $0.006 |
| MiniMax M3 (≤512K) | $60 | $0.3 | $1.2 | $0.06 |
| GLM-5.3 | $200 | $1.4 | $4.4 | $0.26 |
| Qwen3.7 Plus (≤256K) | $60 | $0.4 | $1.6 | $0.04 |
| MiniMax M3.1 Flash | $20 | $0.15 | $0.6 | $0.015 |
| Claude Haiku 5.5 (≤100K) | $15 | $0.1 | $0.5 | $0.01 |
| GPT-6 Luna (≤272K) | $15 | $0.1 | $0.5 | $0.01 |
| MiniMax M3 (>512K) | $60 | $0.6 | $2.4 | $0.12 |
| Hy4 | $60 | $0.834 | $2.501 | $0.042 |
| Step 5 | $60 | $1 | $2.7 | $0.1 |
| GPT-6 Luna (>272K) | $15 | $0.2 | $0.75 | $0.02 |
| MiMo-V2.6-Pro | $15 | $0.435 | $0.87 | $0.003625 |
| GPT-5.6 Luna (≤272K) | $15 | $0.2 | $1.2 | $0.02 |
| Qwen3.7 Plus (>256K) | $60 | $1.2 | $4.8 | $0.12 |
| GPT-5.6 Luna (>272K) | $15 | $0.4 | $1.8 | $0.04 |
| DeepSeek V4 Pro — off-peak | $15 | $0.66 | $1.98 | $0.022 |
| Claude Haiku 5.5 (>100K) | $15 | $0.5 | $2.5 | $0.05 |
| Kimi K3.1 Pro | $60 | $2 | $10 | $0.2 |
| MiniMax M4 | $15 | $0.8 | $3.1 | $0.05 |
| DeepSeek V4 Pro — peak | $15 | $1.32 | $3.96 | $0.044 |
| GLM-5.4 | $15 | $1.4 | $4.4 | $0.26 |
| Qwen4 Max | $15 | $1.5 | $4.5 | $0.075 |
| Grok 4.7 (≤200K) | $15 | $2 | $6 | $0.5 |
| Qwen3.8 Max | $15 | $2 | $6 | $0.25 |
| Grok 4.7 (>200K) | $15 | $4 | $12 | $1 |
| Kimi K3 | $15 | $3 | $15 | $0.3 |
| Gemini 4 Argon | $15 | $4 | $20 | $0.2 |
