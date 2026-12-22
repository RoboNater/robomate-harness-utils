#!/usr/bin/env python3
"""Check the model-rankings data and reports for internal consistency (UPDATING.md step 4).

Usage (from the repository root or anywhere):

    python3 model-rankings/scripts/check_rankings.py            # offline checks
    python3 model-rankings/scripts/check_rankings.py --sources  # also re-read the public sources

Offline checks
  AgenticModels-evidence.json
    - no duplicate (id, effort) configurations; missing-T rows are not also ranked
    - `fit` recomputes from `calibration_pairs` (a, b, R², residual SD, mx, xx, leave-one-out RMSE, df, t90,
      mean-only baseline); `legacy_tb40_fit` recomputes from its pairs; `fit_selection` figures recompute
    - calibration pairs are exactly one configuration per measured model, at its highest measured effort.
      This FAILS when the fit was refit in this update (`fit_snapshot` == `as_of`) and WARNS otherwise,
      because the fit is frozen between deliberate refits; so does a pair whose values differ from the row
    - the `t_benchmark` rationale statistics (TB4.1 − TB4.0) recompute from `tb` and `tb40_legacy`
    - every score is 0.4·T + 0.6·F; measured ranges weight F at 40% and 80%
    - every configuration carries `aa_intelligence_index_v5_1` (a number in 0–100, or null where
      Artificial Analysis publishes no Intelligence Index v5.1 score); it is reported alongside
      T and F and never enters the score
    - every estimate is a + b·T with the clamped 90% prediction interval
    - `order` follows the unrounded score; `measured_rank` goes only to measured rows
  AgenticModels-ranking.md; notes/provisional-and-unranked.md; notes/methods.md
    - the ranked table (in AgenticModels-ranking.md, columns Rank, Score, Model ID, Effort,
      Terminal-Bench 4.1, FrontierCode 2.0, AA Intelligence Index v5.1, Sensitivity; no TB4.0
      column), the provisional table (notes/provisional-and-unranked.md) and the calibration
      table (notes/methods.md) match the JSON row for row (values as printed; the emphasized
      Score links and the provisional Evidence links equal each row's `source`)
    - the generated fit statements (F-hat, R², residual SD, LOO RMSE, baseline, half-width formula and
      the legacy fit line, in notes/methods.md) match `fit` and `legacy_tb40_fit`
  UPDATING.md
    - the worked example (T = 33 → F, C), the stored t90 and the LOO error quoted match `fit`
  OpenCode-Go-token-value.json / .md
    - every *_million = monthly allowance ÷ rate, for paid, fast-endpoint and upstream-removed rows
    - paid rows are sorted by unrounded output millions, and the Output-sorted Markdown copy keeps
      that order; the paid table appears twice, the other copy sorted by Rank ascending ("—" last)
    - the paid copies carry Rank, Score as their left-most columns, taken from the main ranking
      table at each model's highest measured effort ("—" for a model with no measured configuration);
      every Markdown token-table row matches its JSON row, and each table lists every row of
      the JSON list it shows (paid, fast-endpoint or upstream-removed)
  last-updated-date.txt reads "Updated on YYYY-MM-DD" (WARNING if it differs from the JSON as_of dates)

--sources (network)
  - fetches each ranked row's Artificial Analysis page and compares T (TB4.1), the legacy TB4.0 value,
    FC2 and the Intelligence Index v5.1 value (`aa_intelligence_index_v5_1`, rounded to one decimal)
    with the record for the same effort tag ("Reported reasoning" = untagged record)
  - fetches https://opencode.ai/inference/go/v1/models and compares allowances and base rates for
    token rows that carry an `id` (fast endpoints and upstream-removed rows are expected to be absent)

Not covered: free-form prose such as stated counts, crossover weights, practical-choice scores and
recommendations. Recheck those by hand against the data after every update.

Exit status is 1 when any check fails; warnings do not fail the run.
"""
import argparse
import json
import math
import os
import re
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
TOL = 1e-6
UA = "model-rankings-check/1.0"

failures, warnings = [], []


def fail(msg):
    failures.append(msg)


def warn(msg):
    warnings.append(msg)


def check(cond, msg):
    if not cond:
        fail(msg)
    return cond


def close(a, b, tol=TOL):
    return a is not None and b is not None and abs(a - b) <= tol


# ---------------------------------------------------------------- statistics
def t_quantile(p, df):
    """Student t quantile by bisection on a Simpson-integrated CDF (no SciPy needed)."""
    c = math.exp(math.lgamma((df + 1) / 2) - math.lgamma(df / 2)) / math.sqrt(df * math.pi)

    def cdf(t):
        n = 4000
        h = t / n
        f = lambda x: c * (1 + x * x / df) ** (-(df + 1) / 2)
        s = f(0) + f(t) + sum((4 if i % 2 else 2) * f(i * h) for i in range(1, n))
        return 0.5 + s * h / 3

    lo, hi = 0.0, 20.0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if cdf(mid) < p else (lo, mid)
    return (lo + hi) / 2


