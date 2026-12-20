# OpenCode Go $10 plan: monthly token equivalents

Checked 9 November 2026. Source: [OpenCode Go pricing and usage limits](https://dev.opencode.ai/docs/console/go/). Values use the Go tab, not Go Plus or Go Teams.

**Million tokens per month = model's monthly dollar allowance ÷ dollar price per million tokens.**

Each column is an alternative maximum, using the entire allowance for that token type. They are not additive allocations. Real requests mix input, output and cache charges. Model allowances are accounting denominators, not separate cash wallets to sum. Values are rounded to two decimal places; sorting uses unrounded output totals.

| Model / pricing tier | Usage allowance | Input M/month | **Output M/month ↓** | Cache read M/month |
|---|---:|---:|---:|---:|
| Muse Spark 1.2 Contributor | $60 | 600 | **300** | 30,000 |
| Muse Spark 1.3 Contributor | $60 | 600 | **300** | 30,000 |
| MiMo-V2.5 | $60 | 428.57 | **214.29** | 21,428.57 |
| MiMo-V2.6-Flash | $60 | 428.57 | **214.29** | 21,428.57 |
| DeepSeek V4.1 Flash — off-peak | $100 | 666.67 | **166.67** | 33,333.33 |
| GLM-5.3-Flash | $60 | 400 | **120** | 2,000 |
| Hy3 | $60 | 428.57 | **103.45** | 1,714.29 |
| DeepSeek V4.1 Flash — peak | $100 | 333.33 | **83.33** | 16,666.67 |
| Qwen3.8 Flash | $30 | 200 | **63.83** | 1,875 |
| LongCat-2.0 | $60 | 200 | **50** | 10,000 |
| MiniMax M3 (≤512K) | $60 | 200 | **50** | 1,000 |
| Qwen3.7 Plus (≤256K) | $60 | 150 | **37.5** | 1,500 |
| MiniMax M3.1 Flash | $20 | 133.33 | **33.33** | 1,333.33 |
| Claude Haiku 5.5 (≤100K) | $15 | 150 | **30** | 1,500 |
| GPT-6 Luna (≤272K) | $15 | 150 | **30** | 1,500 |
| MiniMax M3 (>512K) | $60 | 100 | **25** | 500 |
| Hy4 | $60 | 71.94 | **23.99** | 1,428.57 |
| GPT-6 Luna (>272K) | $15 | 75 | **20** | 750 |
| MiMo-V2.5-Pro | $15 | 34.48 | **17.24** | 4,137.93 |
| MiMo-V2.6-Pro | $15 | 34.48 | **17.24** | 4,137.93 |
| Kimi K2.7 Code | $60 | 63.16 | **15** | 315.79 |
| GLM-5.2 | $60 | 42.86 | **13.64** | 230.77 |
| GPT-5.6 Luna (≤272K) | $15 | 75 | **12.5** | 750 |
| Qwen3.7 Plus (>256K) | $60 | 50 | **12.5** | 500 |
| Hy4 preview | $30 | 35.97 | **12** | 714.29 |
| GPT-5.6 Luna (>272K) | $15 | 37.5 | **8.33** | 375 |
| DeepSeek V4 Pro — off-peak | $15 | 22.73 | **7.58** | 681.82 |
| Claude Haiku 5.5 (>100K) | $15 | 30 | **6** | 300 |
| Step 5 Preview | $15 | 15 | **5.56** | 150 |
| DeepSeek V4 Pro — peak | $15 | 11.36 | **3.79** | 340.91 |
| GLM-5.3 | $15 | 10.71 | **3.41** | 57.69 |
| Gemini 4 Argon — current 50% discount | $30 | 15 | **3** | 300 |
| Grok 4.7 (≤200K) | $15 | 7.5 | **2.5** | 30 |
| Qwen3.8 Max | $15 | 7.5 | **2.5** | 60 |
| Kimi K3.1 Pro | $15 | 7.5 | **1.5** | 75 |
| Grok 4.7 (>200K) | $15 | 3.75 | **1.25** | 15 |
| Kimi K3 | $15 | 5 | **1** | 50 |

## Free models

| Model | Input | Output | Cache read |
|---|---|---|---|
| Beam Free | Unlimited* | Unlimited* | Unlimited* |
| Crouton Alpha Free | Unlimited* | Unlimited* | Unlimited* |
| Iceman Contributor Free | Unlimited* | Unlimited* | Unlimited* |
| LongCat 2.5 Free | Unlimited* | Unlimited* | Unlimited* |

*Listed by OpenCode as free/unlimited for a limited time. Availability and service restrictions still apply; zero-price division is not a finite token allocation.

## Conditions and coverage

- Context-tier labels reproduce the website's pricing thresholds, not monthly usage thresholds. Different tiers for one model are alternatives, not additional allowances.
- DeepSeek peak: weekdays 01:00–04:00 and 06:00–10:00 UTC; otherwise off-peak.
- Gemini Argon's current 50% discount expires November 30, 2026.
- Five-hour and weekly caps are 20% and 50% of the monthly allowance.
- Cache-write charges, where applicable, consume allowance but are not a requested output column.
- Covers all 32 originally requested Go IDs plus newly documented LongCat 2.5 Free.
- Seven additional IDs appear in the [Go catalog](https://models.opencode.ai/providers/opencode-go/) without matched allowance entries in the checked Go plan table: cat-jam-free, gemini-4-argon-contributor, longcat-2.5-preview-free, minimax-m3.1-flash-free, minimax-m2.7, space-bunny, step-5-preview-free. No monthly-token entitlement is inferred for them.
- The seven non-Go comparator models in the capability report are excluded.

## Source rates for audit

Prices below are USD per million tokens. Monthly allowance is the denominator used above.

| Model / tier | Monthly allowance | Input rate | Output rate | Cache read rate |
|---|---:|---:|---:|---:|
| Muse Spark 1.2 Contributor | $60 | $0.1 | $0.2 | $0.002 |
| Muse Spark 1.3 Contributor | $60 | $0.1 | $0.2 | $0.002 |
| MiMo-V2.5 | $60 | $0.14 | $0.28 | $0.0028 |
| MiMo-V2.6-Flash | $60 | $0.14 | $0.28 | $0.0028 |
| DeepSeek V4.1 Flash — off-peak | $100 | $0.15 | $0.6 | $0.003 |
| GLM-5.3-Flash | $60 | $0.15 | $0.5 | $0.03 |
| Hy3 | $60 | $0.14 | $0.58 | $0.035 |
| DeepSeek V4.1 Flash — peak | $100 | $0.3 | $1.2 | $0.006 |
| Qwen3.8 Flash | $30 | $0.15 | $0.47 | $0.016 |
| LongCat-2.0 | $60 | $0.3 | $1.2 | $0.006 |
| MiniMax M3 (≤512K) | $60 | $0.3 | $1.2 | $0.06 |
| Qwen3.7 Plus (≤256K) | $60 | $0.4 | $1.6 | $0.04 |
| MiniMax M3.1 Flash | $20 | $0.15 | $0.6 | $0.015 |
| Claude Haiku 5.5 (≤100K) | $15 | $0.1 | $0.5 | $0.01 |
| GPT-6 Luna (≤272K) | $15 | $0.1 | $0.5 | $0.01 |
| MiniMax M3 (>512K) | $60 | $0.6 | $2.4 | $0.12 |
| Hy4 | $60 | $0.834 | $2.501 | $0.042 |
| GPT-6 Luna (>272K) | $15 | $0.2 | $0.75 | $0.02 |
| MiMo-V2.5-Pro | $15 | $0.435 | $0.87 | $0.003625 |
| MiMo-V2.6-Pro | $15 | $0.435 | $0.87 | $0.003625 |
| Kimi K2.7 Code | $60 | $0.95 | $4 | $0.19 |
| GLM-5.2 | $60 | $1.4 | $4.4 | $0.26 |
| GPT-5.6 Luna (≤272K) | $15 | $0.2 | $1.2 | $0.02 |
| Qwen3.7 Plus (>256K) | $60 | $1.2 | $4.8 | $0.12 |
| Hy4 preview | $30 | $0.834 | $2.501 | $0.042 |
| GPT-5.6 Luna (>272K) | $15 | $0.4 | $1.8 | $0.04 |
| DeepSeek V4 Pro — off-peak | $15 | $0.66 | $1.98 | $0.022 |
| Claude Haiku 5.5 (>100K) | $15 | $0.5 | $2.5 | $0.05 |
| Step 5 Preview | $15 | $1 | $2.7 | $0.1 |
| DeepSeek V4 Pro — peak | $15 | $1.32 | $3.96 | $0.044 |
| GLM-5.3 | $15 | $1.4 | $4.4 | $0.26 |
| Gemini 4 Argon — current 50% discount | $30 | $2 | $10 | $0.1 |
| Grok 4.7 (≤200K) | $15 | $2 | $6 | $0.5 |
| Qwen3.8 Max | $15 | $2 | $6 | $0.25 |
| Kimi K3.1 Pro | $15 | $2 | $10 | $0.2 |
| Grok 4.7 (>200K) | $15 | $4 | $12 | $1 |
| Kimi K3 | $15 | $3 | $15 | $0.3 |

