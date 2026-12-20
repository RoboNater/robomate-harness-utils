# Agentic Models agentic-coding evidence audit

Updated: 9 November 2026 (America/New_York). Original evidence snapshot: 8 November. Scope: the original 32 OpenCode Go IDs plus seven requested comparator models (26 additional effort configurations). Public-source research only; no paid model calls or local coding trials were performed.

## What the evidence supports

Claude Opus 5.5 Max (Default Fallback) leads the expanded composite at 51.7, followed by Sonnet 5.5 Max at 50.5 and Opus XHigh at 50.1. Opus Max has the highest collected FC2 result (46.4); Kimi K3.1 Pro retains the highest collected TB4 result (67.2). Among the original Go list, Kimi leads the composite and Haiku Max leads FC2. These point ranks depend on task weighting and do not establish statistical superiority.

All 32 original IDs are present in the [OpenCode model catalog](https://models.opencode.ai/providers/opencode-go/). Catalog presence establishes listing, not account entitlement, endpoint quality, or supported named variants. [OpenCode's model documentation](https://opencode.ai/docs/models) says variants come from current catalog metadata and unknown variants fail. I did not authenticate to the user's live catalog, so no row below claims end-to-end verification that OpenCode Go forwards a particular effort correctly.

The expanded audit yields 50 configurations with both selected coding measurements, 12 with only a usable terminal measurement (including two standard-model proxies), and four model IDs without a defensible composite. Supported but unmeasured settings remain unscored. The seven added models are comparators: none appears in the checked public Go catalog. Their native API effort support is documented, but Go availability and forwarding are not established. No opencode-go/ IDs are invented for them.

## Scoring and uncertainty

Let T be Artificial Analysis Terminal-Bench 4.0 and F be Artificial Analysis FrontierCode 2.0, both expressed on their published 0–100 scales. Define the analyst-selected score C = 0.40 T + 0.60 F. This emphasizes repository changes while retaining terminal execution. C is an index, not an observed benchmark, a universal capability percentage, or a probability of solving your task. Different task priorities change the ranking.

[TB4 methodology](https://artificialanalysis.ai/evaluations/terminalbench-4-0): 66 tasks, mini-swe-agent, three repeats per task, pass@1 averaged across repeats. [FC2 methodology](https://artificialanalysis.ai/evaluations/frontiercode-2-0): 132 private repository tasks, Stirrup harness, three repeats, rubric grading with blocking checks and a GPT-6 Luna medium judge. FC2's published score is not simply a binary resolution percentage. Publicly reported results do not make its private task set public.

The direct-result range below varies the FC weight from 40% to 80%. It is preference sensitivity, NOT a statistical confidence interval. Task-level outcomes were unavailable, so I do not manufacture confidence intervals from aggregate percentages or treat repeated trials as independent tasks. Close point-score ranks are not statistically established.

Cross-benchmark estimates use the overlap fit below and have approximate 90% regression prediction intervals. They exclude endpoint, snapshot, benchmark-selection and transport uncertainty. Both standard Muse-to-Contributor mappings and unpinned DeepSeek/Qwen snapshots have additional uncertainty. Rounded source inputs (e.g. 0%, 1%, 3%, 25%, 33%) retain the source's limited precision; 0 is not proof of zero general coding ability.

## Ranked measured configurations

Rank is within the 50 measured configurations, including 26 added comparator configurations. Original model suffixes retain the opencode-go/ prefix; † marks an added comparator with no verified Go listing. R means the reported reasoning setting without an established named effort mapping. Sonnet, Opus and Fable comparator rows preserve AA's Default Fallback evaluation label.

| Rank | Model ID suffix / comparator† | Effort / evaluated identity | T: TB4 | F: FC2 | C | Weight-sensitivity range |
|---:|---|---|---:|---:|---:|---:|
| 1 | claude-opus-5-5† | Max (Default Fallback) | 59.6 | [46.4](https://artificialanalysis.ai/models/releases/comparisons/claude-opus-5-5-vs-claude-fable-5-1) | 51.7 | 49.0–54.3 |
| 2 | claude-sonnet-5-5† | Max (Default Fallback) | 63.6 | [41.7](https://artificialanalysis.ai/models/releases/comparisons/claude-sonnet-5-5-vs-gpt-6-1-terra) | 50.5 | 46.1–54.8 |
| 3 | claude-opus-5-5† | XHigh (Default Fallback) | 59.6 | [43.8](https://artificialanalysis.ai/models/releases/comparisons/claude-opus-5-5-vs-claude-fable-5-1) | 50.1 | 47.0–53.3 |
| 4 | gpt-6-astra† | Max | 59.1 | [42.4](https://artificialanalysis.ai/models/releases/comparisons/gpt-6-1-sol-vs-gpt-6-astra) | 49.1 | 45.7–52.4 |
| 5 | gpt-6-astra† | XHigh | 59.6 | [41.4](https://artificialanalysis.ai/models/releases/comparisons/gpt-6-1-sol-vs-gpt-6-astra) | 48.7 | 45.0–52.3 |
| 6 | gpt-6.1-terra† | Max | 55.6 | [42.3](https://artificialanalysis.ai/models/releases/comparisons/gpt-6-1-terra-vs-deepseek-v4-1-flash-1017) | 47.6 | 45.0–50.3 |
| 7 | gpt-6.1-sol† | Max | 56.1 | [40.6](https://artificialanalysis.ai/models/releases/comparisons/gpt-6-1-sol-vs-gpt-6-astra) | 46.8 | 43.7–49.9 |
| 8 | gpt-6-astra† | High | 54.0 | [40.1](https://artificialanalysis.ai/models/releases/comparisons/gpt-6-1-sol-vs-gpt-6-astra) | 45.7 | 42.9–48.4 |
| 9 | gpt-6.1-sol† | XHigh | 54.0 | [38.5](https://artificialanalysis.ai/models/releases/comparisons/gpt-6-1-sol-vs-gpt-6-astra) | 44.7 | 41.6–47.8 |
| 10 | claude-sonnet-5-5† | XHigh (Default Fallback) | 57.1 | [35.6](https://artificialanalysis.ai/models/releases/comparisons/claude-sonnet-5-5-vs-gpt-6-1-terra) | 44.2 | 39.9–48.5 |
| 11 | claude-opus-5-5† | High (Default Fallback) | 56.6 | [35.9](https://artificialanalysis.ai/models/releases/comparisons/claude-opus-5-5-vs-claude-fable-5-1) | 44.2 | 40.0–48.3 |
| 12 | claude-fable-5-1† | XHigh (Default Fallback) | 55.1 | [35.7](https://artificialanalysis.ai/models/releases/comparisons/claude-opus-5-5-vs-claude-fable-5-1) | 43.5 | 39.6–47.3 |
| 13 | gpt-6.1-sol† | High | 51.5 | [36.7](https://artificialanalysis.ai/models/releases/comparisons/gpt-6-1-sol-vs-gpt-6-astra) | 42.6 | 39.7–45.6 |
| 14 | kimi-k3.1-pro | Reported reasoning (Max mapping provisional) | 67.2 | [25.5](https://artificialanalysis.ai/models/comparisons/kimi-k3-1-pro-vs-mimo-v2-6-pro) | 42.2 | 33.8–50.5 |
| 15 | gpt-6-astra† | Medium | 49.5 | [36.6](https://artificialanalysis.ai/models/releases/comparisons/gpt-6-1-sol-vs-gpt-6-astra) | 41.8 | 39.2–44.3 |
| 16 | claude-opus-5-5† | Medium (Default Fallback) | 52.5 | [33.1](https://artificialanalysis.ai/models/releases/comparisons/claude-opus-5-5-vs-claude-fable-5-1) | 40.9 | 37.0–44.7 |
| 17 | gpt-6.1-terra† | XHigh | 46.5 | [36.9](https://artificialanalysis.ai/models/releases/comparisons/gpt-6-1-terra-vs-deepseek-v4-1-flash-1017) | 40.7 | 38.8–42.7 |
| 18 | claude-fable-5-1† | Max (Default Fallback) | 52.0 | [31.6](https://artificialanalysis.ai/models/releases/comparisons/claude-opus-5-5-vs-claude-fable-5-1) | 39.8 | 35.7–43.8 |
| 19 | gpt-6.1-terra† | High | 41.9 | [37.5](https://artificialanalysis.ai/models/releases/comparisons/gpt-6-1-terra-vs-deepseek-v4-1-flash-1017) | 39.3 | 38.4–40.1 |
| 20 | gpt-6.1-sol† | Medium | 48.0 | [33.4](https://artificialanalysis.ai/models/releases/comparisons/gpt-6-1-sol-vs-gpt-6-astra) | 39.2 | 36.3–42.2 |
| 21 | claude-fable-5-1† | High (Default Fallback) | 52.0 | [30.3](https://artificialanalysis.ai/models/releases/comparisons/claude-opus-5-5-vs-claude-fable-5-1) | 39.0 | 34.6–43.3 |
| 22 | gemini-4-argon | High | 57.1 | [25.7](https://artificialanalysis.ai/models/comparisons/gemini-4-argon-vs-qwen3-8-max) | 38.3 | 32.0–44.5 |
| 22+ | qwen4-max† | ? | 48.5 | 26.5 | 35.3 | ? |
| 23 | claude-fable-5-1  | Medium (Default Fallback) | 44.9 | [28.8](https://artificialanalysis.ai/models/releases/comparisons/claude-opus-5-5-vs-claude-fable-5-1) | 35.2 | 32.0–38.5 |
| 24 | claude-haiku-5-5 | Max | 32.8 | [34.9](https://artificialanalysis.ai/models/comparisons/tencent-hy4-vs-claude-haiku-5-5) | 34.1 | 33.6–34.5 |
| 25 | hy4 | Reported reasoning | 37.4 | [31.4](https://artificialanalysis.ai/models/comparisons/tencent-hy4-vs-claude-haiku-5-5) | 33.8 | 32.6–35.0 |
| 26 | gpt-6.1-terra† | Medium | 32.3 | [34.5](https://artificialanalysis.ai/models/releases/comparisons/gpt-6-1-terra-vs-deepseek-v4-1-flash-1017) | 33.6 | 33.2–34.1 |
| 27 | claude-sonnet-5-5† | High (Default Fallback) | 43.9 | [25.7](https://artificialanalysis.ai/models/releases/comparisons/claude-sonnet-5-5-vs-gpt-6-1-terra) | 33.0 | 29.3–36.6 |
| 28 | deepseek-v4.1-flash | Max [1017] | 33.8 | [28.5](https://artificialanalysis.ai/models/comparisons/deepseek-v4-1-flash-1017-vs-deepseek-v4-pro) | 30.6 | 29.6–31.7 |
| 29 | glm-5.3 | Max | 41.9 | [21.6](https://artificialanalysis.ai/models/comparisons/minimax-m3-1-flash-vs-glm-5-3) | 29.7 | 25.7–33.8 |
| 30 | claude-haiku-5-5 | XHigh | 29.3 | [29.9](https://artificialanalysis.ai/models/comparisons/claude-haiku-5-5-xhigh-vs-gpt-5-6-terra) | 29.7 | 29.5–29.8 |
| 31 | qwen3.8-max | Reported reasoning [0902] | 38.9 | [23.4](https://artificialanalysis.ai/models/comparisons/gemini-4-argon-vs-qwen3-8-max) | 29.6 | 26.5–32.7 |
| 32 | mimo-v2.6-pro | Reported reasoning | 34.8 | [24.0](https://artificialanalysis.ai/models/comparisons/kimi-k3-1-pro-vs-mimo-v2-6-pro) | 28.3 | 26.2–30.5 |
| 33 | grok-4.7 | XHigh | 25.8 | [28.7](https://artificialanalysis.ai/models/comparisons/tencent-hy4-vs-grok-4-7) | 27.5 | 27.0–28.1 |
| 34 | grok-4.7 | High | 25.0 | [27.8](https://artificialanalysis.ai/models/comparisons/grok-4-7-high-vs-mimo-v2-6-flash) | 26.7 | 26.1–27.2 |
| 35 | glm-5.3-flash | Reported reasoning | 32.8 | [17.6](https://artificialanalysis.ai/models/comparisons/minimax-m3-1-flash-vs-glm-5-3-flash) | 23.7 | 20.6–26.7 |
| 36 | minimax-m3.1-flash | Reported reasoning | 25.8 | [20.8](https://artificialanalysis.ai/models/comparisons/minimax-m3-1-flash-vs-glm-5-3-flash) | 22.8 | 21.8–23.8 |
| 37 | claude-haiku-5-5 | High | 21.7 | [23.2](https://artificialanalysis.ai/models/comparisons/claude-haiku-5-5-high-vs-claude-haiku-5-5-medium) | 22.6 | 22.3–22.9 |
| 38 | mimo-v2.6-flash | Reported reasoning | 22.7 | [21.6](https://artificialanalysis.ai/models/comparisons/mimo-v2-6-flash-vs-kimi-k3) | 22.0 | 21.8–22.3 |
| 39 | deepseek-v4.1-flash | High [1017] | 28.8 | [16.8](https://artificialanalysis.ai/models/releases/comparisons/gpt-6-1-terra-vs-deepseek-v4-1-flash-1017) | 21.6 | 19.2–24.0 |
| 40 | step-5-preview | Reported reasoning | 33.0 | [12.0](https://artificialanalysis.ai/models/comparisons/reflection-beam-vs-step-5) | 20.4 | 16.2–24.6 |
| 41 | gpt-6-luna | Max | 12.6 | [25.2](https://artificialanalysis.ai/models/releases/comparisons/gpt-6-luna-vs-glm-5-3) | 20.2 | 17.6–22.7 |
| 42 | gemini-3.8-flash† | High | 19.7 | [18.7](https://artificialanalysis.ai/models/comparisons/gemini-3-8-flash-vs-gemini-3-8-flash-medium) | 19.1 | 18.9–19.3 |
| 43 | claude-sonnet-5-5† | Medium (Default Fallback) | 29.8 | [11.0](https://artificialanalysis.ai/models/releases/comparisons/claude-sonnet-5-5-vs-gpt-6-1-terra) | 18.5 | 14.8–22.3 |
| 44 | gemini-3.8-flash† | Medium | 19.7 | [16.5](https://artificialanalysis.ai/models/comparisons/gemini-3-8-flash-vs-gemini-3-8-flash-medium) | 17.8 | 17.1–18.4 |
| 45 | deepseek-v4-pro | Max [0813] | 14.1 | [17.1](https://artificialanalysis.ai/models/comparisons/deepseek-v4-1-flash-1017-vs-deepseek-v4-pro) | 15.9 | 15.3–16.5 |
| 46 | gpt-5.6-luna | Max | 11.6 | [17.6](https://artificialanalysis.ai/models/comparisons/gpt-6-luna-high-vs-gpt-5-6-luna) | 15.2 | 14.0–16.4 |
| 47 | gpt-6-luna | XHigh | 8.1 | [18.4](https://artificialanalysis.ai/models/releases/comparisons/gpt-6-luna-vs-glm-5-3) | 14.3 | 12.2–16.3 |
| 48 | minimax-m3 | Reported reasoning | 2.0 | [22.0](https://artificialanalysis.ai/models/comparisons/claude-haiku-5-5-xhigh-vs-minimax-m3) | 14.0 | 10.0–18.0 |
| 49 | gpt-6-luna | High | 4.5 | [18.6](https://artificialanalysis.ai/models/releases/comparisons/gpt-6-luna-vs-glm-5-3) | 13.0 | 10.1–15.8 |
| 50 | beam-free | Reported reasoning | 3.0 | [5.5](https://artificialanalysis.ai/models/comparisons/reflection-beam-vs-step-5) | 4.5 | 4.0–5.0 |

## Cross-benchmark equivalency: fitted, checked, and limited

The original 19-model calibration is frozen for this update so the twelve provisional estimates remain comparable with the original report. All 26 added configurations have direct measurements and need no imputation; they are not used to refit this exploratory bridge.

I fitted ordinary least squares F = a + bT on one collected high-end configuration per model, 19 pairs in total, including standard Muse Spark 1.3 Max as an external calibration reference. It is not an eligible Contributor result. Selecting one setting per model avoids treating several effort settings as independent model evidence; related models within a family still correlate.

- F-hat = 17.242 + 0.1759 × T.
- In-sample R² = 0.187; residual SD = 6.25 FC points.
- Leave-one-model-out prediction RMSE = 6.65 FC points. This is not leave-one-family-out validation.
- Prediction half-width = 1.74 × residual SD × sqrt(1 + 1/19 + (T − 29.5053)²/4957.9295), using the approximate 90% t critical value for 17 degrees of freedom.
- The weak R² means this is only a rough gap-filling estimate. It cannot establish close ranks or provide a reliable conversion for a new benchmark version.

For example, T=33 predicts F≈23.0, but Step's observed F is 12.0 and Haiku Max's F is 34.9 at T=32.8. That dispersion is why an apparently neat “old benchmark score → new benchmark score” conversion can mislead. Where F is observed, the observed value always replaces its regression prediction.

| Calibration model/configuration | T | F |
|---|---:|---:|
| beam-free · Reported reasoning | 3.0 | 5.5 |
| claude-haiku-5-5 · Max | 32.8 | 34.9 |
| deepseek-v4-pro · Max [0813] | 14.1 | 17.1 |
| deepseek-v4.1-flash · Max [1017] | 33.8 | 28.5 |
| glm-5.3 · Max | 41.9 | 21.6 |
| glm-5.3-flash · Reported reasoning | 32.8 | 17.6 |
| gpt-5.6-luna · Max | 11.6 | 17.6 |
| gpt-6-luna · Max | 12.6 | 25.2 |
| hy4 · Reported reasoning | 37.4 | 31.4 |
| kimi-k3.1-pro · Reported reasoning (Max mapping provisional) | 67.2 | 25.5 |
| mimo-v2.6-flash · Reported reasoning | 22.7 | 21.6 |
| mimo-v2.6-pro · Reported reasoning | 34.8 | 24.0 |
| minimax-m3 · Reported reasoning | 2.0 | 22.0 |
| minimax-m3.1-flash · Reported reasoning | 25.8 | 20.8 |
| qwen3.8-max · Reported reasoning [0902] | 38.9 | 23.4 |
| step-5-preview · Reported reasoning | 33.0 | 12.0 |
| External: muse-spark-1.3 · Max (not Contributor) | 33.3 | 23.1 |
| gemini-4-argon · High | 57.1 | 25.7 |
| grok-4.7 · XHigh | 25.8 | 28.7 |

## Provisional estimates for missing FC2 results

These rows are sorted by estimated C, separately from measured ranks. Their ranges overlap heavily. The fit's positive intercept causes low-T models to receive nonzero estimated repository scores; those estimates are a population-level prior, not newly discovered benchmark results. Do not conclude that these models beat Beam or each other from the point estimates alone.

| Model ID suffix | Configuration | Observed T | Estimated F | Estimated C | Approx. 90% conditional C interval | Evidence |
|---|---|---:|---:|---:|---:|---|
| muse-spark-1.3-contributor | XHigh (standard-model proxy) | 16.7 | 20.2 | 18.8 | 12.0–25.6 | [AA](https://artificialanalysis.ai/models/comparisons/muse-spark-1-3-vs-muse-spark-1-3-xhigh) |
| kimi-k3 | Max | 12.6 | 19.5 | 16.7 | 9.8–23.6 | [AA](https://artificialanalysis.ai/models/comparisons/mimo-v2-6-flash-vs-kimi-k3) |
| muse-spark-1.2-contributor | XHigh (standard-model proxy) | 7.0 | 18.5 | 13.9 | 6.9–20.9 | [AA](https://artificialanalysis.ai/models/comparisons/muse-spark-1-3-vs-muse-spark-1-2) |
| gpt-5.6-luna | XHigh | 3.5 | 17.9 | 12.1 | 5.0–19.2 | [AA](https://artificialanalysis.ai/models/comparisons/gpt-6-luna-high-vs-gpt-5-6-luna-xhigh) |
| gpt-5.6-luna | High | 3.0 | 17.8 | 11.9 | 4.7–19.0 | [AA](https://artificialanalysis.ai/models/comparisons/gpt-6-luna-high-vs-gpt-5-6-luna-high) |
| glm-5.2 | Max | 1.0 | 17.4 | 10.9 | 3.6–18.1 | [AA](https://artificialanalysis.ai/models/comparisons/glm-5-3-flash-vs-glm-5-2) |
| hy3 | Reported reasoning | 1.0 | 17.4 | 10.9 | 3.6–18.1 | [AA](https://artificialanalysis.ai/models/comparisons/hy3-vs-longcat-2-0) |
| kimi-k2.7-code | Reported reasoning | 1.0 | 17.4 | 10.9 | 3.6–18.1 | [AA](https://artificialanalysis.ai/models/comparisons/kimi-k2-7-code-vs-hy3) |
| qwen3.7-plus | Reported reasoning | 1.0 | 17.4 | 10.9 | 3.6–18.1 | [AA](https://artificialanalysis.ai/models/comparisons/gemini-3-7-flash-vs-qwen3-7-plus) |
| longcat-2.0 | Reported reasoning | 0.0 | 17.2 | 10.3 | 3.1–17.6 | [AA](https://artificialanalysis.ai/models/comparisons/glm-5-3-flash-vs-longcat-2-0) |
| mimo-v2.5 | Reported reasoning | 0.0 | 17.2 | 10.3 | 3.1–17.6 | [AA](https://artificialanalysis.ai/models/comparisons/mimo-v2-5-0424-vs-mimo-v2-5-pro) |
| mimo-v2.5-pro | Reported reasoning | 0.0 | 17.2 | 10.3 | 3.1–17.6 | [AA](https://artificialanalysis.ai/models/comparisons/mimo-v2-5-0424-vs-mimo-v2-5-pro) |

Muse estimates use the standard model at the same effort as a proxy. I did not locate an independent Contributor endpoint evaluation; equality is an assumption, not a measured fact. In particular, standard Muse 1.3 Max (T=33.3, F=23.1) is deliberately excluded from the Go ranking because [Meta excludes Max from Contributor](https://dev.meta.ai/docs/muse-spark).

## Remaining four IDs

| Exact ID | Status |
|---|---|
| opencode-go/crouton-alpha-free | No reliable identity-linked coding-agent measurement found. |
| opencode-go/iceman-contributor-free | No reliable identity-linked coding-agent measurement found. |
| opencode-go/hy4-preview | WebDev Elo 1631 ±10; Agent Arena Code rank 24. No matched AA TB4/FC2 pair located; do not substitute Hy4. |
| opencode-go/qwen3.8-flash | Found Flash-Next TB4=25.3, but could not verify equivalence to this exact Go ID. Not substituted. |

Hy4-preview has real preference evidence in [WebDev Arena](https://arena.ai/leaderboard/code/webdev) and [Agent Arena Code](https://arena.ai/leaderboard/agent/code), so “unranked composite” does not mean incapable. [Flash-Next's result](https://artificialanalysis.ai/models/comparisons/gemini-3-8-flash-vs-qwen3-8-flash-next) is kept separate from qwen3.8-flash. Crouton and Iceman are provider-specific in the catalog; no identity inference from their codenames is used.

## Effort audit: all 32 IDs

D = documented native/provider capability; B = benchmark label observed, but full native enumeration not verified; No = not a distinct supported level in the cited native documentation; ? = unverified, not proven unsupported. D does NOT certify the user's OpenCode Go adapter or account. The three requested columns are audited even where a setting has no benchmark result.

| ID suffix | High | XHigh | Max | Qualification |
|---|---|---|---|---|
| beam-free | ? | ? | ? | Beam 1.0 identity is catalog-mapped; named efforts not established. |
| claude-haiku-5-5 | D | D | D | All three documented by Anthropic. |
| crouton-alpha-free | ? | ? | ? | Anonymous/provider-specific. |
| deepseek-v4-pro | D | =High | D | xhigh is an alias, not distinct effort. |
| deepseek-v4.1-flash | D | =High | D | Same API effort rule; dated snapshot must match. |
| gemini-4-argon | D | No | No | Native LOW/MEDIUM/HIGH only. |
| glm-5.2 | ? | ? | B | Max benchmark label verified; complete native effort enumeration not established. |
| glm-5.3 | D | No | D | Model card: low/high/max. |
| glm-5.3-flash | D | No | D | Model card: low/high/max; AA row does not identify effort. |
| gpt-5.6-luna | D | D | D | Official model documentation. |
| gpt-6-luna | D | D | D | Official model documentation. |
| grok-4.7 | D | D | No | Native low/medium/high/xhigh. |
| hy3 | D | No | No | Native no_think/low/high; AA reasoning row not explicitly effort-tagged. |
| hy4 | ? | ? | ? | Do not inherit preview's settings without evidence. |
| hy4-preview | D | No | No | Preview model documentation: high/no_think. |
| iceman-contributor-free | ? | ? | ? | Anonymous/provider-specific. |
| kimi-k2.7-code | ? | ? | ? | Reasoning benchmark row; named efforts not established. |
| kimi-k3 | D | No | D | Native low/high/max. |
| kimi-k3.1-pro | D | No | D | Native low/high/max; max default. AA mapping remains provisional. |
| longcat-2.0 | ? | ? | ? | Named effort enumeration not verified. |
| mimo-v2.5 | ? | ? | ? | Reasoning mode measured; no verified H/XH/Max split. |
| mimo-v2.5-pro | ? | ? | ? | Reasoning mode measured; no verified H/XH/Max split. |
| mimo-v2.6-flash | ? | ? | ? | Reasoning mode measured; no verified H/XH/Max split. |
| mimo-v2.6-pro | ? | ? | ? | Reasoning mode measured; no verified H/XH/Max split. |
| minimax-m3 | ? | ? | ? | Reasoning mode measured; no verified H/XH/Max split. |
| minimax-m3.1-flash | ? | ? | ? | Reasoning mode measured; no verified H/XH/Max split. |
| muse-spark-1.2-contributor | D | D | No | Meta effort documentation reserves max for newer standard models. |
| muse-spark-1.3-contributor | D | D | No | Meta explicitly excludes Contributor from max. |
| qwen3.7-plus | ? | ? | ? | Named effort enumeration not verified. |
| qwen3.8-flash | ? | ? | ? | Exact identity and named effort mapping unresolved. |
| qwen3.8-max | ? | ? | ? | Max is part of model name; not proof of max effort. |
| step-5-preview | D | No | No | Native low/medium/high; AA row is not explicitly effort-tagged. |

Effort evidence: [Anthropic Haiku guide](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-haiku-5-5), [GPT-5.6 Luna](https://developers.openai.com/api/docs/models/gpt-5.6-luna), [GPT-6 Luna](https://developers.openai.com/api/docs/models/gpt-6-luna), [DeepSeek API](https://api-docs.deepseek.com/api/create-chat-completion/), [Google Argon guide](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/guides/gemini-4-argon), [Grok reasoning](https://docs.x.ai/developers/model-capabilities/text/reasoning), [GLM-5.3 card](https://huggingface.co/zai-org/GLM-5.3?inference_provider=zai-org), [GLM-5.3-Flash card](https://huggingface.co/zai-org/GLM-5.3-Flash/blob/main/README.md?code=true), [GLM-5.2 benchmark configuration](https://huggingface.co/zai-org/GLM-5.2), [Kimi K3](https://huggingface.co/moonshotai/Kimi-K3?local-app=docker-model-runner), [Kimi K3.1 Pro](https://huggingface.co/moonshotai/Kimi-K3.1-Pro/blob/main/README.md), [Hy3](https://huggingface.co/tencent/Hy3/blob/main/README.md), [Hy4 preview](https://huggingface.co/tencent/Hy4-preview/blob/main/finetune/README.md?code=true), [Meta reasoning](https://dev.meta.ai/docs/reasoning), [Step guide](https://platform.stepfun.ai/cookbook/step-5-reasoning).

Supported but unscored configurations include DeepSeek V4 Pro High, GLM-5.3 High, GLM-5.3-Flash High and Max as explicitly named settings, Kimi K3 High, Kimi K3.1 Pro High, Muse Contributor High for both versions, and exact High mappings for Hy3/Hy4-preview/Step where the available measurement did not establish the same setting. I do not infer missing effort deltas from another family or assume that more thinking always improves a score.

## Added models: effort support and evaluation caveats

| Added model (canonical native ID) | Medium | High | XHigh | Max | Go listing |
|---|---|---|---|---|---|
| gemini-3.8-flash | Documented, measured | Documented, measured | Unsupported named level | Unsupported named level | Not found |
| gpt-6.1-terra | Documented, measured | Documented, measured | Documented, measured | Documented, measured | Not found |
| claude-sonnet-5-5 | Documented, measured | Documented, measured | Documented, measured | Documented, measured | Not found |
| gpt-6.1-sol | Documented, measured | Documented, measured | Documented, measured | Documented, measured | Not found |
| gpt-6-astra | Documented, measured | Documented, measured | Documented, measured | Documented, measured | Not found |
| claude-opus-5-5 | Documented, measured | Documented, measured | Documented, measured | Documented, measured | Not found |
| claude-fable-5-1 | Documented, measured | Documented, measured | Documented, measured | Documented, measured | Not found |

“Extra high” is normalized to XHigh. The user's claude-sonnet-5.5 label maps to Anthropic's canonical claude-sonnet-5-5 ID. Medium is added only for the seven requested comparator models; this does not extend the original 32-model audit to Medium.

[Google's thinking documentation](https://firebase.google.com/docs/ai-logic/thinking) lists Medium and High for Gemini 3.8 Flash; Medium is its default. [OpenAI's Terra model page](https://developers.openai.com/api/docs/models/gpt-6.1-terra) documents all four requested settings and requires Responses API for tool calling. [Anthropic's effort documentation](https://platform.claude.com/docs/en/build-with-claude/effort) supports all four requested Sonnet settings; XHigh and Max require adaptive thinking rather than between_tools.

[OpenAI's Sol documentation](https://developers.openai.com/api/docs/models/gpt-6.1-sol) and [Astra documentation](https://developers.openai.com/api/docs/models/gpt-6-astra) explicitly support Medium, High, XHigh and Max. Sol tool calling requires Responses API. Anthropic's effort page documents all four for Opus 5.5 and Fable 5.1; Opus defaults to Medium and always uses adaptive thinking, while Fable defaults to High. Canonical IDs use claude-opus-5-5 and claude-fable-5-1. All four remain absent from the checked Go catalog; direct-provider support does not establish Go access.

AA labels the Sonnet, Opus and Fable comparator measurements **Default Fallback**. Anthropic's [fallback documentation](https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback) explains that declined requests may be retried on a recommended fallback model. Thus these are measurements of that configured service, not proof of primary-model-only performance. Fallback frequency and its score contribution were not available in the comparison table; no adjustment is invented. Matching this policy matters when reproducing the results.

## ELO and real-session evidence

For the four latest additions, the 8 November WebDev snapshot reports Max settings: Opus 5.5 1818±12 (rank 1), Astra 1767±9 (rank 4), Fable 5.1 1744±8 (rank 5), and Sol 6.1 1743±10 (rank 6). Their Agent Arena Code ranks are 1, 4, 5 and 7 respectively. These corroborate Opus's strong standing, but Fable's web-development preference is better than its position in the chosen coding composite. Task mix and harness differences remain unresolved; no ELO-to-pass-rate conversion is applied. The Arena pages do not establish results for every requested effort. [WebDev](https://arena.ai/leaderboard/code/webdev), [Agent Code](https://arena.ai/leaderboard/agent/code).

The original snapshot is retained below. In the 8 November update, WebDev Arena places Sonnet 5.5 XHigh at 1773±10 (rank 2); Agent Arena Code places Sonnet Max second and Terra Max sixth. These are different settings and evaluation systems; no Sonnet Max ELO is inferred from XHigh. [WebDev source](https://arena.ai/leaderboard/code/webdev), [Agent Code source](https://arena.ai/leaderboard/agent/code).

WebDev Arena's 6 November 2026 snapshot reports: Kimi K3.1 Pro Max 1684±10, Gemini Argon High 1683±10, DeepSeek Flash 1017 Max 1665±7, MiMo 2.6 Flash 1636±8, Hy4-preview 1631±10, MiMo 2.6 Pro 1624±8, GLM-5.3 Max 1621±7, Haiku High 1592±9 and Luna 6 Max 1578±6. These overlapping intervals do not establish a unique order. This measures web-development preference and is used as a cross-check, not converted into an accuracy percentage. [Source](https://arena.ai/leaderboard/code/webdev).

Agent Arena Code's 4 November snapshot places Argon High 11th, Hy4 13th, Kimi K3.1 Pro Max 14th, DeepSeek Flash 1017 Max 16th, Haiku High 17th and Luna 6 Max 22nd among its full model pool. Its real-session signals are not ELO or randomized repository pass rates. User task mix, infrastructure and selection can influence them. [Source](https://arena.ai/leaderboard/agent/code).

The two Arena sources support a broad top group, but they do not justify replacing the lower-scoring terminal measurements for older GLM/Kimi models. Their disagreement is retained, not averaged away.

## Older coding benchmarks and version bridges

[GLM-5.3's vendor table](https://huggingface.co/zai-org/GLM-5.3) reports TB2.1/TB3 pairs: GLM-5.3 88.2/28.3; GLM-5.2 81.0/4.6; Kimi K3 88.3/17.4. Even similar TB2.1 scores can lead to very different harder-benchmark scores. These vendor harness runs are not interchangeable with AA's mini-swe-agent results.

[LongCat's report](https://longcat.ai/blog/longcat-2.0/) gives TB2.1 70.8 and SWE-bench Pro 59.5; [Tencent's Hy3 card](https://huggingface.co/tencent/Hy3) gives SWE-bench Verified 78.0 and Pro 57.9; [GLM-5.2's card](https://huggingface.co/zai-org/GLM-5.2) gives Pro 62.1. They are useful evidence of coding capability but vendor-reported, with different protocols and no matched effort-controlled bridge to FC2 established here.

[Kimi K3.1 Pro's card](https://huggingface.co/moonshotai/Kimi-K3.1-Pro/blob/main/README.md) reports TB4 65.7 and DeepSWE v1.1 75.5 at its documented Max evaluation setting. AA's independently measured TB4 is 67.2; I retain each source's own number instead of blending them.

[Terminal-Bench maintainers](https://www.tbench.ai/news/terminal-bench-4-0) describe resource recalibration, task fixes and removals between versions. Consequently, a single overlapping model does not establish a conversion ratio. No numerical SWE-Pro→FC2 or TB2.1→TB4 extrapolation is applied in this report. The calibrated FC2/TB4 bridge above is the only applied equivalency, and its weak predictive power is disclosed.

## Practical choices

- Expanded-list capability shortlist: Opus 5.5 Max, Sonnet 5.5 Max and Opus XHigh with the evaluated fallback policies, plus Astra Max/XHigh. Opus Max's composite lead over Sonnet Max is 1.22 points; task-level confidence intervals are unavailable. Sonnet has stronger TB4, while Opus has stronger FC2. Their order reverses when repository weight falls below about 46%.
- Astra XHigh is a useful alternative to Max: composite 48.7 versus 49.1, with TB4 slightly higher at XHigh. This small difference does not establish a reliable Max advantage.
- Sol High/XHigh are useful candidates for routine complex work; Max reaches 46.8 versus Astra Max's 49.1. Sol's listed token prices are one-fifth Astra's ($2/$10 versus $10/$50 per million input/output tokens), but thinking volume and retries determine actual cost per accepted change. [Sol pricing](https://developers.openai.com/api/docs/models/gpt-6.1-sol), [Astra pricing](https://developers.openai.com/api/docs/models/gpt-6-astra).
- Fable XHigh outperforms Max on both collected coding benchmarks (55.1/35.7 versus 52.0/31.6 for TB4/FC2). Prefer XHigh as the first Fable setting to trial for this workload; do not impose a monotonic effort uplift. This measured reversal is not proof that Max is worse on every task.
- Terra High is a sensible starting setting for a local trial: 39.3 composite versus 40.7 at XHigh, with FC2 slightly higher at High. Use Max when its larger measured improvement justifies additional resource use. These are capability recommendations, not measured cost-per-solved-task guarantees.
- Gemini 3.8 Flash High improves FC2 over Medium (18.7 vs 16.5) with unchanged TB4 (19.7); neither setting enters the top tier of this expanded evidence set.
- The following recommendations concern the original Go models and their original evidence snapshot.

- Maximum terminal execution capability: test Kimi K3.1 Pro at verified Max, and Argon High. Kimi's AA effort mapping is provisional, so pin the actual setting during comparison.
- Repository fixes, tests and code maintenance: Haiku 5.5 Max or XHigh are strong candidates from the FC2 measurements. High offers lower-cost, shorter runs; the measured FC2 progression is 23.2→29.9→34.9, not a fabricated uplift.
- Go throughput/value: start by comparing DeepSeek V4.1 Flash (pin checkpoint and effort) with MiMo-V2.6-Flash, then GLM-5.3-Flash. Capability alone is not a cost ranking.
- Hy4 is a promising newly measured option. Preserve the difference between Hy4 and Hy4-preview.
- GPT-6 Luna Max is useful for constrained tasks, but its 25.2 FC2 / 12.6 TB4 split argues against treating it as the strongest autonomous terminal agent. Its XHigh vs High FC2 result is slightly lower (18.4 vs 18.6), a reminder that effort is not guaranteed monotonic.
- Muse 1.3 Contributor: use High/XHigh only if the Go catalog exposes them; standard Max results do not apply. For the unranked free models, run small representative tasks before assigning them unattended work.

Go's [allowance table](https://dev.opencode.ai/docs/console/go/) lists base Go monthly denominators of $100 for DeepSeek Flash, $60 for MiMo 2.6 Flash and GLM 5.3 Flash, and $15 for Haiku, Luna 6 and Kimi K3.1 Pro. They are allowance-accounting denominators, not independent cash wallets. At listed ≤long-context-threshold output rates, 1M output tokens alone would use approximately 0.6% of the Flash denominator off-peak, 0.47% for MiMo Flash, 0.83% for GLM Flash, 3.33% for Haiku/Luna, and 66.7% for Kimi K3.1 Pro. Inputs, caching, longer contexts, DeepSeek peak pricing and reasoning-token volume change actual consumption. This is arithmetic from current public plan terms, not a measured cost per solved task.

To choose among near-ties, run the same small set of your repository bugs, multi-file changes and build/test tasks with pinned model checkpoints and settings. Judge tests passed, required corrections, elapsed time and allowance consumed per accepted change. The public tables are a shortlist, not a substitute for those task-specific results.