def ols(xs, ys):
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    xx = sum((x - mx) ** 2 for x in xs)
    b = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / xx
    a = my - b * mx
    sse = sum((y - a - b * x) ** 2 for x, y in zip(xs, ys))
    sst = sum((y - my) ** 2 for y in ys)
    return dict(n=n, a=a, b=b, mx=mx, xx=xx, r2=1 - sse / sst, residualSD=math.sqrt(sse / (n - 2)))


def loo_rmse(xs, ys):
    errs = []
    for i in range(len(xs)):
        f = ols(xs[:i] + xs[i + 1:], ys[:i] + ys[i + 1:])
        errs.append(ys[i] - (f["a"] + f["b"] * xs[i]))
    return math.sqrt(sum(e * e for e in errs) / len(errs))


# ---------------------------------------------------------------- markdown helpers
def md_tables(md):
    """Yield (header_cells, rows_of_cells, preceding_heading) for every pipe table."""
    lines = md.split("\n")
    heading = ""
    i = 0
    while i < len(lines):
        line = lines[i]
        if line.startswith("#"):
            heading = line.lstrip("#").strip()
        if line.startswith("|") and i + 1 < len(lines) and re.match(r"^\|[\s:|-]+\|\s*$", lines[i + 1]):
            header = [c.strip() for c in line.strip().strip("|").split("|")]
            rows = []
            j = i + 2
            while j < len(lines) and lines[j].startswith("|"):
                rows.append([c.strip() for c in lines[j].strip().strip("|").split("|")])
                j += 1
            yield header, rows, heading
            i = j
            continue
        i += 1


def num(cell):
    """Parse '1,428.57', '**300**', '$60', '$0.002' -> float; '—' -> None."""
    s = cell.replace("*", "").replace(",", "").replace("$", "").strip()
    if s in ("—", "-", ""):
        return None
    return float(s)


def f1(x):
    return "—" if x is None else f"{x:.1f}"


def suffix(row_id):
    return row_id.replace("opencode-go/", "") + ("" if row_id.startswith("opencode-go/") else "†")


# ---------------------------------------------------------------- evidence checks
EFFORT_RANK = {"persistent": 6, "max": 5, "xhigh": 4, "high": 3, "medium": 2, "low": 1, "minimal": 0}


def loo_on(pool, evalset):
    """RMSE predicting each model in evalset from a fit on pool without that model."""
    errs = []
    for p in evalset:
        rest = [q for q in pool if q is not p]
        g = ols([q["tb"] for q in rest], [q["fc"] for q in rest])
        errs.append(p["fc"] - (g["a"] + g["b"] * p["tb"]))
    return math.sqrt(sum(e * e for e in errs) / len(errs)), len(errs)


def check_fit_selection(fs, pairs, R):
    go = [p for p in pairs if p["id"].startswith("opencode-go/")]
    cmp_ = [p for p in pairs if not p["id"].startswith("opencode-go/")]
    for key, val in fs.items():
        m = re.fullmatch(r"held_out_go_models(?:_tb41_at_most_(\d+))?_loo_rmse", key)
        if m:
            lim = float(m.group(1)) if m.group(1) else None
            ev_all = [p for p in go if lim is None or p["tb"] <= lim]
            a_, n_ = loo_on(pairs, ev_all)
            g_, _ = loo_on(go, ev_all)
            check((round(a_, 2), round(g_, 2), n_) == (val["all_model_fit"], val["go_only_fit"], val["n"]),
                  f"fit_selection.{key} {val} != recomputed all-model {a_:.2f}, Go-only {g_:.2f}, n {n_}")
    if "held_out_comparators_loo_rmse_all_model_fit" in fs and cmp_:
        a_, _ = loo_on(pairs, cmp_)
        check(round(a_, 2) == fs["held_out_comparators_loo_rmse_all_model_fit"],
              f"fit_selection comparator LOO {fs['held_out_comparators_loo_rmse_all_model_fit']} != {a_:.2f}")
    if fs.get("provisional_sensitivity"):
        g = ols([p["tb"] for p in go], [p["fc"] for p in go])
        rows = {(r["id"], r["effort"]): r for r in R}
        for s_ in fs["provisional_sensitivity"]:
            r = rows.get((s_["id"], s_["effort"]))
            if not check(r is not None and r["estimated"], f"fit_selection sensitivity row {s_['id']} {s_['effort']} is not provisional"):
                continue
            fg = g["a"] + g["b"] * r["tb"]
            exp = dict(fc_estimate_all_models=round(r["fc_estimate"], 2), fc_estimate_go_only=round(fg, 2),
                       score_all_models=round(r["score"], 2), score_go_only=round(0.4 * r["tb"] + 0.6 * fg, 2))
            check(all(s_.get(k) == v for k, v in exp.items()), f"fit_selection sensitivity {s_['id']} {s_['effort']} != {exp}")


