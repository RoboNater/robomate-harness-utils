# Agentic Models agentic-coding evidence audit

Updated: 21 December 2026 (America/New_York). Original evidence snapshot: 8 November 2026; previous update: 20 December 2026. Scope: the 31 console Go usage-limit rows checked on 20 December 2026, comprising 29 serviceable listings (26 paid and three free) plus two Muse Spark Contributor entries that Meta removed upstream on 16 December 2026 (retired and recorded separately), plus the three live-model-list fast endpoints quantified separately in the token report, the seven external comparator models from the 20 December update, and the additional non-Go models added on 21 December 2026 (25 distinct comparator model IDs are now ranked or provisional; four further statement models/selections with no Artificial Analysis measurement are recorded unranked below). Public-source research only; no paid model calls or local coding trials were performed.

**Method change (20 December 2026):** T is now Artificial Analysis Terminal-Bench 4.1. Terminal-Bench 4.0 is marked Legacy and new releases are no longer scored on it. TB4.1 keeps TB4.0's 66 tasks, instructions, environments, harness and repeats and changes only the task verifiers. Across the 106 configurations with both scores (21 December 2026), TB4.1 minus TB4.0 averaged +0.18 points (SD 0.77; range −2.6 to +2.1; Pearson r 0.9995). The FC2-from-T bridge was refit on TB4.1, and each row's TB4.0 score is kept as a legacy column.

**Reporting addition (21 December 2026):** Artificial Analysis Intelligence Index v5.1 is now reported per configuration in the AA II v5.1 column where Artificial Analysis publishes it (“—” otherwise; 76 of the 112 measured configurations have a value, and none of the 15 provisional configurations does). It is shown alongside T and F only and is not used in C, which remains 0.40·T + 0.60·F. Four statement models/selections with no matched Artificial Analysis TB4.1/FC2 measurement (GPT-6 Terra, SWE-2 Flash, Ripple 65B Preview, and the Antigravity Orchestrator selection) are recorded unranked rather than scored.

## What the evidence supports

GPT-6.2 Astra XHigh leads the measured composite at 55.9 (TB4.1 66.2 / FC2 49.0), followed by GPT-6.3 Astra Max at 55.5 and GPT-6.3 Astra Persistent at 54.3; Claude Fable 5.2 Max (Default Fallback) is next at 53.9. Fable 5.2 High has the highest collected FC2 result (49.1); Kimi K3.1 Pro still has the highest collected TB4.1 result (68.2). The highest published Intelligence Index v5.1 values are Fable 5.2 Max (61.6) and GPT-6.3 Astra Max (61.5), but II does not enter C. Claude Opus 5.5 Max (Default Fallback) remains the highest retained comparator from the 20 December update at 51.8. Among the current Go listings, Kimi K3.1 Pro Max (42.6) leads the measured composite, MiniMax M4 Max is a close second (42.2), Muse Ember 1.1 Max is next (39.4), and Claude Haiku 5.5 Max has the strongest measured FC2 result (34.9). These point ranks depend on task weighting and do not establish statistical superiority.

