# Provisional and unranked

[Back to rankings](../AgenticModels-ranking.md) · [Methods](methods.md) · [Changes](changes.md)

## Provisional estimates for missing FC2 results

These rows are sorted by estimated C, separately from measured ranks. Their ranges overlap heavily. The fit's positive intercept gives low-T models nonzero estimated repository scores; those estimates are a population-level prior, not newly discovered benchmark results. Do not conclude that these models beat Beam or each other from the point estimates alone. All fifteen use the frozen TB4.1 bridge from 20 December 2026: the original four (Kimi K3 Max, GPT-5.6 Luna XHigh/High, Qwen3.7 Plus) plus GPT-5.6 Sol at all five requested levels (Artificial Analysis publishes TB4.1 but no FC2 at any level), GPT-5.6 Terra at Low/Medium/High/XHigh (FC2 published only at Max, which is measured in the [ranking table](../AgenticModels-ranking.md)), and GPT-5.6 Luna Medium/Low. None of the fifteen has a published Intelligence Index v5.1 score. GPT-OSS 120B Low is not here: Artificial Analysis publishes no TB4.1 for it either, so it is unranked (see below).

| Model ID suffix | Configuration | Observed T: TB4.1 | Estimated F | AA Intelligence Index v5.1 | Estimated C | Approx. 90% conditional C interval | Evidence |
|---|---|---:|---:|---:|---:|---:|---|
| gpt-5.6-sol† | Max | 39.9 | 27.8 | — | 32.6 | 26.0–39.3 | [AA](https://artificialanalysis.ai/models/gpt-5-6-sol) |
| gpt-5.6-sol† | XHigh | 25.3 | 22.8 | — | 23.8 | 17.1–30.5 | [AA](https://artificialanalysis.ai/models/gpt-5-6-sol-xhigh) |
| gpt-5.6-sol† | High | 21.2 | 21.3 | — | 21.3 | 14.5–28.0 | [AA](https://artificialanalysis.ai/models/gpt-5-6-sol-high) |
| gpt-5.6-sol† | Medium | 14.6 | 19.1 | — | 17.3 | 10.5–24.1 | [AA](https://artificialanalysis.ai/models/gpt-5-6-sol-medium) |
| kimi-k3 | Max | 12.6 | 18.4 | — | 16.1 | 9.2–22.9 | [AA](https://artificialanalysis.ai/models/kimi-k3) |
| gpt-5.6-terra† | XHigh | 10.1 | 17.5 | — | 14.5 | 7.7–21.4 | [AA](https://artificialanalysis.ai/models/gpt-5-6-terra-xhigh) |
| gpt-5.6-luna | XHigh | 3.5 | 15.2 | — | 10.5 | 3.5–17.5 | [AA](https://artificialanalysis.ai/models/gpt-5-6-luna) |
| gpt-5.6-luna | High | 2.5 | 14.9 | — | 9.9 | 2.9–16.9 | [AA](https://artificialanalysis.ai/models/gpt-5-6-luna) |
| gpt-5.6-terra† | High | 1.5 | 14.5 | — | 9.3 | 2.3–16.4 | [AA](https://artificialanalysis.ai/models/gpt-5-6-terra-high) |
| gpt-5.6-terra† | Low | 1.5 | 14.5 | — | 9.3 | 2.3–16.4 | [AA](https://artificialanalysis.ai/models/gpt-5-6-terra-low) |
| gpt-5.6-sol† | Low | 1.0 | 14.3 | — | 9.0 | 2.0–16.1 | [AA](https://artificialanalysis.ai/models/gpt-5-6-sol-low) |
| gpt-5.6-terra† | Medium | 1.0 | 14.3 | — | 9.0 | 2.0–16.1 | [AA](https://artificialanalysis.ai/models/gpt-5-6-terra-medium) |
| qwen3.7-plus | Reported reasoning | 1.0 | 14.3 | — | 9.0 | 2.0–16.1 | [AA](https://artificialanalysis.ai/models/qwen3-7-plus) |
| gpt-5.6-luna | Medium | 0.5 | 14.2 | — | 8.7 | 1.6–15.8 | [AA](https://artificialanalysis.ai/models/gpt-5-6-luna-medium) |
| gpt-5.6-luna | Low | 0.0 | 14.0 | — | 8.4 | 1.3–15.5 | [AA](https://artificialanalysis.ai/models/gpt-5-6-luna-low) |

The previous standard-model Muse Spark 1.2/1.3 Contributor proxy rows are no longer ranked: Meta's [Muse Spark page](https://dev.meta.ai/docs/muse-spark) states that Contributor-mode variants were removed from Model API and Muse Code pay-as-you-go on 16 December 2026 and requests to them fail. The live Go model list omits both IDs while the console tab still shows them (see below). Standard Muse Spark 1.3 is not in this report's scope and is not a calibration pair in the TB4.1 fit; it appears only in the legacy TB4.0 calibration.

## Remaining unranked IDs

| Exact ID | Status |
|---|---|
| opencode-go/qwen3.8-flash | Exact identity remains unresolved: no matched Artificial Analysis model page was found for qwen3.8-flash. Qwen3.8-Flash-Next (TB4.1=24.2, FC2=27.1) is not verified equivalent and is not substituted. |
| opencode-go/longcat-2.5 | No Artificial Analysis TB4.1 or FC2 page located for LongCat-2.5; do not substitute LongCat-2.0. |
| opencode-go/iceman-contributor-free | No reliable identity-linked coding-agent measurement found. |
| opencode-go/subq-savant-1.4-free | No Artificial Analysis TB4.1 or FC2 measurement located for SubQ Savant 1.4 Free. |
| gpt-oss-120b (Low) | Artificial Analysis publishes a Low record with no TB4.1, FC2 or Intelligence Index v5.1 value (checked 21 December 2026), so Low is unranked; the High record (TB4.1 0.0, FC2 0.0) is ranked. |
| gpt-6-terra | No matched Artificial Analysis model page located (AA sitemap and OpenAI creator page checked 21 December 2026; `/api/docs/models/gpt-6-terra` returned 404). The statement lists Low/Medium/High/XHigh/Max, but with no TB4.1/FC2/II measurement it is unranked. GPT-6.1 Terra is a distinct, ranked release and is not substituted. |
| swe-2-flash | Devin/Cognition: no Artificial Analysis model page located (checked 21 December 2026). [Cognition's vendor report](https://cognition.ai/blog/swe-2-flash) (4 November 2026) gives TB4.0 20.0 and FC2 24.0 on the vendor's harness; TB4.0 is legacy history in this report and is not AA TB4.1, so no composite is ranked. The vendor describes a single reported configuration with no selectable reasoning levels. |
| ripple-65b-preview | RicursiveAI: no Artificial Analysis model page located (checked 21 December 2026) and the vendor site timed out the same day, so no TB4.1/FC2/II measurement or reasoning-level enumeration could be verified; unranked. |
| antigravity-orchestrator | Antigravity Orchestrator is a model selection, not a model: Planner = Gemini 4 Neon (High), Executor = Gemini Helium (High), both ranked separately in the [ranking table](../AgenticModels-ranking.md). No benchmark of the combined selection was located on Artificial Analysis (checked 21 December 2026), so no combined score is invented. |

Qwen3.8-Flash-Next's result (TB4.1=24.2, FC2=27.1) is kept separate from qwen3.8-flash; its page is [here](https://artificialanalysis.ai/models/qwen3-8-flash-next). LongCat-2.0 has no usable FC2 or current TB4.1 composite and is not substituted for LongCat-2.5. Iceman and the retired Crouton ID are provider-specific; no identity inference from codenames is used.

## Upstream-removed console-only Go entries

Meta's [Muse Spark page](https://dev.meta.ai/docs/muse-spark) states that `muse-spark-1.3-contributor` and `muse-spark-1.2-contributor` were removed from Model API and Muse Code pay-as-you-go on **16 December 2026**, and requests to them fail. The live Go model list ([https://opencode.ai/inference/go/v1/models](https://opencode.ai/inference/go/v1/models), 40 entries checked 21 December 2026, ids unchanged from 20 December) omits both IDs, although the console Go tab still shows them with $60 allowances. They are retired from the ranked and provisional tables and from the token report's main rows; the token report lists them separately as console-only stale entries for reconciliation.

| Exact ID | Status |
|---|---|
| opencode-go/muse-spark-1.2-contributor | Upstream-removed 2026-12-16; absent from live Go model list; stale console Go tab row only; not ranked. [Meta notice](https://dev.meta.ai/docs/muse-spark), [live Go API](https://opencode.ai/inference/go/v1/models). |
| opencode-go/muse-spark-1.3-contributor | Upstream-removed 2026-12-16; absent from live Go model list; stale console Go tab row only; not ranked. [Meta notice](https://dev.meta.ai/docs/muse-spark), [live Go API](https://opencode.ai/inference/go/v1/models). |