def check_evidence(d):
    R = d["ranked_configurations"]
    missing = d.get("unranked_configurations_missing_t", [])

    m = re.search(r"C\s*=\s*([0-9.]+)\*(\S+?)\+([0-9.]+)\*(\S+)", d.get("method", ""))
    check(m and float(m.group(1)) == 0.4 and float(m.group(3)) == 0.6,
          f"method {d.get('method')!r} is not C = 0.4*T + 0.6*F")

    seen = {}
    for r in R + missing:
        k = (r["id"], r["effort"])
        check(k not in seen, f"duplicate configuration {k}")
        seen[k] = r
    for r in missing:
        check(r.get("tb") is None, f"missing-T row has a T value: {r['id']} {r['effort']}")
    for r in R + missing:
        ii = r.get("aa_intelligence_index_v5_1", "absent")
        check(ii != "absent" and (ii is None or 0 <= ii <= 100),
              f"aa_intelligence_index_v5_1 missing or out of range: {r['id']} {r['effort']} = {ii!r}")

    # fit
    refit_now = d.get("fit_snapshot") == d.get("as_of")
    f = d["fit"]
    pairs = d["calibration_pairs"]
    ids = [p["id"] for p in pairs]
    check(len(ids) == len(set(ids)), "calibration_pairs has more than one configuration for a model")
    xs, ys = [p["tb"] for p in pairs], [p["fc"] for p in pairs]
    g = ols(xs, ys)
    g["looRMSE"] = loo_rmse(xs, ys)
    for k in ["n", "a", "b", "r2", "residualSD", "mx", "xx", "looRMSE"]:
        check(close(f.get(k), g[k], 1e-6), f"fit.{k} = {f.get(k)} but calibration_pairs give {g[k]}")
    check(f.get("df") == g["n"] - 2, f"fit.df = {f.get('df')}, expected n - 2 = {g['n'] - 2}")
    t90 = t_quantile(0.95, g["n"] - 2)
    check(close(f.get("t90"), t90, 1e-3), f"fit.t90 = {f.get('t90')}, expected t(0.95, {g['n'] - 2}) = {t90:.4f}")
    rows_by_key = {(r["id"], r["effort"]): r for r in R}
    for p in pairs:
        r = rows_by_key.get((p["id"], p["effort"]))
        if r and (r["tb"] != p["tb"] or r["fc"] != p["fc"]):
            (fail if refit_now else warn)(
                f"calibration pair {p['id']} {p['effort']} (T={p['tb']}, F={p['fc']}) differs from the current row "
                f"(T={r['tb']}, F={r['fc']})" + ("" if refit_now else "; expected while the fit is frozen, refit deliberately if needed"))

    # pair selection: one per measured model, at its highest measured effort
    best = {}
    for r in R:
        if not r["estimated"]:
            k = EFFORT_RANK.get(effort_tag(r["effort"]) or "", 0)
            if r["id"] not in best or k > best[r["id"]][0]:
                best[r["id"]] = (k, r)
    report = fail if refit_now else warn
    why = "" if refit_now else " (fit frozen since %s; expected until the next deliberate refit)" % d.get("fit_snapshot")
    extra, absent = sorted(set(ids) - set(best)), sorted(set(best) - set(ids))
    if extra or absent:
        report(f"calibration pairs do not match the measured models: not measured now {extra}, no pair {absent}{why}")
    for p in pairs:
        if p["id"] in best and best[p["id"]][1]["effort"] != p["effort"]:
            report(f"calibration pair {p['id']} uses {p['effort']!r}, but its highest measured effort is "
                   f"{best[p['id']][1]['effort']!r}{why}")

    if "looRMSE_mean_only_baseline" in f:
        base = math.sqrt(sum((ys[i] - (sum(ys) - ys[i]) / (len(ys) - 1)) ** 2 for i in range(len(ys))) / len(ys))
        check(close(f["looRMSE_mean_only_baseline"], base), f"fit.looRMSE_mean_only_baseline != {base}")

    lf, lp = d.get("legacy_tb40_fit"), d.get("legacy_tb40_calibration_pairs")
    if lf is not None:
        if check(bool(lp), "legacy_tb40_fit present without legacy_tb40_calibration_pairs"):
            lx, ly = [q["tb"] for q in lp], [q["fc"] for q in lp]
            lg = ols(lx, ly)
            lg["looRMSE"] = loo_rmse(lx, ly)
            for k in ["n", "a", "b", "r2", "residualSD", "mx", "xx", "looRMSE"]:
                check(close(lf.get(k), lg[k], 1e-6), f"legacy_tb40_fit.{k} = {lf.get(k)} but its pairs give {lg[k]}")

    fs = d.get("fit_selection")
    if fs:
        check_fit_selection(fs, pairs, R)

    tbm = d.get("t_benchmark")
    if tbm and "rationale" in tbm:
        both = [r for r in R + missing if r.get("tb") is not None and r.get("tb40_legacy") is not None]
        m = re.search(r"Across the (\d+) configurations.*?averaged ([+-]?\d+(?:\.\d+)?) points \(SD (\d+(?:\.\d+)?), range "
                      r"([+-]?\d+(?:\.\d+)?) to ([+-]?\d+(?:\.\d+)?); Pearson r (\d+(?:\.\d+)?)\)", tbm["rationale"])
        if not m:
            warn("t_benchmark.rationale wording changed; its statistics were not checked")
        elif both:
            dd = [r["tb"] - r["tb40_legacy"] for r in both]
            x, y = [r["tb40_legacy"] for r in both], [r["tb"] for r in both]
            mean = sum(dd) / len(dd)
            sdv = math.sqrt(sum((v - mean) ** 2 for v in dd) / (len(dd) - 1))
            mx_, my_ = sum(x) / len(x), sum(y) / len(y)
            pr = sum((a_ - mx_) * (b_ - my_) for a_, b_ in zip(x, y)) / math.sqrt(
                sum((a_ - mx_) ** 2 for a_ in x) * sum((b_ - my_) ** 2 for b_ in y))
            got = (int(m.group(1)), float(m.group(2)), float(m.group(3)), float(m.group(4)), float(m.group(5)), float(m.group(6)))
            exp = (len(both), round(mean, 2), round(sdv, 2), round(min(dd), 1), round(max(dd), 1), round(pr, 4))
            check(got == exp, f"t_benchmark.rationale statistics {got} != recomputed {exp}")

    # rows
    a, b, sd, n, mx, xx = f["a"], f["b"], f["residualSD"], f["n"], f["mx"], f["xx"]
    for r in R:
        tag = f"{r['id']} {r['effort']}"
        T = r["tb"]
        if not check(T is not None, f"ranked row without T: {tag}"):
            continue
        if r["estimated"]:
            check(r["fc"] is None and r["measured_rank"] is None, f"estimated row has fc or measured_rank: {tag}")
            fe = a + b * T
            h = f["t90"] * sd * math.sqrt(1 + 1 / n + (T - mx) ** 2 / xx)
            lo, hi = max(0.0, fe - h), min(100.0, fe + h)
            check(close(r["fc_estimate"], fe), f"fc_estimate {r['fc_estimate']} != a + b*T = {fe}: {tag}")
            exp_score, exp_range = 0.4 * T + 0.6 * fe, [0.4 * T + 0.6 * lo, 0.4 * T + 0.6 * hi]
        else:
            check(r["fc"] is not None and r["fc_estimate"] is None, f"measured row lacks fc or has fc_estimate: {tag}")
            F = r["fc"]
            exp_score, exp_range = 0.4 * T + 0.6 * F, sorted([0.6 * T + 0.4 * F, 0.2 * T + 0.8 * F])
        check(close(r["score"], exp_score), f"score {r['score']} != {exp_score}: {tag}")
        check(len(r["range"]) == 2 and all(close(x, y) for x, y in zip(r["range"], exp_range)),
              f"range {r['range']} != {exp_range}: {tag}")
        if r.get("snapshot") != d.get("as_of"):
            warn(f"row snapshot {r.get('snapshot')} differs from as_of {d.get('as_of')}: {tag}")

    check([r["order"] for r in R] == list(range(1, len(R) + 1)), "order is not 1..N in list order")
    for x, y in zip(R, R[1:]):
        check(x["score"] > y["score"] or (close(x["score"], y["score"], 1e-12) and (x["id"], x["effort"]) <= (y["id"], y["effort"])),
              f"not sorted by unrounded score: {x['id']} {x['effort']} before {y['id']} {y['effort']}")
    measured = [r for r in R if not r["estimated"]]
    check([r["measured_rank"] for r in measured] == list(range(1, len(measured) + 1)),
          "measured_rank is not 1..M over measured rows in order")
    return measured, [r for r in R if r["estimated"]]