All 31 IDs in the current Go usage-limit table are present in the [OpenCode model catalog](https://models.opencode.ai/providers/opencode-go/). Catalog presence establishes listing, not account entitlement, endpoint quality, or supported named variants. [OpenCode's model documentation](https://opencode.ai/docs/models) says variants come from current catalog metadata and unknown variants fail. I did not authenticate to the user's live catalog, so no row below claims end-to-end verification that OpenCode Go forwards a particular effort correctly.

The refreshed audit yields 112 measured configurations (37 Go + 75 external comparator) and 15 T-only provisional configurations; the 21 December additions contribute 53 measured and 11 provisional configurations, and the retained rows' T and F values were re-read unchanged on 21 December. Four more serviceable Go model IDs have no defensible composite, and two console-only Muse Spark Contributor IDs were removed upstream on 16 December 2026 and are retired. Supported but unmeasured or out-of-scope settings remain unscored. Added comparator models remain separate from Go listings: none of the 25 comparator IDs appears in the checked public Go catalog or in the live Go model list (40 entries, rechecked 21 December 2026), and no opencode-go/ IDs are invented for them.

## Scoring and uncertainty

Let T be Artificial Analysis Terminal-Bench 4.1 and F be Artificial Analysis FrontierCode 2.0, both expressed on their published 0–100 scales. Define the analyst-selected score C = 0.40 T + 0.60 F. This emphasizes repository changes while retaining terminal execution. C is an index, not an observed benchmark, a universal capability percentage, or a probability of solving your task. Different task priorities change the ranking.

[TB4.1 methodology](https://artificialanalysis.ai/evaluations/terminalbench-4-1): the 66 tasks, instructions and agent environments of TB4.0 with updated verifiers, mini-swe-agent, three repeats per task, pass@1 averaged across repeats. [FC2 methodology](https://artificialanalysis.ai/evaluations/frontiercode-2-0): 132 private repository tasks, Stirrup harness, three repeats, rubric grading with blocking checks and a GPT-6 Luna medium judge. FC2's published score is not simply a binary resolution percentage. Publicly reported results do not make its private task set public.

The direct-result range below varies the FC weight from 40% to 80%. It is preference sensitivity, NOT a statistical confidence interval. Task-level outcomes were unavailable, so I do not manufacture confidence intervals from aggregate percentages or treat repeated trials as independent tasks. Close point-score ranks are not statistically established. Exact unrounded-score ties are ordered deterministically by model ID and effort for listing.

Artificial Analysis marks [Terminal-Bench 4.0](https://artificialanalysis.ai/evaluations/terminalbench-4-0) Legacy and displays Terminal-Bench 4.1 in comparison tables. This report therefore uses TB4.1 for T in every row, read from the model pages with a 21 December 2026 snapshot date. TB4.0 appears only as a legacy history column; the two versions are never mixed within one score. No newer Terminal-Bench or FrontierCode version is published by Artificial Analysis, so no newer-benchmark substitution arises in this update: where FC2 is missing the row is provisional under the frozen-fit rule below, and where TB4.1 is missing the row is unranked.

The AA II v5.1 column reports Artificial Analysis [Intelligence Index v5.1](https://artificialanalysis.ai/evaluations/artificial-analysis-intelligence-index) from the same record as T and F for that configuration, where published. It is a general intelligence aggregate, is reported alongside T and F only, and does not enter C.

Cross-benchmark estimates use the TB4.1 overlap fit below and have approximate 90% regression prediction intervals. They exclude endpoint, snapshot, benchmark-selection and transport uncertainty. Unpinned DeepSeek/Qwen snapshots and the retired Muse standard-to-Contributor proxy mappings carry additional uncertainty. Rounded source inputs (e.g., 0%, 1%, 2%, 25%, 33%) retain the source's limited precision; 0 is not proof of zero general coding ability.

## Ranked measured configurations

Rank is within the 112 measured configurations (37 Go + 75 external comparator). Go suffixes retain the opencode-go/ prefix in the evidence JSON; † marks an external comparator with no verified Go listing. “Reported reasoning” marks a configuration where the evaluator supplies no effort label. Sonnet, Opus and Fable (5.1 and 5.2) comparator rows preserve AA's Default Fallback evaluation label. Each F link points to the Artificial Analysis release page; per-effort metadata in that page's data supplies the TB4.1, FC2 and Intelligence Index v5.1 values used here (snapshot 21 December 2026). “—” in the AA II v5.1 column means Artificial Analysis publishes no v5.1 score for that configuration; II is never used in C. The legacy TB4.0 column is history only and is not used in C; “—” there marks the 21 measured configurations that never received a TB4.0 score.

| Rank | Model ID suffix / comparator† | Effort / evaluated identity | T: TB4.1 | F: FC2 | AA Intelligence Index v5.1 | C | Weight-sensitivity range | TB4.0 (legacy) |
|---:|---|---|---:|---:|---:|---:|---:|---:|
| 1 | gpt-6.2-astra† | XHigh | 66.2 | [49.0](https://artificialanalysis.ai/models/gpt-6-2-astra-xhigh) | — | 55.9 | 52.4–59.3 | 64.1 |
| 2 | gpt-6.3-astra† | Max | 66.2 | [48.4](https://artificialanalysis.ai/models/gpt-6-3-astra) | 61.5 | 55.5 | 52.0–59.1 | — |
| 3 | gpt-6.3-astra† | Persistent | 63.6 | [48.1](https://artificialanalysis.ai/models/gpt-6-3-astra-persistent) | — | 54.3 | 51.2–57.4 | — |
| 4 | claude-fable-5-2† | Max (Default Fallback) | 61.6 | [48.8](https://artificialanalysis.ai/models/claude-fable-5-2) | 61.6 | 53.9 | 51.4–56.5 | 59.6 |
| 5 | claude-fable-5-2† | High (Default Fallback) | 60.1 | [49.1](https://artificialanalysis.ai/models/claude-fable-5-2-high) | 58.1 | 53.5 | 51.3–55.7 | 59.6 |
| 6 | gpt-6.3-astra† | XHigh | 66.7 | [44.6](https://artificialanalysis.ai/models/gpt-6-3-astra-xhigh) | 58.9 | 53.4 | 49.0–57.9 | — |
| 7 | claude-fable-5-2† | XHigh (Default Fallback) | 61.6 | [47.6](https://artificialanalysis.ai/models/claude-fable-5-2-xhigh) | 59.0 | 53.2 | 50.4–56.0 | 61.6 |
| 8 | gpt-6.2-astra† | High | 62.1 | [47.1](https://artificialanalysis.ai/models/gpt-6-2-astra-high) | — | 53.1 | 50.1–56.1 | 60.1 |
| 9 | gpt-6.2-astra† | Max | 64.6 | [45.4](https://artificialanalysis.ai/models/gpt-6-2-astra) | — | 53.1 | 49.2–56.9 | 64.1 |
| 10 | gemini-4-neon† | XHigh | 65.2 | [44.4](https://artificialanalysis.ai/models/gemini-4-neon) | 59.1 | 52.7 | 48.6–56.9 | 63.6 |
| 11 | gpt-6.3-astra† | High | 64.1 | [45.0](https://artificialanalysis.ai/models/gpt-6-3-astra-high) | 57.6 | 52.6 | 48.8–56.5 | — |
| 12 | claude-opus-5-5† | Max (Default Fallback) | 59.1 | [46.9](https://artificialanalysis.ai/models/claude-opus-5-5) | 55.1 | 51.8 | 49.3–54.2 | 59.6 |
| 13 | gpt-6.2-astra† | Medium | 59.1 | [46.6](https://artificialanalysis.ai/models/gpt-6-2-astra-medium) | — | 51.6 | 49.1–54.1 | 58.6 |
| 14 | gemini-4-neon† | High | 63.6 | [43.3](https://artificialanalysis.ai/models/gemini-4-neon-high) | 56.8 | 51.4 | 47.4–55.5 | 61.6 |
| 15 | claude-sonnet-5-5† | Max (Default Fallback) | 65.2 | [41.9](https://artificialanalysis.ai/models/claude-sonnet-5-5) | 52.0 | 51.2 | 46.6–55.9 | 63.6 |
| 16 | gpt-6.3-astra† | Medium | 60.6 | [44.8](https://artificialanalysis.ai/models/gpt-6-3-astra-medium) | 53.7 | 51.1 | 48.0–54.3 | — |
| 17 | gemini-4-carbon† | High | 66.2 | [40.6](https://artificialanalysis.ai/models/gemini-4-carbon) | 55.1 | 50.8 | 45.7–56.0 | 65.2 |
| 18 | gpt-6.2-sol† | Max | 60.1 | [44.4](https://artificialanalysis.ai/models/gpt-6-2-sol) | 53.8 | 50.7 | 47.5–53.8 | 60.1 |
| 19 | claude-opus-5-5† | XHigh (Default Fallback) | 59.6 | [44.2](https://artificialanalysis.ai/models/claude-opus-5-5-xhigh) | 53.6 | 50.4 | 47.3–53.4 | 59.6 |
| 20 | gpt-6-astra† | Max | 59.1 | [42.4](https://artificialanalysis.ai/models/gpt-6-astra) | — | 49.1 | 45.7–52.4 | 59.1 |
| 21 | gpt-6-astra† | XHigh | 60.1 | [41.4](https://artificialanalysis.ai/models/gpt-6-astra-xhigh) | — | 48.9 | 45.1–52.6 | 59.6 |
| 22 | gemini-helium† | XHigh | 61.6 | [40.2](https://artificialanalysis.ai/models/gemini-helium) | 54.8 | 48.8 | 44.5–53.0 | — |
| 23 | gemini-4-carbon† | Medium | 61.6 | [39.5](https://artificialanalysis.ai/models/gemini-4-carbon-medium) | 53.4 | 48.3 | 43.9–52.8 | 60.6 |
| 24 | gpt-6.1-terra† | Max | 56.6 | [42.1](https://artificialanalysis.ai/models/gpt-6-1-terra) | 47.0 | 47.9 | 45.0–50.8 | 55.6 |
| 25 | gpt-6.2-sol† | XHigh | 55.1 | [42.8](https://artificialanalysis.ai/models/gpt-6-2-sol-xhigh) | 51.8 | 47.7 | 45.3–50.2 | 56.1 |
| 26 | gpt-6.2-sol† | High | 58.1 | [40.2](https://artificialanalysis.ai/models/gpt-6-2-sol-high) | 51.1 | 47.4 | 43.8–50.9 | 58.6 |
| 27 | gpt-6.1-sol† | Max | 56.6 | [40.6](https://artificialanalysis.ai/models/gpt-6-1-sol) | — | 47.0 | 43.8–50.2 | 56.1 |
| 28 | claude-fable-5-2† | Medium (Default Fallback) | 54.5 | [41.3](https://artificialanalysis.ai/models/claude-fable-5-2-medium) | 53.5 | 46.6 | 43.9–49.2 | 55.1 |
| 29 | gpt-6.2-sol† | Medium | 53.5 | [41.4](https://artificialanalysis.ai/models/gpt-6-2-sol-medium) | 47.9 | 46.2 | 43.8–48.7 | 56.1 |
| 30 | gpt-6-astra† | High | 54.5 | [40.1](https://artificialanalysis.ai/models/gpt-6-astra-high) | — | 45.9 | 43.0–48.7 | 54.0 |
| 31 | gemini-helium† | High | 58.1 | [37.1](https://artificialanalysis.ai/models/gemini-helium-high) | 49.8 | 45.5 | 41.3–49.7 | — |
| 32 | gemini-4-hydrogen† | XHigh | 55.1 | [39.0](https://artificialanalysis.ai/models/gemini-4-hydrogen) | 49.9 | 45.4 | 42.2–48.7 | 53.5 |
| 33 | claude-fable-5-2† | Low (Default Fallback) | 54.5 | [38.4](https://artificialanalysis.ai/models/claude-fable-5-2-low) | 50.6 | 44.8 | 41.6–48.1 | 54.5 |
| 34 | gpt-6.1-sol† | XHigh | 53.5 | [38.5](https://artificialanalysis.ai/models/gpt-6-1-sol-xhigh) | — | 44.5 | 41.5–47.5 | 54.0 |
| 35 | gemini-4-hydrogen† | High | 56.1 | [36.3](https://artificialanalysis.ai/models/gemini-4-hydrogen-high) | 46.8 | 44.2 | 40.3–48.2 | 54.0 |
| 36 | gemini-4-neon† | Medium | 55.1 | [36.9](https://artificialanalysis.ai/models/gemini-4-neon-medium) | 50.5 | 44.2 | 40.5–47.8 | 54.5 |
| 37 | claude-sonnet-5-5† | XHigh (Default Fallback) | 56.6 | [35.6](https://artificialanalysis.ai/models/claude-sonnet-5-5-xhigh) | 46.4 | 44.0 | 39.8–48.2 | 57.1 |
| 38 | claude-opus-5-5† | High (Default Fallback) | 56.1 | [35.9](https://artificialanalysis.ai/models/claude-opus-5-5-high) | 47.6 | 44.0 | 39.9–48.0 | 56.6 |
| 39 | claude-fable-5-1† | XHigh (Default Fallback) | 55.6 | [35.5](https://artificialanalysis.ai/models/claude-fable-5-1-xhigh) | — | 43.5 | 39.5–47.6 | 55.1 |
| 40 | gemini-4-carbon† | Low | 62.1 | [29.6](https://artificialanalysis.ai/models/gemini-4-carbon-low) | 50.2 | 42.6 | 36.1–49.1 | 62.6 |
| 41 | kimi-k3.1-pro | Max | 68.2 | [25.5](https://artificialanalysis.ai/models/kimi-k3-1-pro) | 43.1 | 42.6 | 34.0–51.1 | 67.2 |
| 42 | gpt-6.1-sol† | High | 51.0 | [36.7](https://artificialanalysis.ai/models/gpt-6-1-sol-high) | — | 42.4 | 39.6–45.3 | 51.5 |
| 43 | gpt-6-astra† | Medium | 51.0 | [36.6](https://artificialanalysis.ai/models/gpt-6-astra-medium) | — | 42.4 | 39.5–45.2 | 49.5 |
| 44 | minimax-m4 | Max | 56.1 | [32.9](https://artificialanalysis.ai/models/minimax-m4) | 42.7 | 42.2 | 37.5–46.8 | — |
| 45 | claude-opus-5-5† | Medium (Default Fallback) | 53.0 | [33.1](https://artificialanalysis.ai/models/claude-opus-5-5-medium) | 44.7 | 41.1 | 37.1–45.0 | 52.5 |
| 46 | gpt-6.1-terra† | XHigh | 46.5 | [36.9](https://artificialanalysis.ai/models/gpt-6-1-terra-xhigh) | 41.1 | 40.7 | 38.8–42.7 | 46.5 |
| 47 | claude-fable-5-1† | Max (Default Fallback) | 53.5 | [31.4](https://artificialanalysis.ai/models/claude-fable-5-1) | — | 40.2 | 35.8–44.7 | 52.0 |
| 48 | gpt-6.2-astra† | Low | 51.0 | [32.7](https://artificialanalysis.ai/models/gpt-6-2-astra-low) | — | 40.0 | 36.4–43.7 | 51.0 |
| 49 | gpt-6.1-terra† | High | 42.9 | [37.5](https://artificialanalysis.ai/models/gpt-6-1-terra-high) | 37.9 | 39.7 | 38.6–40.7 | 41.9 |
| 50 | muse-ember-1.1 | Max | 54.0 | [29.7](https://artificialanalysis.ai/models/muse-ember-1-1) | 37.1 | 39.4 | 34.6–44.3 | — |
| 51 | gpt-6.1-sol† | Medium | 48.0 | [33.4](https://artificialanalysis.ai/models/gpt-6-1-sol-medium) | — | 39.2 | 36.3–42.2 | 48.0 |
| 52 | claude-fable-5-1† | High (Default Fallback) | 52.0 | [30.3](https://artificialanalysis.ai/models/claude-fable-5-1-high) | — | 39.0 | 34.6–43.3 | 52.0 |
| 53 | gemini-4-argon | High | 58.1 | [25.7](https://artificialanalysis.ai/models/gemini-4-argon) | — | 38.7 | 32.2–45.1 | 57.1 |
| 54 | deepseek-v4.1-flash | Max [1214] | 53.0 | [28.4](https://artificialanalysis.ai/models/deepseek-v4-1-flash) | 37.7 | 38.2 | 33.3–43.2 | — |
| 55 | deepseek-v4.1-flash | High [1214] | 52.5 | [26.9](https://artificialanalysis.ai/models/deepseek-v4-1-flash) | 35.6 | 37.1 | 32.0–42.3 | — |
| 56 | amazon-ergo† | Reported reasoning | 49.0 | [28.8](https://artificialanalysis.ai/models/amazon-ergo) | 34.8 | 36.9 | 32.8–40.9 | — |
| 57 | minimax-m4 | XHigh | 44.9 | [30.1](https://artificialanalysis.ai/models/minimax-m4) | — | 36.0 | 33.1–39.0 | — |
| 58 | glm-5.4 | Max | 46.5 | [28.2](https://artificialanalysis.ai/models/glm-5-4) | 37.2 | 35.5 | 31.9–39.2 | — |
| 59 | claude-fable-5-1† | Medium (Default Fallback) | 45.5 | [28.8](https://artificialanalysis.ai/models/claude-fable-5-1-medium) | — | 35.5 | 32.1–38.8 | 44.9 |
| 60 | qwen4-max | XHigh | 47.5 | [26.5](https://artificialanalysis.ai/models/qwen4-max) | 39.2 | 34.9 | 30.7–39.1 | 48.5 |
| 61 | claude-haiku-5-5 | Max | 33.3 | [34.9](https://artificialanalysis.ai/models/claude-haiku-5-5) | 34.1 | 34.3 | 33.9–34.6 | 32.8 |
| 62 | gpt-6.2-sol† | Low | 37.9 | [31.4](https://artificialanalysis.ai/models/gpt-6-2-sol-low) | 35.9 | 34.0 | 32.7–35.3 | 37.9 |
| 63 | hy4 | Reported reasoning | 37.9 | [31.2](https://artificialanalysis.ai/models/tencent-hy4) | 32.2 | 33.9 | 32.5–35.2 | 37.4 |
| 64 | minimax-m4 | High | 41.9 | [28.1](https://artificialanalysis.ai/models/minimax-m4) | — | 33.6 | 30.9–36.4 | — |
| 65 | gpt-6.1-terra† | Medium | 31.8 | [34.5](https://artificialanalysis.ai/models/gpt-6-1-terra-medium) | 33.7 | 33.4 | 32.9–34.0 | 32.3 |
| 66 | gpt-6.3-astra† | Low | 48.5 | [23.3](https://artificialanalysis.ai/models/gpt-6-3-astra-low) | 38.6 | 33.4 | 28.3–38.4 | — |
| 67 | claude-sonnet-5-5† | High (Default Fallback) | 43.9 | [25.5](https://artificialanalysis.ai/models/claude-sonnet-5-5-high) | 37.7 | 32.9 | 29.2–36.5 | 43.9 |
| 68 | step-5 | Reported reasoning | 44.4 | [25.1](https://artificialanalysis.ai/models/step-5) | 36.5 | 32.8 | 29.0–36.7 | — |
| 69 | gemini-4-hydrogen† | Medium | 28.3 | [31.5](https://artificialanalysis.ai/models/gemini-4-hydrogen-medium) | 36.0 | 30.2 | 29.6–30.9 | 29.3 |
| 70 | gemini-helium† | Medium | 39.4 | [23.8](https://artificialanalysis.ai/models/gemini-helium-medium) | 39.9 | 30.0 | 26.9–33.2 | — |
| 71 | qwen3.8-max | XHigh [0902] | 38.9 | [23.6](https://artificialanalysis.ai/models/qwen3-8-max) | — | 29.7 | 26.7–32.8 | 38.9 |
| 72 | muse-glimmer-1-5† | XHigh | 34.8 | [26.2](https://artificialanalysis.ai/models/muse-glimmer-1-5) | 31.0 | 29.6 | 27.9–31.4 | — |
| 73 | glm-5.4 | High | 37.4 | [24.3](https://artificialanalysis.ai/models/glm-5-4) | — | 29.5 | 26.9–32.2 | — |
| 74 | claude-haiku-5-5 | XHigh | 28.8 | [29.9](https://artificialanalysis.ai/models/claude-haiku-5-5-xhigh) | 31.2 | 29.5 | 29.2–29.7 | 29.3 |
| 75 | glm-5.3 | Max | 40.9 | [21.6](https://artificialanalysis.ai/models/glm-5-3) | — | 29.3 | 25.5–33.2 | 41.9 |
| 76 | gemini-4-neon† | Low | 32.8 | [26.9](https://artificialanalysis.ai/models/gemini-4-neon-low) | 38.8 | 29.3 | 28.1–30.4 | 32.8 |
| 77 | mimo-v2.6-pro | Reported reasoning | 35.4 | [24.0](https://artificialanalysis.ai/models/mimo-v2-6-pro) | 27.4 | 28.6 | 26.3–30.8 | 34.8 |
| 78 | gpt-5.6-terra† | Max | 34.3 | [23.9](https://artificialanalysis.ai/models/gpt-5-6-terra) | — | 28.1 | 26.0–30.1 | 35.4 |
| 79 | grok-4.7 | XHigh | 24.2 | [28.9](https://artificialanalysis.ai/models/grok-4-7) | 34.0 | 27.0 | 26.1–28.0 | 25.8 |
| 80 | grok-4.7 | High | 24.7 | [27.5](https://artificialanalysis.ai/models/grok-4-7-high) | 33.3 | 26.4 | 25.8–26.9 | 24.7 |
| 81 | glm-5.3-flash | Max | 32.8 | [17.2](https://artificialanalysis.ai/models/glm-5-3-flash) | 25.9 | 23.4 | 20.3–26.6 | 32.8 |
| 82 | claude-haiku-5-5 | High | 22.7 | [23.2](https://artificialanalysis.ai/models/claude-haiku-5-5-high) | 26.3 | 23.0 | 22.9–23.1 | 21.7 |
| 83 | minimax-m3.1-flash | Max | 25.8 | [20.8](https://artificialanalysis.ai/models/minimax-m3-1-flash) | — | 22.8 | 21.8–23.8 | 25.8 |
| 84 | mimo-v2.6-flash | Reported reasoning | 23.7 | [21.6](https://artificialanalysis.ai/models/mimo-v2-6-flash) | — | 22.4 | 22.0–22.9 | 22.7 |
| 85 | claude-opus-5-5† | Low (Default Fallback) | 31.3 | [15.8](https://artificialanalysis.ai/models/claude-opus-5-5-low) | 31.8 | 22.0 | 18.9–25.1 | 31.3 |
| 86 | gpt-6.1-terra† | Low | 15.2 | [24.5](https://artificialanalysis.ai/models/gpt-6-1-terra-low) | 25.0 | 20.8 | 18.9–22.6 | 15.2 |
| 87 | inkling-2-small† | Reported reasoning | 13.6 | [25.4](https://artificialanalysis.ai/models/inkling-2-small) | 27.8 | 20.7 | 18.3–23.0 | 13.1 |
| 88 | gpt-6-luna | Max | 12.6 | [25.2](https://artificialanalysis.ai/models/gpt-6-luna) | 24.4 | 20.2 | 17.6–22.7 | 12.6 |
| 89 | hy4-flash | High | 17.2 | [20.0](https://artificialanalysis.ai/models/tencent-hy4-flash) | 22.3 | 18.9 | 18.3–19.4 | 17.2 |
| 90 | claude-sonnet-5-5† | Medium (Default Fallback) | 30.3 | [11.0](https://artificialanalysis.ai/models/claude-sonnet-5-5-medium) | 27.9 | 18.7 | 14.9–22.6 | 29.8 |
| 91 | gemini-3.8-flash† | High | 18.2 | [18.7](https://artificialanalysis.ai/models/gemini-3-8-flash) | — | 18.5 | 18.4–18.6 | 19.7 |
| 92 | gemini-3.8-flash† | Medium | 19.7 | [16.5](https://artificialanalysis.ai/models/gemini-3-8-flash-medium) | — | 17.8 | 17.1–18.4 | 19.7 |
| 93 | deepseek-v4-pro | Max [0813] | 14.1 | [17.1](https://artificialanalysis.ai/models/deepseek-v4-pro) | — | 15.9 | 15.3–16.5 | 14.1 |
| 94 | claude-haiku-5-5 | Medium | 15.2 | [16.1](https://artificialanalysis.ai/models/claude-haiku-5-5-medium) | 22.1 | 15.7 | 15.6–15.9 | 15.2 |
| 95 | gpt-5.6-luna | Max | 11.6 | [17.6](https://artificialanalysis.ai/models/gpt-5-6-luna) | — | 15.2 | 14.0–16.4 | 11.6 |
| 96 | minimax-m3 | Reported reasoning | 2.0 | [23.0](https://artificialanalysis.ai/models/minimax-m3) | — | 14.6 | 10.4–18.8 | 2.0 |
| 97 | gpt-6-luna | XHigh | 8.1 | [18.4](https://artificialanalysis.ai/models/gpt-6-luna-xhigh) | 20.6 | 14.3 | 12.2–16.3 | 8.1 |
| 98 | gpt-6-luna | High | 5.1 | [18.6](https://artificialanalysis.ai/models/gpt-6-luna-high) | 18.8 | 13.2 | 10.5–15.9 | 4.5 |
| 99 | deepseek-v4-pro | High [0813] | 6.1 | [16.7](https://artificialanalysis.ai/models/deepseek-v4-pro-high) | — | 12.5 | 10.3–14.6 | 6.1 |
| 100 | claude-sonnet-5-5† | Low (Default Fallback) | 20.2 | [7.1](https://artificialanalysis.ai/models/claude-sonnet-5-5-low) | 23.1 | 12.3 | 9.7–15.0 | 20.7 |
| 101 | inkling-2-mini† | Reported reasoning | 5.6 | [15.1](https://artificialanalysis.ai/models/inkling-2-mini) | 19.0 | 11.3 | 9.4–13.2 | 5.6 |
| 102 | claude-haiku-5-5 | Low | 12.6 | [8.0](https://artificialanalysis.ai/models/claude-haiku-5-5-low) | 17.2 | 9.8 | 8.9–10.8 | 12.6 |
| 103 | gemini-helium† | Low | 9.6 | [9.6](https://artificialanalysis.ai/models/gemini-helium-low) | 25.1 | 9.6 | 9.6–9.6 | — |
| 104 | gemini-3.8-flash† | Low | 9.6 | [8.1](https://artificialanalysis.ai/models/gemini-3-8-flash-low) | — | 8.7 | 8.4–9.0 | 10.1 |
| 105 | gpt-6-luna | Medium | 2.5 | [12.8](https://artificialanalysis.ai/models/gpt-6-luna-medium) | 16.3 | 8.7 | 6.6–10.7 | 2.5 |
| 106 | gemini-4-hydrogen† | Low | 6.6 | [9.3](https://artificialanalysis.ai/models/gemini-4-hydrogen-low) | 22.0 | 8.2 | 7.7–8.8 | 6.6 |
| 107 | beam-contributor | Reported reasoning | 3.0 | [5.1](https://artificialanalysis.ai/models/reflection-beam) | 15.4 | 4.3 | 3.8–4.7 | 3.0 |
| 108 | nemotron-3-5-super-vl† | High | 0.0 | [6.1](https://artificialanalysis.ai/models/nemotron-3-5-super-vl) | 12.5 | 3.7 | 2.4–4.9 | 0.0 |
| 109 | gpt-6-luna | Low | 0.0 | [2.2](https://artificialanalysis.ai/models/gpt-6-luna-low) | 8.9 | 1.3 | 0.9–1.8 | 0.0 |
| 110 | muse-glimmer† | High | 0.5 | [1.3](https://artificialanalysis.ai/models/muse-glimmer) | 6.1 | 1.0 | 0.8–1.1 | 0.5 |
| 111 | gemma-4-26b-a4b† | Reported reasoning | 0.0 | [0.0](https://artificialanalysis.ai/models/gemma-4-26b-a4b) | — | 0.0 | 0.0–0.0 | 0.0 |
| 112 | gpt-oss-120b† | High | 0.0 | [0.0](https://artificialanalysis.ai/models/gpt-oss-120b) | — | 0.0 | 0.0–0.0 | 0.0 |

## Cross-benchmark equivalency: fitted, checked, and limited

Switching T from TB4.0 to TB4.1 is a deliberate refit under the update guide, so the FC2-from-T bridge was refit on TB4.1 on 20 December 2026 and every provisional estimate was refreshed together. The previous 19-model TB4.0 fit from the 8 November snapshot (F-hat = 17.242 + 0.1759 × TB4.0; R² = 0.187; leave-one-model-out RMSE 6.65) is kept in the evidence JSON as `legacy_tb40_fit` with its calibration pairs and is no longer used.

I fitted ordinary least squares F = a + bT on one measured configuration per model: the highest measured effort, or the single row for models the evaluator does not tag. That gives 30 pairs spanning TB4.1 2.0–68.2, Go listings and external comparators together. Selecting one setting per model avoids treating several effort settings as independent model evidence; related models within a family still correlate. On 21 December 2026 the fit was kept frozen when new models were added, because the T and F definitions did not change; models first measured in that update are not calibration pairs until the next deliberate refit, and `check_rankings.py` therefore warns (without failing) that the frozen pairs no longer cover every measured model.

- F-hat = 13.998 + 0.3461 × T.
- In-sample R² = 0.528; residual SD = 6.41 FC points.
- Leave-one-model-out prediction RMSE = 6.75 FC points, against 9.33 when each held-out model is predicted by the mean of the others. This is not leave-one-family-out validation.
- Prediction half-width = 1.701 × residual SD × sqrt(1 + 1/30 + (T − 38.3167)²/10755.4417), using the 90% two-sided t critical value for 28 degrees of freedom.
- Fit choice: on held-out Go models a Go-only fit errs less overall (5.61 versus 6.38), but the all-model fit errs less where the provisional rows sit, at TB4.1 ≤ 25 (6.54 versus 6.91; 8 models). That low-T subset was chosen after seeing the held-out errors, and a 0.37-point gap on 8 models does not establish that the all-model fit is better there; the choice is a judgment call. The Go-only fit would raise each provisional composite by 0.8–1.7 points, inside the intervals below.
- R² of about 0.5 makes this a useful but rough gap-filling estimate. It cannot establish close ranks.

For example, T=33 predicts F≈25.4, but at nearly the same T the calibration holds GLM-5.3-Flash Max at F=17.2 (T=32.8) and Haiku Max at F=34.9 (T=33.3). That dispersion is why a neat score conversion can mislead. Where F is observed, the observed value always replaces its regression prediction.

| Calibration model/configuration (20 December snapshot) | T: TB4.1 | F: FC2 |
|---|---:|---:|
| beam-contributor · Reported reasoning | 3.0 | 5.1 |
| claude-haiku-5-5 · Max | 33.3 | 34.9 |
| deepseek-v4-pro · Max [0813] | 14.1 | 17.1 |
| deepseek-v4.1-flash · Max [1214] | 53.0 | 28.4 |
| gemini-4-argon · High | 58.1 | 25.7 |
| glm-5.3 · Max | 40.9 | 21.6 |
| glm-5.3-flash · Max | 32.8 | 17.2 |
| glm-5.4 · Max | 46.5 | 28.2 |
| gpt-5.6-luna · Max | 11.6 | 17.6 |
| gpt-6-luna · Max | 12.6 | 25.2 |
| grok-4.7 · XHigh | 24.2 | 28.9 |
| hy4 · Reported reasoning | 37.9 | 31.2 |
| hy4-flash · High | 17.2 | 20.0 |
| kimi-k3.1-pro · Max | 68.2 | 25.5 |
| mimo-v2.6-flash · Reported reasoning | 23.7 | 21.6 |
| mimo-v2.6-pro · Reported reasoning | 35.4 | 24.0 |
| minimax-m3 · Reported reasoning | 2.0 | 23.0 |
| minimax-m3.1-flash · Max | 25.8 | 20.8 |
| minimax-m4 · Max | 56.1 | 32.9 |
| muse-ember-1.1 · Max | 54.0 | 29.7 |
| qwen3.8-max · XHigh [0902] | 38.9 | 23.6 |
| qwen4-max · XHigh | 47.5 | 26.5 |
| step-5 · Reported reasoning | 44.4 | 25.1 |
| claude-fable-5-1† · Max (Default Fallback) | 53.5 | 31.4 |
| claude-opus-5-5† · Max (Default Fallback) | 59.1 | 46.9 |
| claude-sonnet-5-5† · Max (Default Fallback) | 65.2 | 41.9 |
| gemini-3.8-flash† · High | 18.2 | 18.7 |
| gpt-6-astra† · Max | 59.1 | 42.4 |
| gpt-6.1-sol† · Max | 56.6 | 40.6 |
| gpt-6.1-terra† · Max | 56.6 | 42.1 |

## Provisional estimates for missing FC2 results

These rows are sorted by estimated C, separately from measured ranks. Their ranges overlap heavily. The fit's positive intercept gives low-T models nonzero estimated repository scores; those estimates are a population-level prior, not newly discovered benchmark results. Do not conclude that these models beat Beam or each other from the point estimates alone. All fifteen use the frozen TB4.1 bridge from 20 December 2026: the original four (Kimi K3 Max, GPT-5.6 Luna XHigh/High, Qwen3.7 Plus) plus GPT-5.6 Sol at all five requested levels (Artificial Analysis publishes TB4.1 but no FC2 at any level), GPT-5.6 Terra at Low/Medium/High/XHigh (FC2 published only at Max, which is measured above), and GPT-5.6 Luna Medium/Low. None of the fifteen has a published Intelligence Index v5.1 score. GPT-OSS 120B Low is not here: Artificial Analysis publishes no TB4.1 for it either, so it is unranked (see below).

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
| antigravity-orchestrator | Antigravity Orchestrator is a model selection, not a model: Planner = Gemini 4 Neon (High), Executor = Gemini Helium (High), both ranked separately above. No benchmark of the combined selection was located on Artificial Analysis (checked 21 December 2026), so no combined score is invented. |

Qwen3.8-Flash-Next's result (TB4.1=24.2, FC2=27.1) is kept separate from qwen3.8-flash; its page is [here](https://artificialanalysis.ai/models/qwen3-8-flash-next). LongCat-2.0 has no usable FC2 or current TB4.1 composite and is not substituted for LongCat-2.5. Iceman and the retired Crouton ID are provider-specific; no identity inference from codenames is used.

## Upstream-removed console-only Go entries

Meta's [Muse Spark page](https://dev.meta.ai/docs/muse-spark) states that `muse-spark-1.3-contributor` and `muse-spark-1.2-contributor` were removed from Model API and Muse Code pay-as-you-go on **16 December 2026**, and requests to them fail. The live Go model list ([https://opencode.ai/inference/go/v1/models](https://opencode.ai/inference/go/v1/models), 40 entries checked 21 December 2026, ids unchanged from 20 December) omits both IDs, although the console Go tab still shows them with $60 allowances. They are retired from the ranked and provisional tables and from the token report's main rows; the token report lists them separately as console-only stale entries for reconciliation.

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
| glm-5.4 | D | No | D | low, high, max | Max, High | Z.ai docs recommend reasoning_effort max and state text parameters match GLM-5.3 (low/high/max). Ranked on TB4.1 and FC2 since the 2026-12-20 switch. |
| qwen4-max | D | D | No | low, high, xhigh | XHigh | Go catalog lists toggle, low/high/xhigh effort and budget; AA evaluates xhigh. Max is part of the model name, not an effort level. |
| kimi-k3.1-pro | D | No | D | low, high, max | Max | Kimi card lists low/high/max with max default; AA page labels effort max. High is supported but AA has no result for it. |
| minimax-m4 | D | D | D | low, medium, high, xhigh, max | Max, XHigh, High | MiniMax docs say thinking depth is set with effort and defaults to max; Go catalog lists low..max. Ranked on TB4.1 and FC2 since the 2026-12-20 switch. |
| deepseek-v4-pro | D | =High | D | high, max | Max [0813], High [0813] | DeepSeek API accepts none/low/high/max and maps medium/xhigh to high (alias). Snapshot 0813; no low/none rows are ranked. |
| step-5 | ? | ? | ? | low, medium, high, xhigh, max | Reported reasoning | Go catalog lists low/medium/high/xhigh/max. AA row has no effort tag, so it is labeled Reported reasoning; exact tested effort mapping is not established. Ranked on TB4.1 and FC2 since the 2026-12-20 switch. |
| gpt-5.6-luna | D | D | D | none, low, medium, high, xhigh, max | Max, XHigh (provisional), High (provisional), Medium (provisional), Low (provisional) | Official OpenAI model documentation; Go catalog exposes none..max. XHigh, High, Medium and Low have no FC2 result; Medium/Low added 21 December 2026 per the new-models statement. |
| glm-5.3 | D | No | D | low, high, max | Max | GLM-5.3 card lists low/high/max. AA also reports Low outside the Go High/XHigh/Max audit scope. |
| hy4 | D | No | No | none, high | Reported reasoning | Tencent Hy4 card accepts reasoning_effort high (default) or no_think; Go catalog lists none/high. AA row is untagged, so the report uses Reported reasoning rather than inferring High. |
| minimax-m3 | ? | ? | ? | thinking toggle | Reported reasoning | MiniMax docs list thinking on/off with no default effort for M3; Go catalog exposes only a toggle. No named High/XHigh/Max split verified. |
| mimo-v2.6-pro | ? | ? | ? | none | Reported reasoning | Reasoning mode measured; Go catalog exposes no named effort options. |
| claude-haiku-5-5 | D | D | D | low, medium, high, xhigh, max | Max, XHigh, High, Medium, Low | Anthropic effort documentation documents all levels; Go catalog lists low..max plus toggle. Medium/Low added to the ranking 21 December 2026 per the new-models statement. |
| minimax-m3.1-flash | D | D | D | low, medium, high, xhigh, max | Max | MiniMax docs list adjustable effort with default max; Go catalog lists low..max. AA page labels effort max. |
| gpt-6-luna | D | D | D | none, low, medium, high, xhigh, max | Max, XHigh, High, Medium, Low | Official OpenAI model documentation; Go catalog exposes none..max. AA also reports Non-reasoning (out of scope here); Medium/Low added to the ranking 21 December 2026 per the new-models statement. |
| qwen3.7-plus | ? | ? | ? | toggle, budget_tokens | Reported reasoning | Go catalog exposes toggle plus token budget, not named effort levels. AA row is untagged; T exists but FC2 is missing. |
| qwen3.8-flash | ? | ? | ? | low, medium, xhigh, toggle, budget_tokens | none | Exact identity and named effort mapping unresolved; no matched AA page. Qwen3.8-Flash-Next is not substituted. |
| glm-5.3-flash | D | No | D | low, high, max | Max | GLM-5.3-Flash card lists low/high/max; AA page now labels its row Max (previously Reported reasoning). |
| longcat-2.5 | ? | ? | ? | toggle | none | Go catalog exposes a thinking toggle only; LongCat docs list no named effort levels. No AA TB4.1/FC2 pair located. |
| mimo-v2.6-flash | ? | ? | ? | none | Reported reasoning | Reasoning mode measured; Go catalog exposes no named effort options. |
| muse-ember-1.1 | D | D | D | minimal, low, medium, high, xhigh, max | Max | Meta reasoning docs support minimal..max and default Muse Ember to max; Go catalog lists minimal..max. AA publishes Max only. Ranked on TB4.1 and FC2 since the 2026-12-20 switch. |
| deepseek-v4.1-flash | D | =High | D | low, high, max | Max [1214], High [1214] | DeepSeek API accepts none/low/high/max and maps medium/xhigh to high (alias). Snapshot 1214. Ranked on TB4.1 and FC2 since the 2026-12-20 switch. |
| muse-spark-1.2-contributor | D | D | ? | minimal, low, medium, high, xhigh | none | Retired upstream: Meta's Muse Spark page says Contributor-mode variants were removed from Model API and Muse Code pay-as-you-go on 2026-12-16 and requests to them fail; absent from the live Go model list while still shown in the console Go tab. Go catalog Contributor variants stopped at xhigh; standard-model Max/XHigh are not Contributor endpoints. |
| muse-spark-1.3-contributor | D | D | ? | minimal, low, medium, high, xhigh | none | Retired upstream: Meta's Muse Spark page says Contributor-mode variants were removed on 2026-12-16 and requests fail; absent from the live Go model list while still shown in the console Go tab. Meta reasoning docs list max for standard muse-spark-1.3, but Go Contributor variants stopped at xhigh; no independent Contributor endpoint measurement. |
| hy4-flash | D | No | No | none, high | High | Tencent Hy4 Flash card accepts reasoning_effort high (default) or no_think; Go catalog lists none/high. AA page labels effort high. |
| beam-contributor | ? | ? | ? | low, medium, high, xhigh, max | Reported reasoning | Reflection Beam 1.0 identity (AA record: 501B total / 23B active parameters, matching the statement's Beam 1.0 501B A23B; AA II v5.1 15.4 now reported); Go catalog lists low..max, but AA evaluator gives no effort, so the report uses Reported reasoning. |
| iceman-contributor-free | ? | ? | ? | none | none | Anonymous/provider-specific; no named effort options in catalog. |
| subq-savant-1.4-free | ? | ? | ? | low, high, max | none | Go catalog lists low/high/max; native provider documentation not verified; no AA evaluation located. |

Effort evidence: [OpenCode Go catalog](https://models.opencode.ai/providers/opencode-go/), [live Go model list](https://opencode.ai/inference/go/v1/models), [Meta Muse Spark](https://dev.meta.ai/docs/muse-spark), [Anthropic Haiku guide](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-haiku-5-5), [GPT-5.6 Luna](https://developers.openai.com/api/docs/models/gpt-5.6-luna), [GPT-6 Luna](https://developers.openai.com/api/docs/models/gpt-6-luna), [DeepSeek API](https://api-docs.deepseek.com/api/create-chat-completion/), [Google Argon guide](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/guides/gemini-4-argon), [Grok reasoning](https://docs.x.ai/developers/model-capabilities/text/reasoning), [GLM-5.4 guide](https://docs.z.ai/guides/llm/glm-5.4), [GLM-5.3 card](https://huggingface.co/zai-org/GLM-5.3), [GLM-5.3-Flash card](https://huggingface.co/zai-org/GLM-5.3-Flash/blob/main/README.md?code=true), [MiniMax API guide](https://platform.minimax.io/docs/guides/text-generation), [Kimi K3](https://huggingface.co/moonshotai/Kimi-K3), [Kimi K3.1 Pro](https://huggingface.co/moonshotai/Kimi-K3.1-Pro/blob/main/README.md), [Tencent Hy4](https://huggingface.co/tencent/Hy4), [Tencent Hy4 flash](https://huggingface.co/tencent/Hy4-flash), [Meta reasoning](https://dev.meta.ai/docs/reasoning), [Step guide](https://platform.stepfun.ai/cookbook/step-5-reasoning), [LongCat API docs](https://longcat.chat/platform/docs).

Supported but unscored or out-of-scope settings include Medium and Low AA rows for several original Go models where this report retains the High/XHigh/Max audit scope (for example Gemini 4 Argon Medium and GLM-5.3 Low; Claude Haiku, GPT-6 Luna and GPT-5.6 Luna Medium/Low entered the ranking on 21 December 2026 per the new-models statement, and Non-reasoning rows remain out of scope); GLM-5.3 High, GLM-5.3-Flash High, GLM-5.4 Low, Kimi K3.1 Pro High, Hy4 no_think, Muse Ember non-Max settings and Qwen4 Max Low/High not separately ranked; Kimi K3's Low AA row is not exposed by the current Go catalog (max only). The retired Muse Spark Contributor variants and the separately quantified fast endpoints have no independent capability rows here. I do not infer missing effort deltas from another family or assume that more thinking always improves a score.

## Added models: effort support and evaluation caveats

| Added model (canonical native ID) | Low | Medium | High | XHigh | Max | Go listing |
|---|---|---|---|---|---|---|
| gemini-3.8-flash | Measured (AA) | Documented, measured | Documented, measured | Unsupported named level | Unsupported named level | Not found |
| gpt-6.1-terra | Documented, measured | Documented, measured | Documented, measured | Documented, measured | Documented, measured | Not found |
| claude-sonnet-5-5 | Documented, measured | Documented, measured | Documented, measured | Documented, measured | Documented, measured | Not found |
| gpt-6.1-sol | Supported, not ranked | Documented, measured | Documented, measured | Documented, measured | Documented, measured | Not found |
| gpt-6-astra | Supported, not ranked | Documented, measured | Documented, measured | Documented, measured | Documented, measured | Not found |
| claude-opus-5-5 | Documented, measured | Documented, measured | Documented, measured | Documented, measured | Documented, measured | Not found |
| claude-fable-5-1 | Supported, not ranked | Documented, measured | Documented, measured | Documented, measured | Documented, measured | Not found |

“Extra high” is normalized to XHigh. The user's claude-sonnet-5.5 label maps to Anthropic's canonical claude-sonnet-5-5 ID. In the original seven-comparator scope, Medium was added only for those models. On 21 December 2026 the new-models statement extends Low (and, where listed, Medium) to the models in the next subsection and to already-tracked Claude Opus/Sonnet 5.5, GPT-6.1 Terra and Gemini 3.8 Flash; the retained comparators GPT-6 Astra, GPT-6.1 Sol and Claude Fable 5.1 keep their Medium-to-Max scope.

[Google's thinking documentation](https://firebase.google.com/docs/ai-logic/thinking) lists Medium and High for Gemini 3.8 Flash; Medium is its default. [OpenAI's Terra model page](https://developers.openai.com/api/docs/models/gpt-6.1-terra) documents all four requested settings and requires Responses API for tool calling. [Anthropic's effort documentation](https://platform.claude.com/docs/en/build-with-claude/effort) supports all four requested Sonnet settings; XHigh and Max require adaptive thinking rather than between_tools.

[OpenAI's Sol documentation](https://developers.openai.com/api/docs/models/gpt-6.1-sol) and [Astra documentation](https://developers.openai.com/api/docs/models/gpt-6-astra) explicitly support Medium, High, XHigh and Max. Sol tool calling requires Responses API. Anthropic's effort page documents all four for Opus 5.5 and Fable 5.1; Opus defaults to Medium and always uses adaptive thinking, while Fable defaults to High. Canonical IDs use claude-opus-5-5 and claude-fable-5-1. All seven comparator models remain absent from the checked Go catalog; direct-provider support does not establish Go access.

AA labels the Sonnet, Opus and Fable comparator measurements **Default Fallback**. Anthropic's [fallback documentation](https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback) explains that declined requests may be retried on a recommended fallback model. Thus these are measurements of that configured service, not proof of primary-model-only performance. Fallback frequency and its score contribution were not available in the comparison table; no adjustment is invented. Matching this policy matters when reproducing the results.

### Models added 21 December 2026

Statement levels marked “?” were resolved from the Artificial Analysis records (checked 21 December 2026): only the levels AA actually publishes are ranked, untagged single records are labelled “Reported reasoning”, and a level with an AA record but no TB4.1 value (GPT-OSS 120B Low; Gemma's non-reasoning record) is left unranked rather than estimated. All models below are external comparators (†): none appears in the checked Go catalog or the live Go model list, and no opencode-go/ IDs are invented for them.

| Added model (AA release ID) | Levels ranked | Notes |
|---|---|---|
| gemini-4-neon† | Low, Medium, High, XHigh | Statement “Gemini Neon”; AA release name is Gemini 4 Neon. |
| gemini-4-carbon† | Low, Medium, High | Statement “Gemini Carbon”; AA release name is Gemini 4 Carbon. No XHigh/Max AA record. |
| gemini-helium† | Low, Medium, High, XHigh | AA also publishes a Minimal record, outside the requested levels; not ranked. No TB4.0 legacy score. |
| gemini-4-hydrogen† | Low, Medium, High, XHigh | Statement “Gemini Hydrogen”; AA release name is Gemini 4 Hydrogen. |
| gemma-4-26b-a4b† | Reported reasoning | AA untagged reasoning record scores TB4.1 0.0 / FC2 0.0; the non-reasoning record has no TB4.1/FC2. No II published. |
| claude-fable-5-2† | Low, Medium, High, XHigh, Max (Default Fallback) | Distinct from retained Fable 5.1. |
| gpt-6.3-astra† | Low, Medium, High, XHigh, Max, Persistent | Persistent is an AA effort above Max; AA publishes no II for Persistent and no TB4.0 legacy score. |
| gpt-6.2-astra† | Low, Medium, High, XHigh, Max | Distinct from GPT-6.3 Astra and retained GPT-6 Astra. AA publishes no II for this model. |
| gpt-6.2-sol† | Low, Medium, High, XHigh, Max | Distinct from retained GPT-6.1 Sol. |
| gpt-5.6-sol† | Low, Medium, High, XHigh, Max — all provisional | AA publishes TB4.1 but no FC2 at any level; no newer FrontierCode version exists on AA to substitute, so the frozen-fit rule applies. |
| gpt-5.6-terra† | Max measured; Low, Medium, High, XHigh provisional | AA publishes FC2 only at Max. |
| gpt-oss-120b† | High measured (TB4.1 0.0 / FC2 0.0); Low unranked | AA Low record has no TB4.1/FC2/II values. No Medium/XHigh/Max AA record. |
| amazon-ergo† | Reported reasoning | No selectable reasoning levels (per statement); single untagged AA record. No TB4.0 legacy score. |
| inkling-2-small† | Reported reasoning | Single untagged AA record; no named levels located. |
| inkling-2-mini† | Reported reasoning | Single untagged AA record; no named levels located. |
| nemotron-3-5-super-vl† | High | Single AA record at High; 120B total / 12B active parameters match the statement's 120B A12B. |
| muse-glimmer† | High | Single AA record at High with 30B parameters (the statement's Muse Glimmer 30B). |
| muse-glimmer-1-5† | XHigh | Second 30B release (single AA record at XHigh, released 18 December 2026; no TB4.0 legacy score). Added 21 December 2026 after the operator confirmed on r1-2 that both 30B releases are tracked. |

For already-tracked models the statement's levels were added on 21 December: Claude Opus 5.5 Low and Sonnet 5.5 Low (Default Fallback), Claude Haiku 5.5 Medium/Low, GPT-6 Luna Medium/Low, GPT-5.6 Luna Medium/Low (provisional), GPT-6.1 Terra Low and Gemini 3.8 Flash Low. Beam 1.0 501B A23B is the already-ranked Reflection Beam record behind `beam-contributor` (Reported reasoning; no new row). The Antigravity Orchestrator selection (Planner = Gemini 4 Neon High, Executor = Gemini Helium High) is not a model and has no AA benchmark; it is recorded unranked above and both components are ranked separately. Intelligence Index v5.1 is reported for 76 of the 112 measured configurations and for none of the provisional ones; “—” means AA publishes no v5.1 score for that configuration, which is common for the older GPT-5.6/GPT-6.1/GPT-6.2-Astra releases.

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

[Kimi K3.1 Pro's card](https://huggingface.co/moonshotai/Kimi-K3.1-Pro/blob/main/README.md) reports TB4 65.7 and DeepSWE v1.1 75.5 at its documented Max evaluation setting. AA's independently measured TB4.0 was 67.2 and its TB4.1 is 68.2; I retain each source's own number instead of blending them.

[Terminal-Bench maintainers](https://www.tbench.ai/news/terminal-bench-4-0) describe resource recalibration, task fixes and removals between versions. Consequently, a single overlapping model does not establish a conversion ratio. Artificial Analysis's TB4.1 uses updated verifiers on the same 66 tasks. This report adopts it as T outright, rather than converting TB4.0 scores into TB4.1 or mixing versions within a row. No numerical SWE-Pro→FC2 or TB2.1→TB4.1 extrapolation is applied. The calibrated FC2/TB4.1 bridge above is the only applied equivalency, and its limited predictive power is disclosed.

## Practical choices

- Expanded-list capability shortlist: GPT-6.2 Astra XHigh (55.9), GPT-6.3 Astra Max (55.5) and Persistent (54.3), and Fable 5.2 Max/High with the evaluated fallback policies (53.9/53.5). The 0.4-point gap between the top two is well inside their weight-sensitivity ranges, so treat them as tied for shortlisting; task-level confidence intervals are unavailable. Among retained comparators, Opus 5.5 Max (51.8) still leads Sonnet 5.5 Max (51.2): Sonnet has stronger TB4.1 (65.2 versus 59.1), while Opus has stronger FC2 (46.9 versus 41.9), and their order reverses when repository weight falls below about 55%.
- GPT-6.3 Astra Persistent is not a free uplift over Max: TB4.1 is lower (63.6 versus 66.2) with FC2 nearly equal (48.1 versus 48.4), for a composite of 54.3 versus 55.5. GPT-6.2 Astra XHigh's lead over its own Max (55.9 versus 53.1) comes from FC2 (49.0 versus 45.4) at equal TB4.1. Fable 5.2 High likewise edges Max on FC2 (49.1 versus 48.8) while trailing on TB4.1 (60.1 versus 61.6); these are near-ties, not proof that a lower setting is better.
- Retained GPT-6.1 Sol High/XHigh remain useful candidates for routine complex work; Sol Max reaches 47.0 versus GPT-6 Astra Max's 49.1, and Sol's listed token prices are one-fifth Astra's ($2/$10 versus $10/$50 per million input/output tokens), but thinking volume and retries determine actual cost per accepted change. [Sol pricing](https://developers.openai.com/api/docs/models/gpt-6.1-sol), [Astra pricing](https://developers.openai.com/api/docs/models/gpt-6-astra).
- Fable 5.1 XHigh outperforms Max on both collected coding benchmarks in this retained comparator (55.6/35.5 versus 53.5/31.4 for TB4.1/FC2). Prefer XHigh as the first Fable setting to trial for this workload; do not impose a monotonic effort uplift. This measured reversal is not proof that Max is worse on every task.
- Terra High is a sensible starting setting for a local trial: 39.7 composite versus 40.7 at XHigh, with FC2 slightly higher at High (37.5 versus 36.9). Use Max when its larger measured improvement justifies additional resource use. These are capability recommendations, not measured cost-per-solved-task guarantees.
- Gemini 3.8 Flash High improves FC2 over Medium (18.7 versus 16.5) but scores lower on TB4.1 (18.2 versus 19.7); High still leads on the composite (18.5 versus 17.8), and the newly added Low setting trails both (8.7; TB4.1 9.6 / FC2 8.1). None enters the top tier of this expanded evidence set. The new Gemini 4 Neon XHigh (52.7) is the strongest of the Antigravity additions.
- Among current Go listings, Kimi K3.1 Pro Max leads the measured composite (42.6; TB4.1 68.2 / FC2 25.5) with MiniMax M4 Max a close second (42.2; 56.1/32.9). Their order reverses once FC2 weight exceeds about 62%, so treat them as tied for shortlisting. Kimi's advantage is on the terminal benchmark, MiniMax M4's on the repository benchmark. Muse Ember 1.1 Max (39.4; 54.0/29.7), Gemini 4 Argon High (38.7; 58.1/25.7) and DeepSeek V4.1 Flash 1214 Max (38.2; 53.0/28.4) follow. GLM-5.4 Max (35.5; 46.5/28.2), Qwen4 Max XHigh (34.9; 47.5/26.5), Claude Haiku 5.5 Max (34.3; 33.3/34.9) and Hy4 (33.9; 37.9/31.2) form the next group.
- Repository fixes, tests and code maintenance: Claude Haiku 5.5 Max or XHigh are strong candidates from the current FC2 measurements (34.9 and 29.9; High 23.2, Medium 16.1, Low 8.0). High offers lower-cost, shorter runs; the measured FC2 progression across Low→High→XHigh→Max is 8.0→23.2→29.9→34.9, not a fabricated uplift.
- Newly ranked by the TB4.1 switch: MiniMax M4 (Max 42.2, XHigh 36.0, High 33.6), Muse Ember 1.1 Max (39.4), DeepSeek V4.1 Flash 1214 (Max 38.2, High 37.1), GLM-5.4 (Max 35.5, High 29.5) and Step 5 (32.8; Reported reasoning). These are measured on both benchmarks, not estimated.
- Go throughput/value: among serviceable console Go listings, Hy4 flash leads output token equivalents (355.87M under its $100 Go monthly allowance at $0.281/M output), followed by MiMo-V2.6-Flash (214.29M), Muse Ember 1.1 (171.43M), DeepSeek V4.1 Flash 1214 off-peak (166.67M), GLM-5.3-Flash (120M), GLM-5.3 (45.45M at the current $200 allowance), Qwen3.7 Plus ≤256K (37.5M), MiniMax M3.1 Flash (33.33M), Step 5 (22.22M), Kimi K3.1 Pro (6M at the current $60 allowance) and Gemini 4 Argon (0.75M at its undiscounted $20/M output rate). The live-API fast endpoints are quantified separately (16.67M output for DeepSeek Fast off-peak; 2.27M GLM-5.3 Fast; 1M Kimi K3.1 Pro Fast). Capability alone is not a cost ranking; see the [token-value report](OpenCode-Go-token-value.md). The stale console Muse Spark rows are excluded because upstream removed them on 2026-12-16.
- Hy4 is a promising newly measured option; preserve the difference between Hy4 (Reported reasoning; 37.9/31.2) and Hy4 flash (High; 17.2/20.0).
- GPT-6 Luna Max is useful for constrained tasks, but its 25.2 FC2 / 12.6 TB4.1 split argues against treating it as the strongest autonomous terminal agent. Its XHigh vs High FC2 result is slightly lower (18.4 versus 18.6), a reminder that effort is not guaranteed monotonic.
- MiniMax M4 Max is the highest-ranked newly added Go model (42.2). Of this refresh's other new Go IDs, Qwen4 Max XHigh (34.9; 47.5/26.5), Hy4 flash High (18.9) and Beam Contributor (4.3) were already measurable under TB4.0. Qwen3.8 Max XHigh [0902] (29.7; 38.9/23.6) now edges GLM-5.3 Max (29.3; 40.9/21.6), whose TB4.1 is one point below its TB4.0. They tied exactly under TB4.0.
- Muse Spark 1.2/1.3 Contributor are not current options: Meta removed both Contributor-mode IDs from Model API and Muse Code pay-as-you-go on 2026-12-16, requests fail, and the live Go model list omits them even though the console tab still shows stale rows. For the unranked free models, run small representative tasks before assigning them unattended work.

The [console Go usage tab](https://opencode.ai/console/go) lists base Go monthly denominators of $100 for DeepSeek V4.1 Flash 1214 and Hy4 flash, $200 for GLM-5.3, $60 for Kimi K3.1 Pro, Hy4, GLM-5.3-Flash, MiMo-V2.6-Flash and several other models, and $15 for Claude Haiku, GPT-6 Luna and many others; the [live Go model-list API](https://opencode.ai/inference/go/v1/models) additionally publishes $20 Go allowances for the three fast endpoints. At listed base output rates, 1M output tokens alone would use approximately 0.6% of DeepSeek V4.1 Flash 1214's $100 off-peak denominator, 0.281% of Hy4 flash's, 0.83% of GLM-5.3-Flash's, 16.7% of Kimi K3.1 Pro's $60 denominator, 2.2% of GLM-5.3's $200 denominator, and 133% of Gemini 4 Argon's $15 denominator at its current $20/M output rate. Inputs, caching, longer contexts, DeepSeek peak pricing and reasoning-token volume change actual consumption. This is arithmetic from current public plan terms, not a measured cost per solved task.

To choose among near-ties, run the same small set of your repository bugs, multi-file changes and build/test tasks with pinned model checkpoints and settings. Judge tests passed, required corrections, elapsed time and allowance consumed per accepted change. The public tables are a shortlist, not a substitute for those task-specific results.
