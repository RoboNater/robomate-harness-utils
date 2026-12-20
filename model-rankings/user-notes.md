# Model tier allocations 2026-11-09 @ 10:45 EST

## Tier 1 - 20

Composite Score: 20 (15 to 24.9)
Use for Alice, Tier 1 aka Small-model Bob
Models:
- OpenCode Go
  - 23.7 120 glm-5.3-flash, [max] [unclear score vs effort]
  - 22.8 33 minimax-m3.1-flash, max [unclear score vs effort]
  - 22.6 30/6 claude-haiku-5-5, high
  - 22.0 214 mimo-v2.6-flash, [none] [no variants selectable]
  - 21.6 167/83 deepseek-v4.1-flash, high
  - 20.2 30/20 gpt-6-luna, max
  - 18.8 300 muse-spark-1.3-contributor, xhigh
  - 16.7 1 kimi-k3, max
- Google
  - 19.1 gemini-3.8-flash, high
  - 17.8 gemini-3.8-flash, medium
- Codex
  - 20.2 gpt-6-luna, max
  - 15.2 gpt-5.6-luna, xhigh
- Claude
  - 22.6 claude-haiku-5.5, high
  - 18.5 claude-sonnet-5-5, medium

## Tier 2 - 30

Composite Score: 30 (25 to 37.4)
Use for Tier 2 aka Medium-model Bob
Models:
- OpenCode Go
  - 34.1 30/6 claude-haiku-5.5, max
  - 33.8 24 hy4, high [unclear score vs effort]
  - 30.6 167/83 deepseek-v4.1-flash, max [if 1017 model]
  - 29.7 30/6 claude-haiku-5.5, xhigh
  - 29.7 3.4 glm-5.3, max
  - 29.6 2.5 qwen3.8-max, xhigh [unclear score vs effort]
  - 28.3 17 mimo-v2.6-pro, [none] [no variants selectable] ??
  - 27.5 2.5/1.3 grok-4.7, xhigh
  - 26.7 2.5/1.3 grok-4.7, high
- Google
- Codex
  - 33.6 gpt-6.1-terra, medium
- Claude
  - 35.2 claude-fable-5.1, medium
  - 34.1 claude-haiku-5.5, max
  - 33.0 claude-sonnet-5.5, high
  - 29.7 claude-haiku-5.5, xhigh

## Tier 3 - 40

Composite Score: 40 (37.5 to 49.9)
Use for Tier 3 aka Strong-model Bob, Charlie
Models:
- OpenCode Go
  - 42.2 1.5 kimi-k3.1-pro, max
- Google
  - 38.3 gemini-4-argon, high
- Codex
  - 49.1 gpt-6-astra, max
  - 48.7 gpt-6-astra, xhigh
  - 47.6 gpt-6.1-terra, max
  - 46.8 gpt-6.1-sol, max
  - 45.7 gpt-6-astra, high
  - 44.7 gpt-6.1-sol, xhigh
  - 42.6 gpt-6.1-sol, high
  - 41.8 gpt-6-astra, medium
  - 40.7 gpt-6.1-terra, xhigh
  - 39.3 gpt-6.1-terra, high
  - 39.2 gpt-6.1-sol, medium
- Claude
  - 44.2 claude-sonnet-5-5, xhigh
  - 44.2 claude-opus-5-5, high
  - 43.5 claude-fable-5-1, xhigh
  - 40.9 claude-opus-5-5, medium
  - 39.8 claude-fable-5.1, max
  - 39.0 claude-fable-5.1, high


## Tier 4 - 50+

Composite Score: 50 (50+)
Use for Tier 4 aka Best Bob, Charlie
Models:
- OpenCode Go
- Google
- Codex
- Claude
  - 51.7 claude-opus-5-5, max
  - 50.5 claude-sonnet-5-5, max
  - 50.1 claude-opus-5-5, xhigh


# OpenCode Go Model Costs

Given in tokens per month of the $10 plan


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