def check_ranking_md(md, methods_md, prov_md, d, measured, provisional):
    tables = list(md_tables(md))
    def col(header, *keys):
        """Index of the first header containing any key (case-insensitive), or None."""
        for i, h in enumerate(header):
            if any(k in h.lower() for k in keys):
                return i
        return None

    ranked = [t for t in tables if t[0] and t[0][0] == "Rank"]
    if check(len(ranked) == 1, f"expected one ranked table (header starting '| Rank |'), found {len(ranked)}"):
        header, rows, _ = ranked[0]
        want_header = ["Rank", "Score", "Model ID", "Effort", "Terminal-Bench 4.1",
                       "FrontierCode 2.0", "AA Intelligence Index v5.1", "Sensitivity"]
        cols_ok = check([h.replace("*", "").strip() for h in header] == want_header,
                        f"ranked table header {header} != {want_header} (Score second, no TB4.0 column)")
        check(len(rows) == len(measured), f"ranked table has {len(rows)} rows, JSON has {len(measured)} measured rows")
        for cells, r in zip(rows, measured) if cols_ok else []:
            link = re.match(r"\[\*\*(.*?)\*\*\]\((.*?)\)", cells[1])
            got = [cells[0], link.group(1) if link else cells[1].replace("*", ""), cells[2], cells[3],
                   cells[4], cells[5], cells[6], cells[7]]
            exp = [str(r["measured_rank"]), f1(r["score"]), suffix(r["id"]), r["effort"], f1(r["tb"]),
                   f1(r["fc"]), f1(r.get("aa_intelligence_index_v5_1")),
                   f"{r['range'][0]:.1f}–{r['range'][1]:.1f}"]
            check(got == exp, f"ranked table row {cells[:3]} != JSON {exp}")
            check(bool(link) and link.group(2) == r["source"],
                  f"ranked table Score link for {cells[2]} {cells[3]} != source (Score must be bold-linked)")
            check("](" not in cells[5], f"ranked table FrontierCode 2.0 cell for {cells[2]} {cells[3]} is a link; Score is emphasized instead")

    prov_tables = list(md_tables(prov_md))
    prov = [t for t in prov_tables if any("Estimated F" in h for h in t[0])]
    if check(len(prov) == 1, f"expected one provisional table (an 'Estimated F' column), found {len(prov)}"):
        header, rows, _ = prov[0]
        ii_col = col(header, "intelligence index")
        check(ii_col is not None, "provisional table has no Intelligence Index column")
        est_c_col = col(header, "estimated c")
        range_col = col(header, "interval")
        ev_col = col(header, "evidence")
        cols_ok = check(est_c_col is not None and range_col is not None and ev_col is not None,
                        "provisional table lacks Estimated C, interval or Evidence columns")
        check(len(rows) == len(provisional), f"provisional table has {len(rows)} rows, JSON has {len(provisional)} estimated rows")
        for cells, r in zip(rows, provisional) if cols_ok else []:
            got = [cells[0], cells[1], cells[2], cells[3]] + \
                ([cells[ii_col]] if ii_col is not None else []) + [cells[est_c_col], cells[range_col]]
            exp = [suffix(r["id"]), r["effort"], f1(r["tb"]), f1(r["fc_estimate"])] + \
                ([f1(r.get("aa_intelligence_index_v5_1"))] if ii_col is not None else []) + \
                [f1(r["score"]), f"{r['range'][0]:.1f}–{r['range'][1]:.1f}"]
            check(got == exp, f"provisional table row {cells[:2]} != JSON {exp}")
            link = re.search(r"\]\((.*?)\)", cells[ev_col]) if ev_col is not None and len(cells) > ev_col else None
            check(bool(link) and link.group(1) == r["source"], f"provisional Evidence link for {cells[0]} {cells[1]} != source")

    cal = [t for t in md_tables(methods_md) if t[0] and t[0][0].lower().startswith("calibration")]
    if cal:
        _, rows, _ = cal[0]
        exp = sorted((suffix(p["id"]) + " · " + p["effort"], f1(p["tb"]), f1(p["fc"])) for p in d["calibration_pairs"])
        check(sorted(tuple(c[:3]) for c in rows) == exp, "calibration table does not match calibration_pairs")
    else:
        warn("no calibration table found in notes/methods.md")

    f = d["fit"]
    stmts = [f"F-hat = {f['a']:.3f} + {f['b']:.4f} × T", f"R² = {f['r2']:.3f}; residual SD = {f['residualSD']:.2f} FC points",
             f"RMSE = {f['looRMSE']:.2f} FC points", f"{f['t90']:.3f} × residual SD × sqrt(1 + 1/{f['n']} + (T − {f['mx']:.4f})²/{f['xx']:.4f})"]
    if "looRMSE_mean_only_baseline" in f:
        stmts.append(f"against {f['looRMSE_mean_only_baseline']:.2f}")
    lf = d.get("legacy_tb40_fit")
    if lf:
        stmts.append(f"F-hat = {lf['a']:.3f} + {lf['b']:.4f} × TB4.0; R² = {lf['r2']:.3f}; leave-one-model-out RMSE {lf['looRMSE']:.2f}")
    for s_ in stmts:
        check(s_ in methods_md, f"notes/methods.md lacks the fit statement '{s_}'")

    if f"{len(measured)} measured configurations" not in md:
        warn(f"ranking text never says '{len(measured)} measured configurations'; check the stated counts")


