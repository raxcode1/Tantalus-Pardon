# Pre-registered hypotheses and thresholds

> **Status: DRAFT. Not yet registered.**
> The project owner must review every field marked `☐ TO CONFIRM`, fill it in, set the
> status line to **REGISTERED** with the date, and commit this file **before real data
> collection starts** (README §3, §11.1 Week 0). After it is registered, change it only by
> adding a dated entry to the *Amendments* section. Never edit the original values.

| Field | Value |
|---|---|
| Registered by | ☐ TO CONFIRM |
| Registration date | ☐ TO CONFIRM (YYYY-MM-DD) |
| Commit hash | *(filled in by the commit that registers this file)* |

## 1. Hypotheses and thresholds

The proposed values come from README §3. Confirm each one or replace it.

| ID | Hypothesis | Metric | Proposed | **Registered** |
|---|---|---|---|---|
| H1 | Optimized plans cost meaningfully less than the household's habitual purchases | Median weekly **net** saving (after visit costs) against baseline, % of actual spending | ≥ 10% | ☐ TO CONFIRM |
| H2 | Savings hold up under price uncertainty | Saving at the simulated P90 plan cost | > 0% | ☐ TO CONFIRM |
| H3 | Data-entry effort is acceptable | Minutes per week spent entering or maintaining data (median over weeks) | ≤ 20 min | ☐ TO CONFIRM |
| H4 | Recommendations are practical | Share of recommended items the household actually bought | ≥ 60% | ☐ TO CONFIRM |

## 2. Analysis choices to fix in advance

Results depend on these choices, so fix them now (README §13) to stop them drifting after
the results are known.

| Choice | Options | **Registered** |
|---|---|---|
| Primary baseline for H1 and H2 | **A: same items** (where you shop) / **B: same nutrition** (what you buy). The other one is reported as secondary | ☐ TO CONFIRM |
| Value of time $v$ for the primary analysis (currency/hour) | Any value. The sensitivity analysis always also reports 0, 5, 10 and 20 | ☐ TO CONFIRM |
| Cost per km $\kappa$ | Household's actual vehicle or transport cost | ☐ TO CONFIRM |
| Currency | One currency (README §2.2) | ☐ TO CONFIRM |
| Planning horizon | Default 7 days | ☐ TO CONFIRM |
| Household members (adults only, §2.4) and daily energy targets | Per member; fallback 2,000 kcal/day | ☐ TO CONFIRM |
| Maximum stores per week $K$ | Integer | ☐ TO CONFIRM |
| Stores in scope (3–10, fictional labels such as "Store A" in anything shared) | List | ☐ TO CONFIRM |
| Minimum number of weeks in the analysis | ≥ 4 (README §13) | ☐ TO CONFIRM |

## 3. Measurement definitions

- **H1 net saving (week *w*):** `(actual_spend_w − plan_cost_w) / actual_spend_w`, where
  `plan_cost_w` includes product and visit costs, and `actual_spend_w` includes the visit
  costs of the stores actually visited, priced with the same $v$ and $\kappa$.
- **H2:** the same formula with `plan_cost_w` replaced by the P90 of the Monte Carlo cost
  distribution (README §5.5) for the saved `PlanRun`.
- **H3:** minutes logged in `docs/log.md` for data entry and maintenance (receipt entry,
  product mapping, corrections). Development time is **not** counted.
- **H4:** recommended line items bought ÷ recommended line items. An item counts as bought if
  the same canonical product was bought from any store that week.
- Each week's plan must be generated and its `PlanRun` saved **before** shopping (README §13.2).

## 4. Decision rule (README §3)

- H1–H4 all met → proceed to the roadmap (README §16).
- H1 fails → the price-arbitrage opportunity is too small. Stop or pivot.
- H1 passes but H3 fails → value exists but data acquisition is the bottleneck. Invest in data
  before features.
- Any other combination → record the interpretation in `docs/results.md` before deciding.

Results are descriptive (README §13.3). Every weekly data point, the median and the range are
reported, and negative or null results get the same prominence as positive ones.

## 5. Amendments

*None. Add dated entries here, with a reason, if anything above must change after
registration.*
