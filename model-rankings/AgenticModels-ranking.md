# Agentic Models agentic-coding evidence audit

Updated: 20 December 2026 (America/New_York). Original evidence snapshot: 8 November 2026; previous update: 9 November 2026. Scope: the 31 console Go usage-limit rows checked on 20 December 2026, comprising 29 serviceable listings (26 paid and three free) plus two Muse Spark Contributor entries that Meta removed upstream on 16 December 2026 (retired and recorded separately), plus the three live-model-list fast endpoints quantified separately in the token report and the same seven external comparator models. Public-source research only; no paid model calls or local coding trials were performed.

## What the evidence supports

Claude Opus 5.5 Max (Default Fallback) leads the measured composite at 52.0, followed by Sonnet 5.5 Max at 50.6 and Opus XHigh at 50.4. Opus Max has the highest collected FC2 result (46.9); Kimi K3.1 Pro retains the highest collected TB4 result (67.2). Among the current Go listings, Kimi K3.1 Pro Max (42.2) leads the measured composite, Gemini 4 Argon High is next (38.3), and Claude Haiku 5.5 Max has the strongest measured FC2 result (34.9). These point ranks depend on task weighting and do not establish statistical superiority.

All 31 IDs in the current Go usage-limit table are present in the [OpenCode model catalog](https://models.opencode.ai/providers/opencode-go/). Catalog presence establishes listing, not account entitlement, endpoint quality, or supported named variants. [OpenCode's model documentation](https://opencode.ai/docs/models) says variants come from current catalog metadata and unknown variants fail. I did not authenticate to the user's live catalog, so no row below claims end-to-end verification that OpenCode Go forwards a particular effort correctly.

The refreshed audit yields 50 measured configurations (24 Go + 26 external comparator), 4 T-only provisional configurations, and 9 additional Go configurations across five Go models that have an FC2 result but no published Terminal-Bench 4.0 result; those nine remain unranked rather than mixing Terminal-Bench 4.1 into T. Four more serviceable Go model IDs have no defensible composite, and two console-only Muse Spark Contributor IDs were removed upstream on 16 December 2026 and are retired. Supported but unmeasured or out-of-scope settings remain unscored. The seven added comparator models remain separate from Go listings: none appears in the checked public Go catalog, and no opencode-go/ IDs are invented for them.

## Scoring and uncertainty

Let T be Artificial Analysis Terminal-Bench 4.0 and F be Artificial Analysis FrontierCode 2.0, both expressed on their published 0–100 scales. Define the analyst-selected score C = 0.40 T + 0.60 F. This emphasizes repository changes while retaining terminal execution. C is an index, not an observed benchmark, a universal capability percentage, or a probability of solving your task. Different task priorities change the ranking.

[TB4 methodology](https://artificialanalysis.ai/evaluations/terminalbench-4-0): 66 tasks, mini-swe-agent, three repeats per task, pass@1 averaged across repeats. [FC2 methodology](https://artificialanalysis.ai/evaluations/frontiercode-2-0): 132 private repository tasks, Stirrup harness, three repeats, rubric grading with blocking checks and a GPT-6 Luna medium judge. FC2's published score is not simply a binary resolution percentage. Publicly reported results do not make its private task set public.

The direct-result range below varies the FC weight from 40% to 80%. It is preference sensitivity, NOT a statistical confidence interval. Task-level outcomes were unavailable, so I do not manufacture confidence intervals from aggregate percentages or treat repeated trials as independent tasks. Close point-score ranks are not statistically established. Exact unrounded-score ties are ordered deterministically by model ID and effort for listing.

Artificial Analysis now marks Terminal-Bench 4.0 legacy and displays Terminal-Bench 4.1 in comparison tables; per the update guide, T remains Terminal-Bench 4.0. TB4.0 values are read from the model pages, recorded with a 20 December 2026 snapshot date, and TB4.1 is shown only as context for rows missing TB4.0; the two versions are never spliced into one score.

Cross-benchmark estimates use the frozen overlap fit below and have approximate 90% regression prediction intervals. They exclude endpoint, snapshot, benchmark-selection and transport uncertainty. Unpinned DeepSeek/Qwen snapshots and the retired Muse standard-to-Contributor proxy mappings carry additional uncertainty. Rounded source inputs (e.g., 0%, 1%, 2%, 25%, 33%) retain the source's limited precision; 0 is not proof of zero general coding ability.

## Ranked measured configurations

Rank is within the 50 measured configurations, including 26 added comparator configurations. Go suffixes retain the opencode-go/ prefix in the evidence JSON; † marks one of the seven external comparators with no verified Go listing. “Reported reasoning” marks a configuration where the evaluator supplies no effort label. Sonnet, Opus and Fable comparator rows preserve AA's Default Fallback evaluation label. Each F link points to the Artificial Analysis release page; per-effort metadata in that page's data supplies the TB4.0 and FC2 values used here (snapshot 20 December 2026).

| Rank | Model ID suffix / comparator† | Effort / evaluated identity | T: TB4 | F: FC2 | C | Weight-sensitivity range |
|---:|---|---|---:|---:|---:|---:|
| 1 | claude-opus-5-5† | Max (Default Fallback) | 59.6 | [46.9](https://artificialanalysis.ai/models/claude-opus-5-5) | 52.0 | 49.4–54.5 |
| 2 | claude-sonnet-5-5† | Max (Default Fallback) | 63.6 | [41.9](https://artificialanalysis.ai/models/claude-sonnet-5-5) | 50.6 | 46.2–54.9 |
| 3 | claude-opus-5-5† | XHigh (Default Fallback) | 59.6 | [44.2](https://artificialanalysis.ai/models/claude-opus-5-5-xhigh) | 50.4 | 47.3–53.4 |
| 4 | gpt-6-astra† | Max | 59.1 | [42.4](https://artificialanalysis.ai/models/gpt-6-astra) | 49.1 | 45.7–52.4 |
| 5 | gpt-6-astra† | XHigh | 59.6 | [41.4](https://artificialanalysis.ai/models/gpt-6-astra-xhigh) | 48.7 | 45.0–52.3 |
| 6 | gpt-6.1-terra† | Max | 55.6 | [42.1](https://artificialanalysis.ai/models/gpt-6-1-terra) | 47.5 | 44.8–50.2 |
| 7 | gpt-6.1-sol† | Max | 56.1 | [40.6](https://artificialanalysis.ai/models/gpt-6-1-sol) | 46.8 | 43.7–49.9 |
| 8 | gpt-6-astra† | High | 54.0 | [40.1](https://artificialanalysis.ai/models/gpt-6-astra-high) | 45.7 | 42.9–48.4 |
| 9 | gpt-6.1-sol† | XHigh | 54.0 | [38.5](https://artificialanalysis.ai/models/gpt-6-1-sol-xhigh) | 44.7 | 41.6–47.8 |
| 10 | claude-sonnet-5-5† | XHigh (Default Fallback) | 57.1 | [35.6](https://artificialanalysis.ai/models/claude-sonnet-5-5-xhigh) | 44.2 | 39.9–48.5 |
| 11 | claude-opus-5-5† | High (Default Fallback) | 56.6 | [35.9](https://artificialanalysis.ai/models/claude-opus-5-5-high) | 44.2 | 40.0–48.3 |
| 12 | claude-fable-5-1† | XHigh (Default Fallback) | 55.1 | [35.5](https://artificialanalysis.ai/models/claude-fable-5-1-xhigh) | 43.3 | 39.4–47.3 |
| 13 | gpt-6.1-sol† | High | 51.5 | [36.7](https://artificialanalysis.ai/models/gpt-6-1-sol-high) | 42.6 | 39.7–45.6 |
| 14 | kimi-k3.1-pro | Max | 67.2 | [25.5](https://artificialanalysis.ai/models/kimi-k3-1-pro) | 42.2 | 33.8–50.5 |
| 15 | gpt-6-astra† | Medium | 49.5 | [36.6](https://artificialanalysis.ai/models/gpt-6-astra-medium) | 41.8 | 39.2–44.3 |
| 16 | claude-opus-5-5† | Medium (Default Fallback) | 52.5 | [33.1](https://artificialanalysis.ai/models/claude-opus-5-5-medium) | 40.9 | 37.0–44.7 |
| 17 | gpt-6.1-terra† | XHigh | 46.5 | [36.9](https://artificialanalysis.ai/models/gpt-6-1-terra-xhigh) | 40.7 | 38.8–42.7 |
| 18 | claude-fable-5-1† | Max (Default Fallback) | 52.0 | [31.4](https://artificialanalysis.ai/models/claude-fable-5-1) | 39.6 | 35.5–43.8 |
| 19 | gpt-6.1-terra† | High | 41.9 | [37.5](https://artificialanalysis.ai/models/gpt-6-1-terra-high) | 39.3 | 38.4–40.1 |
| 20 | gpt-6.1-sol† | Medium | 48.0 | [33.4](https://artificialanalysis.ai/models/gpt-6-1-sol-medium) | 39.2 | 36.3–42.2 |
| 21 | claude-fable-5-1† | High (Default Fallback) | 52.0 | [30.3](https://artificialanalysis.ai/models/claude-fable-5-1-high) | 39.0 | 34.6–43.3 |
| 22 | gemini-4-argon | High | 57.1 | [25.7](https://artificialanalysis.ai/models/gemini-4-argon) | 38.3 | 32.0–44.5 |
| 23 | qwen4-max | XHigh | 48.5 | [26.5](https://artificialanalysis.ai/models/qwen4-max) | 35.3 | 30.9–39.7 |
| 24 | claude-fable-5-1† | Medium (Default Fallback) | 44.9 | [28.8](https://artificialanalysis.ai/models/claude-fable-5-1-medium) | 35.2 | 32.0–38.5 |
| 25 | claude-haiku-5-5 | Max | 32.8 | [34.9](https://artificialanalysis.ai/models/claude-haiku-5-5) | 34.1 | 33.6–34.5 |
| 26 | hy4 | Reported reasoning | 37.4 | [31.2](https://artificialanalysis.ai/models/tencent-hy4) | 33.7 | 32.4–34.9 |
| 27 | gpt-6.1-terra† | Medium | 32.3 | [34.5](https://artificialanalysis.ai/models/gpt-6-1-terra-medium) | 33.6 | 33.2–34.1 |
| 28 | claude-sonnet-5-5† | High (Default Fallback) | 43.9 | [25.5](https://artificialanalysis.ai/models/claude-sonnet-5-5-high) | 32.9 | 29.2–36.5 |
| 29 | glm-5.3 | Max | 41.9 | [21.6](https://artificialanalysis.ai/models/glm-5-3) | 29.7 | 25.7–33.8 |
| 30 | qwen3.8-max | XHigh [0902] | 38.9 | [23.6](https://artificialanalysis.ai/models/qwen3-8-max) | 29.7 | 26.7–32.8 |
| 31 | claude-haiku-5-5 | XHigh | 29.3 | [29.9](https://artificialanalysis.ai/models/claude-haiku-5-5-xhigh) | 29.7 | 29.5–29.8 |
| 32 | mimo-v2.6-pro | Reported reasoning | 34.8 | [24.0](https://artificialanalysis.ai/models/mimo-v2-6-pro) | 28.3 | 26.2–30.5 |
| 33 | grok-4.7 | XHigh | 25.8 | [28.9](https://artificialanalysis.ai/models/grok-4-7) | 27.7 | 27.0–28.3 |
| 34 | grok-4.7 | High | 24.7 | [27.5](https://artificialanalysis.ai/models/grok-4-7-high) | 26.4 | 25.8–26.9 |
| 35 | glm-5.3-flash | Max | 32.8 | [17.2](https://artificialanalysis.ai/models/glm-5-3-flash) | 23.4 | 20.3–26.6 |
| 36 | minimax-m3.1-flash | Max | 25.8 | [20.8](https://artificialanalysis.ai/models/minimax-m3-1-flash) | 22.8 | 21.8–23.8 |
| 37 | claude-haiku-5-5 | High | 21.7 | [23.2](https://artificialanalysis.ai/models/claude-haiku-5-5-high) | 22.6 | 22.3–22.9 |
| 38 | mimo-v2.6-flash | Reported reasoning | 22.7 | [21.6](https://artificialanalysis.ai/models/mimo-v2-6-flash) | 22.0 | 21.8–22.3 |
| 39 | gpt-6-luna | Max | 12.6 | [25.2](https://artificialanalysis.ai/models/gpt-6-luna) | 20.2 | 17.6–22.7 |
| 40 | gemini-3.8-flash† | High | 19.7 | [18.7](https://artificialanalysis.ai/models/gemini-3-8-flash) | 19.1 | 18.9–19.3 |
| 41 | hy4-flash | High | 17.2 | [20.0](https://artificialanalysis.ai/models/tencent-hy4-flash) | 18.9 | 18.3–19.4 |
| 42 | claude-sonnet-5-5† | Medium (Default Fallback) | 29.8 | [11.0](https://artificialanalysis.ai/models/claude-sonnet-5-5-medium) | 18.5 | 14.8–22.3 |
| 43 | gemini-3.8-flash† | Medium | 19.7 | [16.5](https://artificialanalysis.ai/models/gemini-3-8-flash-medium) | 17.8 | 17.1–18.4 |
| 44 | deepseek-v4-pro | Max [0813] | 14.1 | [17.1](https://artificialanalysis.ai/models/deepseek-v4-pro) | 15.9 | 15.3–16.5 |
| 45 | gpt-5.6-luna | Max | 11.6 | [17.6](https://artificialanalysis.ai/models/gpt-5-6-luna) | 15.2 | 14.0–16.4 |
| 46 | minimax-m3 | Reported reasoning | 2.0 | [23.0](https://artificialanalysis.ai/models/minimax-m3) | 14.6 | 10.4–18.8 |
| 47 | gpt-6-luna | XHigh | 8.1 | [18.4](https://artificialanalysis.ai/models/gpt-6-luna-xhigh) | 14.3 | 12.2–16.3 |
| 48 | gpt-6-luna | High | 4.5 | [18.6](https://artificialanalysis.ai/models/gpt-6-luna-high) | 13.0 | 10.1–15.8 |
| 49 | deepseek-v4-pro | High [0813] | 6.1 | [16.7](https://artificialanalysis.ai/models/deepseek-v4-pro-high) | 12.5 | 10.3–14.6 |
| 50 | beam-contributor | Reported reasoning | 3.0 | [5.1](https://artificialanalysis.ai/models/reflection-beam) | 4.3 | 3.8–4.7 |

## Cross-benchmark equivalency: fitted, checked, and limited

The original 19-model calibration remains frozen from the 8 November 2026 snapshot so estimates stay comparable with the previous report. No refit was requested and the freeze avoids reusing newly measured configurations twice. The 26 comparator configurations and the direct Go measurements need no imputation.

I fitted ordinary least squares F = a + bT on one collected high-end configuration per model, 19 pairs in total, including standard Muse Spark 1.3 Max as an external calibration reference. It is not an eligible Contributor result. Selecting one setting per model avoids treating several effort settings as independent model evidence; related models within a family still correlate.

- F-hat = 17.242 + 0.1759 × T.
- In-sample R² = 0.187; residual SD = 6.25 FC points.
- Leave-one-model-out prediction RMSE = 6.65 FC points. This is not leave-one-family-out validation.
- Prediction half-width = 1.74 × residual SD × sqrt(1 + 1/19 + (T − 29.5053)²/4957.9295), using the approximate 90% t critical value for 17 degrees of freedom.
- The weak R² means this is only a rough gap-filling estimate. It cannot establish close ranks or provide a reliable conversion for a new benchmark version.

For example, T=33 predicts F≈23.0, but Step 5 Preview's frozen calibration F is 12.0 and Haiku Max's F is 34.9 at T=32.8. That dispersion is why an apparently neat “old benchmark score → new benchmark score” conversion can mislead. Where F is observed, the observed value always replaces its regression prediction.

| Frozen calibration model/configuration (8 November snapshot) | T | F |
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

These rows are sorted by estimated C, separately from measured ranks. Their ranges overlap heavily. The fit's positive intercept causes low-T models to receive nonzero estimated repository scores; those estimates are a population-level prior, not newly discovered benchmark results. Do not conclude that these models beat Beam or each other from the point estimates alone. The frozen fit and 8 November calibration are used without change; estimates change only where the current observed TB4 value changed.

| Model ID suffix | Configuration | Observed T | Estimated F | Estimated C | Approx. 90% conditional C interval | Evidence |
|---|---|---:|---:|---:|---:|---|
| kimi-k3 | Max | 12.6 | 19.5 | 16.7 | 9.8–23.6 | [AA](https://artificialanalysis.ai/models/kimi-k3) |
| gpt-5.6-luna | XHigh | 3.5 | 17.9 | 12.1 | 5.0–19.2 | [AA](https://artificialanalysis.ai/models/gpt-5-6-luna) |
| gpt-5.6-luna | High | 2.5 | 17.7 | 11.6 | 4.5–18.8 | [AA](https://artificialanalysis.ai/models/gpt-5-6-luna) |
| qwen3.7-plus | Reported reasoning | 1.0 | 17.4 | 10.9 | 3.6–18.1 | [AA](https://artificialanalysis.ai/models/qwen3-7-plus) |

The previous standard-model Muse Spark 1.2/1.3 Contributor proxy rows are no longer ranked: Meta's [Muse Spark page](https://dev.meta.ai/docs/muse-spark) states that Contributor-mode variants were removed from Model API and Muse Code pay-as-you-go on 16 December 2026 and requests to them fail. The live Go model list omits both IDs while the console tab still shows them (see below). Standard Muse Spark 1.3 Max (T=33.3, F=23.1) remains only the frozen external calibration reference, not a Contributor result. The former XHigh proxy choice was based on the Go catalog's Contributor variants stopping at XHigh, not on inferred Max results.

## Configurations awaiting TB4.0 (unranked)

These current Go configurations have an observed FC2 score but no published Terminal-Bench 4.0 (T) result; Terminal-Bench 4.1 is listed only as context and is not substituted for T. They receive no composite score and no measured_rank. They stay visible here until matched TB4.0 results appear.

| Model ID suffix | Configuration | Observed F: FC2 | TB4.1 context (not T) | Status | Source |
|---|---|---:|---:|---|---|
| glm-5.4 | Max | 28.2 | 46.5 | Unranked: no TB4.0 (T) | [AA](https://artificialanalysis.ai/models/glm-5-4) |
| glm-5.4 | High | 24.3 | 37.4 | Unranked: no TB4.0 (T) | [AA](https://artificialanalysis.ai/models/glm-5-4) |
| minimax-m4 | Max | 32.9 | 56.1 | Unranked: no TB4.0 (T) | [AA](https://artificialanalysis.ai/models/minimax-m4) |
| minimax-m4 | XHigh | 30.1 | 44.9 | Unranked: no TB4.0 (T) | [AA](https://artificialanalysis.ai/models/minimax-m4) |
| minimax-m4 | High | 28.1 | 41.9 | Unranked: no TB4.0 (T) | [AA](https://artificialanalysis.ai/models/minimax-m4) |
| step-5 | Reported reasoning | 25.1 | 44.4 | Unranked: no TB4.0 (T) | [AA](https://artificialanalysis.ai/models/step-5) |
| muse-ember-1.1 | Max | 29.7 | 54.0 | Unranked: no TB4.0 (T) | [AA](https://artificialanalysis.ai/models/muse-ember-1-1) |
| deepseek-v4.1-flash | Max [1214] | 28.4 | 53.0 | Unranked: no TB4.0 (T) | [AA](https://artificialanalysis.ai/models/deepseek-v4-1-flash) |
| deepseek-v4.1-flash | High [1214] | 26.9 | 52.5 | Unranked: no TB4.0 (T) | [AA](https://artificialanalysis.ai/models/deepseek-v4-1-flash) |

## Remaining unranked IDs

| Exact ID | Status |
|---|---|
| opencode-go/qwen3.8-flash | Exact identity remains unresolved: no matched Artificial Analysis model page was found for qwen3.8-flash. Qwen3.8-Flash-Next (T=25.3, FC2=27.1) is not verified equivalent and is not substituted. |
| opencode-go/longcat-2.5 | No Artificial Analysis TB4.0 or FC2 page located for LongCat-2.5; do not substitute LongCat-2.0. |
| opencode-go/iceman-contributor-free | No reliable identity-linked coding-agent measurement found. |
| opencode-go/subq-savant-1.4-free | No Artificial Analysis TB4.0 or FC2 measurement located for SubQ Savant 1.4 Free. |

Qwen3.8-Flash-Next's result (T=25.3, FC2=27.1) is kept separate from qwen3.8-flash; its page is [here](https://artificialanalysis.ai/models/qwen3-8-flash-next). LongCat-2.0 has no usable FC2 or current TB4.0 composite and is not substituted for LongCat-2.5. Iceman and the retired Crouton ID are provider-specific; no identity inference from codenames is used.

## Upstream-removed console-only Go entries

Meta's [Muse Spark page](https://dev.meta.ai/docs/muse-spark) states that `muse-spark-1.3-contributor` and `muse-spark-1.2-contributor` were removed from Model API and Muse Code pay-as-you-go on **16 December 2026**, and requests to them fail. The live Go model list ([https://opencode.ai/inference/go/v1/models](https://opencode.ai/inference/go/v1/models), 40 entries checked 20 December 2026) omits both IDs, although the console Go tab still shows them with $60 allowances. They are retired from the ranked and provisional tables and from the token report's main rows; the token report lists them separately as console-only stale entries for reconciliation.

| Exact ID | Status |
|---|---|
| opencode-go/muse-spark-1.2-contributor | Upstream-removed 2026-12-16; absent from live Go model list; stale console Go tab row only; not ranked. [Meta notice](https://dev.meta.ai/docs/muse-spark), [live Go API](https://opencode.ai/inference/go/v1/models). |
| opencode-go/muse-spark-1.3-contributor | Upstream-removed 2026-12-16; absent from live Go model list; stale console Go tab row only; not ranked. [Meta notice](https://dev.meta.ai/docs/muse-spark), [live Go API](https://opencode.ai/inference/go/v1/models). |

## Catalog changes and retired IDs since 9 November

The checked [Go usage table](https://opencode.ai/console/go) now displays 31 models: 28 paid and three free. Of these, 29 are serviceable (26 paid + three free); Muse Spark 1.2/1.3 Contributor were removed upstream on 16 December 2026 and are retired as described above. Added Go IDs are GLM-5.4, Qwen4 Max, MiniMax M4, Step 5, Hy4 flash, Muse Ember 1.1, LongCat-2.5, Beam Contributor and SubQ Savant 1.4 Free. Ten former Go IDs are no longer listed and are retired from this ranking: beam-free (replaced by Beam Contributor), crouton-alpha-free, glm-5.2, hy3, hy4-preview, kimi-k2.7-code, longcat-2.0 (replaced by LongCat-2.5), mimo-v2.5, mimo-v2.5-pro and step-5-preview (replaced by Step 5). DeepSeek V4.1 Flash moved to the 1214 checkpoint; its 1017 scores are superseded. Three fast endpoints (deepseek-v4.1-flash-fast, glm-5.3-fast, kimi-k3.1-pro-fast) are absent from the console Go tab but appear in the live [Go model-list API](https://opencode.ai/inference/go/v1/models) with a $20 Go monthly allowance (`go.monthly_usage.go = 20`); they share canonical model capability with the base endpoints and are quantified separately in the token report rather than mixed into the console table. The [token-value report](OpenCode-Go-token-value.md) covers the 29 serviceable console listings, the separate upstream-removed rows, and the separate fast-endpoint rows.

## Effort audit: 31 console Go-tab IDs (two upstream-removed)

D = documented native/provider capability; B = benchmark label observed, but full native enumeration not verified; No = not a distinct supported level in the cited native documentation; ? = unverified, not proven unsupported. D does NOT certify the user's OpenCode Go adapter or account. The OpenCode Go variants column reports exposed catalog/API metadata; it can differ from native provider support and from the setting actually observed by Artificial Analysis. “Reported reasoning” is used whenever the evaluator gives no effort label. Muse Spark Contributor rows are retained here only to document stale console-tab entries: Meta removed both Contributor-mode IDs upstream on 2026-12-16 and the live Go API omits them. The three fast endpoints share the base models' effort sets: deepseek-v4.1-flash-fast has toggle plus low/high/max, glm-5.3-fast has low/high/max, and kimi-k3.1-pro-fast has low/high/max with max default; they are listed in the token report, not as separate capability configurations.

| ID suffix | High | XHigh | Max | OpenCode Go variants | Setting tested in this report | Qualification |
|---|---|---|---|---|---|---|
| kimi-k3 | D | No | D | max | Max | Kimi K3 card lists low/high/max; current Go catalog exposes only max. AA row is labeled Max. Max has T but no FC2, so provisional. |
| gemini-4-argon | D | No | No | low, medium, high | High | Google thinking documentation lists LOW/MEDIUM/HIGH only. AA also reports Medium outside the Go High/XHigh/Max audit scope. |
| qwen3.8-max | ? | D | ? | low, medium, xhigh | XHigh [0902] | Go catalog lists toggle, low/medium/xhigh effort and budget. AA labels the row effort xhigh at the 0902 snapshot; Max is part of the model name, not proof of max effort. |
| grok-4.7 | D | D | No | low, medium, high, xhigh | XHigh, High | Native low/medium/high/xhigh; no max. |
| glm-5.4 | D | No | D | low, high, max | Max (FC2 only), High (FC2 only) | Z.ai docs recommend reasoning_effort max and state text parameters match GLM-5.3 (low/high/max). No TB4.0 score yet. |
| qwen4-max | D | D | No | low, high, xhigh | XHigh | Go catalog lists toggle, low/high/xhigh effort and budget; AA evaluates xhigh. Max is part of the model name, not an effort level. |
| kimi-k3.1-pro | D | No | D | low, high, max | Max | Kimi card lists low/high/max with max default; AA page labels effort max. High is supported but AA has no result for it. |
| minimax-m4 | D | D | D | low, medium, high, xhigh, max | Max (FC2 only), XHigh (FC2 only), High (FC2 only) | MiniMax docs say thinking depth is set with effort and defaults to max; Go catalog lists low..max. No TB4.0 score yet. |
| deepseek-v4-pro | D | =High | D | high, max | Max [0813], High [0813] | DeepSeek API accepts none/low/high/max and maps medium/xhigh to high (alias). Snapshot 0813; no low/none rows are ranked. |
| step-5 | ? | ? | ? | low, medium, high, xhigh, max | Reported reasoning (FC2 only) | Go catalog lists low/medium/high/xhigh/max. AA row has no effort tag, so it is labeled Reported reasoning; exact tested effort mapping is not established. Only FC2 available. |
| gpt-5.6-luna | D | D | D | none, low, medium, high, xhigh, max | Max, XHigh (provisional), High (provisional) | Official OpenAI model documentation; Go catalog exposes none..max. XHigh and High have no FC2 result. |
| glm-5.3 | D | No | D | low, high, max | Max | GLM-5.3 card lists low/high/max. AA also reports Low outside the Go High/XHigh/Max audit scope. |
| hy4 | D | No | No | none, high | Reported reasoning | Tencent Hy4 card accepts reasoning_effort high (default) or no_think; Go catalog lists none/high. AA row is untagged, so the report uses Reported reasoning rather than inferring High. |
| minimax-m3 | ? | ? | ? | thinking toggle | Reported reasoning | MiniMax docs list thinking on/off with no default effort for M3; Go catalog exposes only a toggle. No named High/XHigh/Max split verified. |
| mimo-v2.6-pro | ? | ? | ? | none | Reported reasoning | Reasoning mode measured; Go catalog exposes no named effort options. |
| claude-haiku-5-5 | D | D | D | low, medium, high, xhigh, max | Max, XHigh, High | Anthropic effort documentation documents all levels; Go catalog lists low..max plus toggle. AA also reports Medium/Low outside the Go High/XHigh/Max audit scope. |
| minimax-m3.1-flash | D | D | D | low, medium, high, xhigh, max | Max | MiniMax docs list adjustable effort with default max; Go catalog lists low..max. AA page labels effort max. |
| gpt-6-luna | D | D | D | none, low, medium, high, xhigh, max | Max, XHigh, High | Official OpenAI model documentation; Go catalog exposes none..max. AA also reports Medium/Low/Non-reasoning outside the Go High/XHigh/Max audit scope. |
| qwen3.7-plus | ? | ? | ? | toggle, budget_tokens | Reported reasoning | Go catalog exposes toggle plus token budget, not named effort levels. AA row is untagged; T exists but FC2 is missing. |
| qwen3.8-flash | ? | ? | ? | low, medium, xhigh, toggle, budget_tokens | none | Exact identity and named effort mapping unresolved; no matched AA page. Qwen3.8-Flash-Next is not substituted. |
| glm-5.3-flash | D | No | D | low, high, max | Max | GLM-5.3-Flash card lists low/high/max; AA page now labels its row Max (previously Reported reasoning). |
| longcat-2.5 | ? | ? | ? | toggle | none | Go catalog exposes a thinking toggle only; LongCat docs list no named effort levels. No AA TB4.0/FC2 pair located. |
| mimo-v2.6-flash | ? | ? | ? | none | Reported reasoning | Reasoning mode measured; Go catalog exposes no named effort options. |
| muse-ember-1.1 | D | D | D | minimal, low, medium, high, xhigh, max | Max (FC2 only) | Meta reasoning docs support minimal..max and default Muse Ember to max; Go catalog lists minimal..max. Only FC2 is published. |
| deepseek-v4.1-flash | D | =High | D | low, high, max | Max [1214] (FC2 only), High [1214] (FC2 only) | DeepSeek API accepts none/low/high/max and maps medium/xhigh to high (alias). Snapshot 1214; only FC2 and TB4.1 are published. |
| muse-spark-1.2-contributor | D | D | ? | minimal, low, medium, high, xhigh | none | Retired upstream: Meta's Muse Spark page says Contributor-mode variants were removed from Model API and Muse Code pay-as-you-go on 2026-12-16 and requests to them fail; absent from the live Go model list while still shown in the console Go tab. Go catalog Contributor variants stopped at xhigh; standard-model Max/XHigh are not Contributor endpoints. |
| muse-spark-1.3-contributor | D | D | ? | minimal, low, medium, high, xhigh | none | Retired upstream: Meta's Muse Spark page says Contributor-mode variants were removed on 2026-12-16 and requests fail; absent from the live Go model list while still shown in the console Go tab. Meta reasoning docs list max for standard muse-spark-1.3, but Go Contributor variants stopped at xhigh; no independent Contributor endpoint measurement. |
| hy4-flash | D | No | No | none, high | High | Tencent Hy4 Flash card accepts reasoning_effort high (default) or no_think; Go catalog lists none/high. AA page labels effort high. |
| beam-contributor | ? | ? | ? | low, medium, high, xhigh, max | Reported reasoning | Reflection Beam 1.0 identity; Go catalog lists low..max, but AA evaluator gives no effort, so the report uses Reported reasoning. |
| iceman-contributor-free | ? | ? | ? | none | none | Anonymous/provider-specific; no named effort options in catalog. |
| subq-savant-1.4-free | ? | ? | ? | low, high, max | none | Go catalog lists low/high/max; native provider documentation not verified; no AA evaluation located. |

Effort evidence: [OpenCode Go catalog](https://models.opencode.ai/providers/opencode-go/), [live Go model list](https://opencode.ai/inference/go/v1/models), [Meta Muse Spark](https://dev.meta.ai/docs/muse-spark), [Anthropic Haiku guide](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-haiku-5-5), [GPT-5.6 Luna](https://developers.openai.com/api/docs/models/gpt-5.6-luna), [GPT-6 Luna](https://developers.openai.com/api/docs/models/gpt-6-luna), [DeepSeek API](https://api-docs.deepseek.com/api/create-chat-completion/), [Google Argon guide](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/guides/gemini-4-argon), [Grok reasoning](https://docs.x.ai/developers/model-capabilities/text/reasoning), [GLM-5.4 guide](https://docs.z.ai/guides/llm/glm-5.4), [GLM-5.3 card](https://huggingface.co/zai-org/GLM-5.3), [GLM-5.3-Flash card](https://huggingface.co/zai-org/GLM-5.3-Flash/blob/main/README.md?code=true), [MiniMax API guide](https://platform.minimax.io/docs/guides/text-generation), [Kimi K3](https://huggingface.co/moonshotai/Kimi-K3), [Kimi K3.1 Pro](https://huggingface.co/moonshotai/Kimi-K3.1-Pro/blob/main/README.md), [Tencent Hy4](https://huggingface.co/tencent/Hy4), [Tencent Hy4 flash](https://huggingface.co/tencent/Hy4-flash), [Meta reasoning](https://dev.meta.ai/docs/reasoning), [Step guide](https://platform.stepfun.ai/cookbook/step-5-reasoning), [LongCat API docs](https://longcat.chat/platform/docs).

Supported but unscored or out-of-scope settings include Medium and Low AA rows for several original Go models where this report retains the High/XHigh/Max audit scope (for example Gemini 4 Argon Medium, Claude Haiku Medium/Low, GPT-6 Luna Medium/Low/Non-reasoning, GLM-5.3 Low); GLM-5.3 High, GLM-5.3-Flash High, GLM-5.4 Low, Kimi K3.1 Pro High, Hy4 no_think, Muse Ember non-Max settings and Qwen4 Max Low/High not separately ranked; Kimi K3's Low AA row is not exposed by the current Go catalog (max only). The retired Muse Spark Contributor variants and the separately quantified fast endpoints have no independent capability rows here. I do not infer missing effort deltas from another family or assume that more thinking always improves a score.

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

“Extra high” is normalized to XHigh. The user's claude-sonnet-5.5 label maps to Anthropic's canonical claude-sonnet-5-5 ID. Medium is added only for the seven requested comparator models; this does not extend the original Go audit to Medium.

[Google's thinking documentation](https://firebase.google.com/docs/ai-logic/thinking) lists Medium and High for Gemini 3.8 Flash; Medium is its default. [OpenAI's Terra model page](https://developers.openai.com/api/docs/models/gpt-6.1-terra) documents all four requested settings and requires Responses API for tool calling. [Anthropic's effort documentation](https://platform.claude.com/docs/en/build-with-claude/effort) supports all four requested Sonnet settings; XHigh and Max require adaptive thinking rather than between_tools.

[OpenAI's Sol documentation](https://developers.openai.com/api/docs/models/gpt-6.1-sol) and [Astra documentation](https://developers.openai.com/api/docs/models/gpt-6-astra) explicitly support Medium, High, XHigh and Max. Sol tool calling requires Responses API. Anthropic's effort page documents all four for Opus 5.5 and Fable 5.1; Opus defaults to Medium and always uses adaptive thinking, while Fable defaults to High. Canonical IDs use claude-opus-5-5 and claude-fable-5-1. All seven comparator models remain absent from the checked Go catalog; direct-provider support does not establish Go access.

AA labels the Sonnet, Opus and Fable comparator measurements **Default Fallback**. Anthropic's [fallback documentation](https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback) explains that declined requests may be retried on a recommended fallback model. Thus these are measurements of that configured service, not proof of primary-model-only performance. Fallback frequency and its score contribution were not available in the comparison table; no adjustment is invented. Matching this policy matters when reproducing the results.

## ELO and real-session evidence

Arena.ai leaderboard pages returned a Cloudflare challenge when checked on 20 December 2026, so this update makes no claim of a newer Arena snapshot. The dated snapshot values below are retained from the previous report strictly as historical cross-checks outside the score; they do not cover the December releases.

For the four comparator additions at the 8 November snapshot, WebDev reported Max settings: Opus 5.5 1818±12 (rank 1), Astra 1767±9 (rank 4), Fable 5.1 1744±8 (rank 5), and Sol 6.1 1743±10 (rank 6). Their Agent Arena Code ranks were 1, 4, 5 and 7 respectively. These corroborated Opus's strong standing, but Fable's web-development preference was better than its position in the chosen coding composite. Task mix and harness differences remain unresolved; no ELO-to-pass-rate conversion is applied. The Arena pages do not establish results for every requested effort. [WebDev](https://arena.ai/leaderboard/code/webdev), [Agent Code](https://arena.ai/leaderboard/agent/code).

The 8 November snapshot also placed Sonnet 5.5 XHigh at 1773±10 (rank 2) on WebDev; Agent Arena Code placed Sonnet Max second and Terra Max sixth. These are different settings and evaluation systems; no Sonnet Max ELO is inferred from XHigh.

WebDev Arena's 6 November 2026 snapshot reported: Kimi K3.1 Pro Max 1684±10, Gemini Argon High 1683±10, DeepSeek Flash 1017 Max 1665±7, MiMo 2.6 Flash 1636±8, Hy4-preview 1631±10, MiMo 2.6 Pro 1624±8, GLM-5.3 Max 1621±7, Haiku High 1592±9 and Luna 6 Max 1578±6. These overlapping intervals do not establish a unique order. This measures web-development preference and is used as a cross-check, not converted into an accuracy percentage.

Agent Arena Code's 4 November snapshot placed Argon High 11th, Hy4 13th, Kimi K3.1 Pro Max 14th, DeepSeek Flash 1017 Max 16th, Haiku High 17th and Luna 6 Max 22nd among its full model pool. Its real-session signals are not ELO or randomized repository pass rates. User task mix, infrastructure and selection can influence them.

The two Arena sources support a broad top group, but they do not justify replacing the lower-scoring terminal measurements for older GLM/Kimi models. Their disagreement is retained, not averaged away.

## Older coding benchmarks and version bridges

[GLM-5.3's vendor table](https://huggingface.co/zai-org/GLM-5.3) reports TB2.1/TB3 pairs: GLM-5.3 88.2/28.3; GLM-5.2 81.0/4.6; Kimi K3 88.3/17.4. Even similar TB2.1 scores can lead to very different harder-benchmark scores. These vendor harness runs are not interchangeable with AA's mini-swe-agent results.

[LongCat's report](https://longcat.ai/blog/longcat-2.0/) gives TB2.1 70.8 and SWE-bench Pro 59.5; [Tencent's Hy3 card](https://huggingface.co/tencent/Hy3) gives SWE-bench Verified 78.0 and Pro 57.9; [GLM-5.2's card](https://huggingface.co/zai-org/GLM-5.2) gives Pro 62.1. They are useful evidence of coding capability but vendor-reported, with different protocols and no matched effort-controlled bridge to FC2 established here.

[Kimi K3.1 Pro's card](https://huggingface.co/moonshotai/Kimi-K3.1-Pro/blob/main/README.md) reports TB4 65.7 and DeepSWE v1.1 75.5 at its documented Max evaluation setting. AA's independently measured TB4 is 67.2; I retain each source's own number instead of blending them.

[Terminal-Bench maintainers](https://www.tbench.ai/news/terminal-bench-4-0) describe resource recalibration, task fixes and removals between versions. Consequently, a single overlapping model does not establish a conversion ratio. Artificial Analysis's TB4.1 uses updated verifiers on the same 66 tasks; because scores move across the two versions, this report records TB4.1 only as context and does not substitute it for TB4.0. No numerical SWE-Pro→FC2 or TB2.1→TB4 extrapolation is applied in this report. The calibrated FC2/TB4 bridge above is the only applied equivalency, and its weak predictive power is disclosed.

## Practical choices

- Expanded-list capability shortlist: Opus 5.5 Max, Sonnet 5.5 Max and Opus XHigh with the evaluated fallback policies, plus Astra Max/XHigh. Opus Max's composite lead over Sonnet Max is 1.4 points; task-level confidence intervals are unavailable. Sonnet has stronger TB4 (63.6 versus 59.6), while Opus has stronger FC2 (46.9 versus 41.9). Their order reverses when repository weight falls below about 44%.
- Astra XHigh is a useful alternative to Max: composite 48.7 versus 49.1, with TB4 higher at XHigh (59.6 versus 59.1) but FC2 lower (41.4 versus 42.4). This small difference does not establish a reliable Max advantage.
- Sol High/XHigh are useful candidates for routine complex work; Max reaches 46.8 versus Astra Max's 49.1. Sol's listed token prices are one-fifth Astra's ($2/$10 versus $10/$50 per million input/output tokens), but thinking volume and retries determine actual cost per accepted change. [Sol pricing](https://developers.openai.com/api/docs/models/gpt-6.1-sol), [Astra pricing](https://developers.openai.com/api/docs/models/gpt-6-astra).
- Fable 5.1 XHigh outperforms Max on both collected coding benchmarks in this retained comparator (55.1/35.5 versus 52.0/31.4 for TB4/FC2). Prefer XHigh as the first Fable setting to trial for this workload; do not impose a monotonic effort uplift. This measured reversal is not proof that Max is worse on every task.
- Terra High is a sensible starting setting for a local trial: 39.3 composite versus 40.7 at XHigh, with FC2 slightly higher at High (37.5 versus 36.9). Use Max when its larger measured improvement justifies additional resource use. These are capability recommendations, not measured cost-per-solved-task guarantees.
- Gemini 3.8 Flash High improves FC2 over Medium (18.7 versus 16.5) with unchanged TB4 (19.7); neither setting enters the top tier of this expanded evidence set.
- Among current Go listings, Kimi K3.1 Pro Max leads the measured composite (42.2; TB4 67.2) and Gemini 4 Argon High is second (38.3; TB4 57.1). Qwen4 Max XHigh (35.3; 48.5/26.5) and Claude Haiku 5.5 Max (34.1; 32.8/34.9) are the next strongest measured Go options, with Hy4 (33.7; 37.4/31.2) close behind.
- Repository fixes, tests and code maintenance: Claude Haiku 5.5 Max or XHigh are strong candidates from the current FC2 measurements (34.9 and 29.9; High 23.2). High offers lower-cost, shorter runs; the measured FC2 progression is 23.2→29.9→34.9, not a fabricated uplift.
- New Go models without TB4.0 are kept visible rather than ranked: MiniMax M4 (FC2 Max 32.9, XHigh 30.1, High 28.1), Muse Ember 1.1 (29.7), DeepSeek V4.1 Flash 1214 (28.4/26.9) and GLM-5.4 (28.2/24.3) show competitive FC2 numbers, while Step 5 reports 25.1. Do not infer their T or composite from FC2 alone; TB4.1 context is listed separately in the unranked table. Hy4 flash High is measured (17.2 TB4 / 20.0 FC2 → 18.9 composite).
- Go throughput/value: among serviceable console Go listings, Hy4 flash leads output token equivalents (355.87M under its $100 Go monthly allowance at $0.281/M output), followed by MiMo-V2.6-Flash (214.29M), Muse Ember 1.1 (171.43M), DeepSeek V4.1 Flash 1214 off-peak (166.67M), GLM-5.3-Flash (120M), GLM-5.3 (45.45M at the current $200 allowance), Qwen3.7 Plus ≤256K (37.5M), MiniMax M3.1 Flash (33.33M), Step 5 (22.22M), Kimi K3.1 Pro (6M at the current $60 allowance) and Gemini 4 Argon (0.75M at its undiscounted $20/M output rate). The live-API fast endpoints are quantified separately (16.67M output for DeepSeek Fast off-peak; 2.27M GLM-5.3 Fast; 1M Kimi K3.1 Pro Fast). Capability alone is not a cost ranking; see the [token-value report](OpenCode-Go-token-value.md). The stale console Muse Spark rows are excluded because upstream removed them on 2026-12-16.
- Hy4 is a promising newly measured option; preserve the difference between Hy4 (Reported reasoning; 37.4/31.2) and Hy4 flash (High; 17.2/20.0).
- GPT-6 Luna Max is useful for constrained tasks, but its 25.2 FC2 / 12.6 TB4 split argues against treating it as the strongest autonomous terminal agent. Its XHigh vs High FC2 result is slightly lower (18.4 versus 18.6), a reminder that effort is not guaranteed monotonic.
- Qwen4 Max XHigh is the highest-ranked newly added Go model (35.3) and has both TB4.0 and FC2; its 48.5 TB4 and 26.5 FC2 put it below Kimi K3.1 Pro and Gemini 4 Argon on the chosen composite. GLM-5.3 Max (29.7; 41.9/21.6) and Qwen3.8 Max XHigh [0902] (29.7; 38.9/23.6) tie on unrounded score and are separated here by model-ID ordering only.
- Muse Spark 1.2/1.3 Contributor are not current options: Meta removed both Contributor-mode IDs from Model API and Muse Code pay-as-you-go on 2026-12-16, requests fail, and the live Go model list omits them even though the console tab still shows stale rows. For the unranked free models, run small representative tasks before assigning them unattended work.

The [console Go usage tab](https://opencode.ai/console/go) lists base Go monthly denominators of $100 for DeepSeek V4.1 Flash 1214 and Hy4 flash, $200 for GLM-5.3, $60 for Kimi K3.1 Pro, Hy4, GLM-5.3-Flash, MiMo-V2.6-Flash and several other models, and $15 for Claude Haiku, GPT-6 Luna and many others; the [live Go model-list API](https://opencode.ai/inference/go/v1/models) additionally publishes $20 Go allowances for the three fast endpoints. At listed base output rates, 1M output tokens alone would use approximately 0.6% of DeepSeek V4.1 Flash 1214's $100 off-peak denominator, 0.281% of Hy4 flash's, 0.83% of GLM-5.3-Flash's, 16.7% of Kimi K3.1 Pro's $60 denominator, 2.2% of GLM-5.3's $200 denominator, and 133% of Gemini 4 Argon's $15 denominator at its current $20/M output rate. Inputs, caching, longer contexts, DeepSeek peak pricing and reasoning-token volume change actual consumption. This is arithmetic from current public plan terms, not a measured cost per solved task.

To choose among near-ties, run the same small set of your repository bugs, multi-file changes and build/test tasks with pinned model checkpoints and settings. Judge tests passed, required corrections, elapsed time and allowance consumed per accepted change. The public tables are a shortlist, not a substitute for those task-specific results.