def check_updating(up, d):
    f = d["fit"]
    m = re.search(r"T = (\d+(?:\.\d+)?) predicts F ≈ (\d+(?:\.\d+)?) and a composite of (\d+(?:\.\d+)?)", up)
    if m:
        T = float(m.group(1))
        F = f["a"] + f["b"] * T
        check((float(m.group(2)), float(m.group(3))) == (round(F, 2), round(0.4 * T + 0.6 * F, 2)),
              f"UPDATING.md worked example {m.group(0)!r}; fit gives F ≈ {F:.2f}, C {0.4 * T + 0.6 * F:.2f}")
    else:
        warn("UPDATING.md worked example not found; not checked")
    m = re.search(r"\((\d+(?:\.\d+)?) for the (\d+)-model", up)
    if m:
        check((float(m.group(1)), int(m.group(2))) == (round(f["t90"], 3), f["n"]),
              f"UPDATING.md quotes t90 {m.group(1)} for {m.group(2)} models; fit has {f['t90']:.3f}, n {f['n']}")
    else:
        warn("UPDATING.md t90 statement not found; not checked")
    m = re.search(r"leave-one-model-out error is about (\d+(?:\.\d+)?) F points", up)
    if m:
        check(float(m.group(1)) == round(f["looRMSE"], 2), f"UPDATING.md quotes LOO error {m.group(1)}; fit has {f['looRMSE']:.2f}")
    else:
        warn("UPDATING.md LOO error statement not found; not checked")


