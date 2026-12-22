# Updating the model rankings

Work in `model-rankings/`. Keep the filenames stable. Update each JSON file first, then use it to refresh the matching Markdown tables and commentary. Leave `user-notes.md` to the user unless asked to edit it.

## 1. Refresh the evidence

- Start with the IDs in `AgenticModels-evidence.json`. Check the [OpenCode Go catalog](https://models.opencode.ai/providers/opencode-go/) for changes. Keep external comparison models separate from Go listings.
- Check effort support in the provider's documentation and [OpenCode variants](https://opencode.ai/docs/models). Distinguish native support, availability through Go, and the setting actually tested. Preserve checkpoint dates, fallback policies and aliases. If the evaluator gives no effort, use “Reported reasoning”. Never infer Max from a model name.
- Follow the existing Artificial Analysis comparison links or find the new release's comparison table. Match the **same model, checkpoint and effort** across [Terminal-Bench 4.1](https://artificialanalysis.ai/evaluations/terminalbench-4-1) (T) and [FrontierCode 2.0](https://artificialanalysis.ai/evaluations/frontiercode-2-0) (F). Record the source URL and snapshot date. Keep [WebDev Arena Elo](https://arena.ai/leaderboard/code/webdev) and [Agent Arena Code](https://arena.ai/leaderboard/agent/code) as dated cross-checks outside the score.
- From the same Artificial Analysis record for that configuration, record the [Intelligence Index v5.1](https://artificialanalysis.ai/evaluations/artificial-analysis-intelligence-index) score as `aa_intelligence_index_v5_1` (rounded to one decimal), or `null` where Artificial Analysis publishes no v5.1 score for that configuration. Report it alongside T and F in the Markdown tables; it **never** enters the composite score (§2). `check_rankings.py --sources` re-reads and compares it.
- T switched from Terminal-Bench 4.0 to 4.1 on 2026-12-20, when Artificial Analysis marked 4.0 Legacy. Each configuration keeps its 4.0 score in `tb40_legacy` for history only; do not use it in the score. It is no longer shown as a column in `AgenticModels-ranking.md`. If the evaluator later retires T or F in favor of a successor, switch through the deliberate-refit procedure below and keep the old values as legacy fields.
- **Models added by a statement** (outside the Go catalog) stay external comparators: use the provider/AA canonical ID, mark them † in the Markdown, give them the `added_comparator` shape in the JSON, and never invent an `opencode-go/` ID for them. Add exactly the effort/reasoning levels the statement lists. Where the statement marks a level unknown (“?”), determine from the AA records and provider documentation what is actually available and record that: an AA untagged record is “Reported reasoning”, a level whose AA record carries no TB values goes to `unranked_configurations_missing_t`, and a model or selection with no matched AA page at all goes to `unranked_models` with the check described — never substitute a sibling release. A composite selection (for example an orchestrator pairing a planner model with an executor model) is not a model: rank its components and record the selection itself unranked; do not invent a combined benchmark score.
- **Newer-benchmark substitution:** if the desired benchmark version's score is unavailable for a model but Artificial Analysis publishes a newer version of that benchmark, note that in the report and use the newer version in place of the desired one for that row. Never do the reverse (an older version is legacy history only), and never mix versions within one score.

## 2. Score and handle gaps

Use 0–100 inputs. Compute `score = 0.40 × T + 0.60 × F`. The Intelligence Index v5.1 (`aa_intelligence_index_v5_1`) is reported alongside T and F where published and is **not** part of this composite. Sort descending before rounding to one decimal. The main table sits near the top of `AgenticModels-ranking.md` with columns Rank, Score, Model ID, Effort, Terminal-Bench 4.1, FrontierCode 2.0, AA Intelligence Index v5.1, Sensitivity (no TB4.0 column); the Score values are bold and link to each row's source, and the FrontierCode 2.0 values are plain. For measured rows, show the Sensitivity range obtained by weighting F at 40% and 80% with the balance on T. This shows how the choice of weights affects the score. The provisional table lives in `notes/provisional-and-unranked.md`, and the cross-benchmark fit statements and calibration table live in `notes/methods.md`; dated method/reporting/catalog changes live in `notes/changes.md`.

**If only F is missing**, reuse the frozen regression in `fit` for comparable TB4.1 results. Compute `fc_estimate = a + b × T`, then use that estimate in the score. For example, T = 33 predicts F ≈ 25.42 and a composite of 28.45. Keep `fc` and `measured_rank` null, set `estimated` to true, and show the row in the provisional table. Replace it when matched measurements appear.

For the current fit, the approximate 90% prediction half-width in F points is

```text
h = t90 × residualSD × sqrt(1 + 1/n + (T − mx)²/xx)
```

Clamp the two F endpoints to 0–100, convert each to a composite with T fixed, and label the interval in `range_type`. `t90` is the 95th percentile of Student's t with n − 2 degrees of freedom and is stored in `fit` (1.701 for the 30-model TB4.1 fit of 2026-12-20). That fit's leave-one-model-out error is about 6.75 F points. Treat close estimates as uncertain.

**If T is missing or the identity is unclear**, leave the row unranked unless a defensible proxy exists. Name the proxy, link its evidence and explain the mismatch. Keep proxies provisional. Never copy a sibling's score silently, invent an effort uplift, invert the regression or treat missing data as zero.

**For a new benchmark or deliberate refit**, collect matched results across several overlapping models spanning the target range. Use one comparable configuration per model, fit the missing metric from the observed one, and test by holding out each model in turn. Save the pairs, coefficients, residual spread, R² and prediction error. Recompute intervals with the new degrees of freedom and refresh all affected estimates together. If overlap or predictive accuracy is inadequate, leave gaps visible.

## 3. Refresh Go token values

Use the base **Go** tab in [OpenCode's usage limits](https://dev.opencode.ai/docs/console/go/). In `OpenCode-Go-token-value.json`, divide each model's monthly dollar allowance by each price per million tokens. A $15 allowance at $0.50 per million output tokens gives 30M output. Input, output and cache reads are alternative uses of the same allowance.

Keep separate rows for context tiers and peak hours. Check promotion dates and list free and unpriced models separately. Sort `OpenCode-Go-token-value.md` by unrounded output millions, highest first.

## 4. Verify and date the update

Parse both JSON files. Check for duplicate configurations, recalculate scores and token totals, and compare the Markdown ranks, counts, links and recommendations with the data (including the Intelligence Index v5.1 column against `aa_intelligence_index_v5_1`; the ranked table is in `AgenticModels-ranking.md`, the provisional table in `notes/provisional-and-unranked.md`, and the calibration table and fit statements in `notes/methods.md`). Only measured rows receive a `measured_rank`. Update the relevant snapshot dates and set `last-updated-date.txt` to `Updated on YYYY-MM-DD` using the actual update date.

Run `python3 model-rankings/scripts/check_rankings.py` (standard library only) to check the JSON, the report tables (ranked table in `AgenticModels-ranking.md`; provisional table and calibration table in `notes/`), the generated fit statements and this guide's worked example. It does not check free-form prose; compare stated counts, crossover weights, practical-choice scores and recommendations with the data by hand. Add `--sources` to re-read the Artificial Analysis pages and the live Go model list. It exits non-zero on any failure; warnings, such as a frozen calibration pair that differs from a current row, are for review.