# ---------------------------------------------------------------- token-value checks
TOKEN_COLS = {
    "usage allowance": "monthly_allowance_usd", "console allowance": "monthly_allowance_usd",
    "go allowance": "monthly_allowance_usd", "monthly allowance": "monthly_allowance_usd",
    "input rate": "input_usd_per_million", "output rate": "output_usd_per_million",
    "cache read rate": "cache_read_usd_per_million",
    "input m/month": "input_million", "output m/month ↓": "output_million", "output m/month": "output_million",
    "cache read m/month": "cache_read_million",
}

# Paid token display name (context-tier / peak suffixes stripped) -> evidence id, for the
# Rank/Score columns taken from the main ranking table. Extend when a paid model is added;
# check_tokens fails for a paid row with no entry here.
TOKEN_MODEL_IDS = {
    "Hy4 flash": "opencode-go/hy4-flash", "MiMo-V2.6-Flash": "opencode-go/mimo-v2.6-flash",
    "Muse Ember 1.1": "opencode-go/muse-ember-1.1", "DeepSeek V4.1 Flash 1214": "opencode-go/deepseek-v4.1-flash",
    "GLM-5.3-Flash": "opencode-go/glm-5.3-flash", "Qwen3.8 Flash": "opencode-go/qwen3.8-flash",
    "LongCat-2.5": "opencode-go/longcat-2.5", "MiniMax M3": "opencode-go/minimax-m3",
    "GLM-5.3": "opencode-go/glm-5.3", "Qwen3.7 Plus": "opencode-go/qwen3.7-plus",
    "MiniMax M3.1 Flash": "opencode-go/minimax-m3.1-flash", "Claude Haiku 5.5": "opencode-go/claude-haiku-5-5",
    "GPT-6 Luna": "opencode-go/gpt-6-luna", "Hy4": "opencode-go/hy4", "Step 5": "opencode-go/step-5",
    "MiMo-V2.6-Pro": "opencode-go/mimo-v2.6-pro", "GPT-5.6 Luna": "opencode-go/gpt-5.6-luna",
    "DeepSeek V4 Pro": "opencode-go/deepseek-v4-pro", "Kimi K3.1 Pro": "opencode-go/kimi-k3.1-pro",
    "MiniMax M4": "opencode-go/minimax-m4", "GLM-5.4": "opencode-go/glm-5.4",
    "Qwen4 Max": "opencode-go/qwen4-max", "Grok 4.7": "opencode-go/grok-4.7",
    "Qwen3.8 Max": "opencode-go/qwen3.8-max", "Kimi K3": "opencode-go/kimi-k3",
    "Gemini 4 Argon": "opencode-go/gemini-4-argon",
}


def token_base_model(name):
    n = re.sub(r"\s*\(≤.*$", "", name)
    n = re.sub(r"\s*\(>.*$", "", n)
    return re.sub(r"\s*—\s*(off-peak|peak)$", "", n).strip()


def check_tokens(t, md, d):
    lists = {k: t.get(k, []) for k in ("paid_rows", "fast_endpoint_rows", "upstream_removed_models")}
    by_name = {}
    for lname, rows in lists.items():
        for r in rows:
            for kind in ("input", "output", "cache_read"):
                rate = r.get(f"{kind}_usd_per_million")
                if rate:
                    check(close(r.get(f"{kind}_million"), r["monthly_allowance_usd"] / rate),
                          f"{lname} {r['model']}: {kind}_million != allowance / rate")
            check(r["model"] not in by_name, f"token row name repeated: {r['model']}")
            by_name[r["model"]] = r
    out = [r["output_million"] for r in lists["paid_rows"]]
    check(out == sorted(out, reverse=True), "paid_rows are not sorted by unrounded output millions, highest first")

    # Expected Rank/Score per paid row: the model's highest measured effort in the evidence
    # (the same per-model pick as the calibration pairs), or "—" when none is measured.
    best = {}
    for r in d["ranked_configurations"]:
        if not r["estimated"]:
            k = EFFORT_RANK.get(effort_tag(r["effort"]) or "", 0)
            if r["id"] not in best or k > best[r["id"]][0]:
                best[r["id"]] = (k, r)
    paid_names = [r["model"] for r in lists["paid_rows"]]
    want_rank_score = {}
    for name in paid_names:
        eid = TOKEN_MODEL_IDS.get(token_base_model(name))
        check(eid is not None, f"paid token row {name!r} has no TOKEN_MODEL_IDS entry mapping it to an evidence id")
        hit = best.get(eid) if eid else None
        want_rank_score[name] = (str(hit[1]["measured_rank"]), f1(hit[1]["score"])) if hit else ("—", "—")

    def rank_key(cell):
        if cell == "—":
            return float("inf")
        try:
            return float(cell)
        except ValueError:
            return float("inf")

    list_of = {r["model"]: lname for lname, rows in lists.items() for r in rows}
    n_output_copies = n_rank_copies = 0
    for header, rows, heading in md_tables(md):
        model_idx = next((i for i, h in enumerate(header) if h.lower().startswith("model /")), None)
        if model_idx is None:
            continue
        has_rank_score = header[:2] == ["Rank", "Score"]
        if has_rank_score:
            check(model_idx == 2, f"token table '{heading}': Rank/Score are not the left-most columns (model column is {model_idx})")
        cols = [TOKEN_COLS.get(h.replace("*", "").strip().lower()) for h in header]
        names = [c[model_idx] if len(c) > model_idx else "" for c in rows]
        if has_rank_score and any("↓" in h for h in header):
            n_output_copies += 1
            check(names == paid_names, "main (Output-sorted) token table order/names differ from paid_rows")
        elif has_rank_score:
            n_rank_copies += 1
            check(sorted(names) == sorted(paid_names),
                  f"token table '{heading}': Rank-sorted copy does not list each paid row exactly once")
            keys = [rank_key(c[0]) for c in rows]
            check(keys == sorted(keys), f"token table '{heading}' is not sorted by Rank ascending ('—' rows last)")
        for cells in rows:
            name = cells[model_idx] if len(cells) > model_idx else ""
            r = by_name.get(name)
            if not check(r is not None, f"token table '{heading}' row {name!r} has no JSON row"):
                continue
            for cell, key in zip(cells, cols):
                if key:
                    v = num(cell)
                    want = r.get(key)
                    tol = 0.0051 if key.endswith("_million") else 1e-9
                    check(want is not None and v is not None and abs(v - want) <= tol,
                          f"token table '{heading}' {name} {key}: {cell} vs JSON {want}")
            if has_rank_score and name in want_rank_score:
                check(tuple(cells[:2]) == want_rank_score[name],
                      f"token table '{heading}' {name} Rank/Score {cells[:2]} != main ranking table {want_rank_score[name]}")
        in_lists = {list_of[n] for n in names if n in list_of}
        if len(in_lists) == 1:
            lname = in_lists.pop()
            missing_rows = sorted({r["model"] for r in lists[lname]} - set(names))
            check(not missing_rows, f"token table '{heading}' omits {lname} rows {missing_rows}")
    check(n_output_copies == 1,
          f"expected one main token table (a header with '↓') in OpenCode-Go-token-value.md, found {n_output_copies}")
    check(n_rank_copies == 1,
          f"expected one Rank-sorted token table (Rank, Score left-most, no '↓') in OpenCode-Go-token-value.md, found {n_rank_copies}")


# ---------------------------------------------------------------- source checks (network)
def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=60) as resp:
        return resp.geturl(), resp.read().decode("utf-8", "replace")


def aa_records(page):
    s = page.replace('\\"', '"')
    ms = list(re.finditer(r'\{"id":"[0-9a-f-]{36}","slug":"([^"]+)","name":"([^"]+)"', s))
    recs = {}
    for i, m in enumerate(ms):
        seg = s[m.start():(ms[i + 1].start() if i + 1 < len(ms) else len(s))]
        get = lambda k: (re.search(r'"%s":(null|[-0-9.e]+)' % k, seg) or [None, None])[1]
        e = re.search(r'"effort":(null|\{"slug":"([^"]+)")', seg)
        pct = lambda x: None if x in (None, "null") else round(float(x) * 100, 1)
        ii_raw = get("intelligenceIndex")
        recs.setdefault(m.group(1), dict(name=m.group(2), tb40=pct(get("terminalBench40")), tb41=pct(get("terminalBench41")),
                                         fc20=pct(get("frontiercode20")),
                                         ii=None if ii_raw in (None, "null") else round(float(ii_raw), 1),
                                         effort=e.group(2) if e and e.group(2) else None))
    return recs


def effort_tag(label):
    m = re.search(r"\b(persistent|xhigh|max|high|medium|low|minimal)\b", label.lower())
    return m.group(1) if m else None


def check_sources(d, t):
    pages = {}
    R = d["ranked_configurations"] + d.get("unranked_configurations_missing_t", [])
    for r in R:
        tag = f"{r['id']} {r['effort']}"
        if r["source"] not in pages:
            try:
                final, body = fetch(r["source"])
                pages[r["source"]] = (final.rstrip("/").rsplit("/", 1)[1], aa_records(body))
            except Exception as e:  # network errors are failures: the value could not be confirmed
                pages[r["source"]] = (None, {})
                fail(f"could not fetch {r['source']}: {e}")
        release, recs = pages[r["source"]]
        if release is None:
            continue
        cands = [v for s, v in recs.items() if (s == release or s.startswith(release + "-")) and v["effort"] == effort_tag(r["effort"])]
        if len({v["name"] for v in cands}) > 1:
            cands = [v for v in cands if v["fc20"] == r["fc"]] or cands
        if not check(len({v["name"] for v in cands}) == 1,
                     f"{tag}: {len(cands)} Artificial Analysis records for effort {effort_tag(r['effort'])!r} on {release}"):
            continue
        v = cands[0]
        check(v["tb41"] == r["tb"], f"{tag}: T {r['tb']} but Artificial Analysis TB4.1 is {v['tb41']} ({v['name']})")
        check(v["fc20"] == r["fc"], f"{tag}: FC2 {r['fc']} but Artificial Analysis shows {v['fc20']} ({v['name']})")
        if "tb40_legacy" in r:
            check(v["tb40"] == r["tb40_legacy"], f"{tag}: tb40_legacy {r['tb40_legacy']} but Artificial Analysis TB4.0 is {v['tb40']}")
        if "aa_intelligence_index_v5_1" in r:
            check(v["ii"] == r["aa_intelligence_index_v5_1"],
                  f"{tag}: AA II v5.1 {r['aa_intelligence_index_v5_1']} but Artificial Analysis shows {v['ii']} ({v['name']})")

    try:
        _, body = fetch("https://opencode.ai/inference/go/v1/models")
        api = {m["id"]: m for m in json.loads(body)["data"]}
    except Exception as e:
        fail(f"could not fetch the Go model list: {e}")
        return
    for r in t.get("fast_endpoint_rows", []):
        m = api.get(r["id"])
        if not check(m is not None, f"fast endpoint {r['id']} missing from the live Go model list"):
            continue
        check((m.get("go") or {}).get("monthly_usage", {}).get("go") == r["monthly_allowance_usd"],
              f"{r['model']}: allowance differs from the live Go model list")
        if "peak" not in r["model"].lower():
            text = m["cost"]["text"]
            check(close(text["input"]["price"], r["input_usd_per_million"]) and close(text["output"]["price"], r["output_usd_per_million"]),
                  f"{r['model']}: base rates differ from the live Go model list")
    for r in t.get("upstream_removed_models", []):
        if r.get("id") in api:
            warn(f"{r['id']} is listed as upstream-removed but appears in the live Go model list again")


# ---------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--dir", default=ROOT, help="model-rankings directory (default: this script's parent)")
    ap.add_argument("--sources", action="store_true", help="also re-read Artificial Analysis and the Go model list")
    args = ap.parse_args()
    p = lambda name: os.path.join(args.dir, name)

    d = json.load(open(p("AgenticModels-evidence.json"), encoding="utf-8"))
    t = json.load(open(p("OpenCode-Go-token-value.json"), encoding="utf-8"))
    ranking_md = open(p("AgenticModels-ranking.md"), encoding="utf-8").read()
    def read_note(name):
        path = p(os.path.join("notes", name))
        if not os.path.exists(path):
            fail(f"missing {path}")
            return ""
        return open(path, encoding="utf-8").read()
    methods_md = read_note("methods.md")
    prov_md = read_note("provisional-and-unranked.md")
    token_md = open(p("OpenCode-Go-token-value.md"), encoding="utf-8").read()
    stamp = open(p("last-updated-date.txt"), encoding="utf-8").read().strip()
    updating = open(p("UPDATING.md"), encoding="utf-8").read()

    measured, provisional = check_evidence(d)
    check_ranking_md(ranking_md, methods_md, prov_md, d, measured, provisional)
    check_updating(updating, d)
    check_tokens(t, token_md, d)
    m = re.fullmatch(r"Updated on (\d{4}-\d{2}-\d{2})", stamp)
    if check(m, f"last-updated-date.txt is {stamp!r}, expected 'Updated on YYYY-MM-DD'"):
        for name, data in (("evidence", d), ("token-value", t)):
            if data.get("as_of") != m.group(1):
                warn(f"{name} JSON as_of {data.get('as_of')} differs from last-updated-date.txt {m.group(1)}")
    if args.sources:
        check_sources(d, t)

    print(f"{len(measured)} measured + {len(provisional)} provisional configurations, "
          f"{d['fit']['n']} calibration pairs, {len(t.get('paid_rows', []))} paid token rows"
          + (" (sources re-read)" if args.sources else ""))
    for w in warnings:
        print("WARNING:", w)
    for f_ in failures:
        print("FAIL:", f_)
    print(f"{'FAILED' if failures else 'OK'}: {len(failures)} failure(s), {len(warnings)} warning(s)")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
