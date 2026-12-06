# Tantalus-Pardon

**A decision-support prototype that turns scattered grocery prices into an optimized, explainable shopping plan. It minimizes food spending while meeting general public-health dietary guidelines.**

| | |
|---|---|
| **Project status** | Design complete, implementation not started |
| **Project type** | Validation prototype (proof of value, not production software) |
| **Team** | 1 developer |
| **Time box** | 4 weeks (20 working days) |
| **Operating budget** | ≤ USD 10 per month |
| **Primary language** | Python ≥ 3.12 |
| **License** | To be decided (see [§18](#18-license)) |

> **Health disclaimer.** Tantalus-Pardon is a budgeting and resource-management tool. It uses *general, population-level* dietary guidance, such as that of the World Health Organization (WHO), as constraints on cost optimization. It is **not** medical or dietetic advice. It does not account for allergies, medical conditions, pregnancy, medication, children's needs or any individual requirement. Consult a qualified health professional for personal dietary decisions.

---

## Table of contents

1. [Overview](#1-overview)
2. [Scope](#2-scope)
3. [Hypotheses and success criteria](#3-hypotheses-and-success-criteria)
4. [Functional specification](#4-functional-specification)
5. [Mathematical models](#5-mathematical-models)
6. [Architecture](#6-architecture)
7. [Data](#7-data)
8. [Technology stack and decisions](#8-technology-stack-and-decisions)
9. [Repository layout](#9-repository-layout)
10. [Getting started](#10-getting-started)
11. [Delivery plan](#11-delivery-plan)
12. [Engineering guidelines](#12-engineering-guidelines)
13. [Validation experiment protocol](#13-validation-experiment-protocol)
14. [Risk register](#14-risk-register)
15. [Ethics, privacy and legal](#15-ethics-privacy-and-legal)
16. [Roadmap beyond the prototype](#16-roadmap-beyond-the-prototype)
17. [Glossary](#17-glossary)
18. [License](#18-license)
19. [References](#19-references)

*For the story behind the name — the myth of Tantalus and why this project is his "pardon" — see [§1.3](#13-the-name-the-myth-of-tantalus-and-why-pardon).*

**How to read this document.** Sections 1–3 explain *why* the project exists and how success will be judged. Sections 4–7 define *what* will be built. Sections 8–13 explain *how* to build and validate it. Sections 14–15 cover what can go wrong and what must not be done. If you are the developer, read §3 and §11 before writing any code.

---

## 1. Overview

### 1.1 Problem statement

A household near several food stores faces thousands of product, package-size, store and price combinations, and those prices change weekly. Finding the cheapest set of purchases that still meets basic nutritional requirements is a **constrained combinatorial optimization problem**. It is also complicated by:

- **Uncertainty:** recorded prices go stale and promotions start and end.
- **Travel costs:** visiting an extra store costs time and money.
- **Physical limits:** storage space and shelf life cap how much can be bought in advance.
- **Comparability:** different package sizes, multipacks and "2-for-1" offers hide the real unit price.

People solve this with heuristics ("store X is cheap", "buy what's on sale"). Heuristics are sensible but measurably suboptimal, and they don't show how much is being lost.

### 1.2 Proposed solution

Tantalus-Pardon collects price observations, normalizes them, scores how reliable they are, and solves a **mixed-integer linear program (MILP)**. The program finds the lowest-cost basket, including store-visit costs, that satisfies configurable nutritional constraints. It then measures how robust that plan is under price uncertainty and reports past spending patterns.

Every recommendation is **explainable**: the system shows which constraints drive the cost, how fresh the underlying prices are, and the range of likely outcomes.

### 1.3 The name: the myth of Tantalus and why "Pardon"

#### The myth

Tantalus was a wealthy king of Mount Sipylus and a son of Zeus. He was so favoured that the gods invited him to dine with them on Mount Olympus. He abused that trust. He stole the gods' food and drink (ambrosia and nectar), revealed their secrets to mortals and, in the best-known version of the myth, killed his own son Pelops and served him at a feast to test whether the gods were truly all-knowing.

The gods saw through the horror. They brought Pelops back to life and gave him an ivory shoulder to replace the piece that Demeter, distracted by grief for her daughter Persephone, had eaten. Tantalus was cast into the underworld (Tartarus). There he stands forever in a pool of water that drains away whenever he bends to drink, beneath branches heavy with fruit that pull back whenever he reaches for them. Some versions also hang a huge boulder over his head, so he lives in constant dread.

His punishment gave English the word **tantalize**: to show someone something they want while keeping it out of reach.

#### Why the myth fits the problem

| Element of the punishment | Its counterpart in everyday food shopping |
|---|---|
| **Fruit that pulls back when he reaches for it** | The better deal is always somewhere else: at another store, ended last week, or hidden in a different package size |
| **Water that drains away when he tries to drink** | The food budget runs out before the month does |
| **The boulder hanging overhead** | The constant low-level worry about rising prices and whether the money will last |
| **Too much to grasp** | Hundreds of stores and thousands of prices. The human mind can't do all the calculations needed to spend less and still eat well |

#### Why "Pardon"

Tantalus was never pardoned. His sentence was eternal. The everyday shopper, though, has committed no crime, yet lives under a version of the same sentence: value that is visible but always just out of reach.

**Tantalus-Pardon** is the pardon the myth never granted. Instead of leaving people to chase receding prices by intuition, the system does the calculations people can't do in their heads: it compares, optimizes and simulates. The goal is to bring the fruit back within reach, stop the water from draining away and make the boulder's weight measurable, and so manageable.

The name is also a reminder of the project's ethics. Tantalus's crime was **abusing trust**. Tantalus-Pardon must earn trust instead of exploiting it: transparent calculations, honest uncertainty, no hidden agenda, and a clear boundary that it is never a substitute for medical advice.

---

## 2. Scope

### 2.1 Goals

| ID | Goal |
|---|---|
| G1 | Record, normalize and store food prices from several nearby stores |
| G2 | Produce a minimum-cost weekly shopping plan that meets configurable, guideline-based nutritional constraints and accounts for store-visit costs |
| G3 | Quantify uncertainty: how fresh and reliable the price data is, and how the plan's cost could vary |
| G4 | Analyze past spending (personal inflation, overpayments, category breakdown) |
| G5 | **Produce evidence** on whether the approach saves meaningful money for a realistic data-entry effort |

### 2.2 Non-goals (binding for the prototype)

| Non-goal | Reason |
|---|---|
| Large-scale scraping of retailer websites | Often prohibited by Terms of Service, legally uncertain depending on jurisdiction (e.g. EU database rights) and brittle to maintain. It could use up the entire time box |
| Native mobile applications | Too much overhead for one developer. A responsive web UI is enough for validation |
| Receipt OCR | Open-source OCR on thermal receipts is unreliable. Possible future work |
| Personalized or clinical nutrition | Outside the project's ethical and legal remit |
| Machine-learning price forecasting | Too little data to justify it. Transparent statistical methods are used instead |
| User accounts, multi-tenancy, payments | Not needed to test the hypotheses |
| Multiple currencies | One household works in one currency |

### 2.3 Terminology and design clarifications

The original concept used several terms loosely. These clarifications are part of the specification.

1. **Value, not "profit margin".** Consumers don't earn a margin. The system measures **net savings against a baseline** (§13) and **cost per person-day of guideline-compliant food**.
2. **Optimization and decision theory, not game theory.** Retail prices don't respond to an individual shopper's choices, so there are no strategic opponents and classical game-theoretic equilibrium concepts don't apply. The system uses:
   - **mathematical optimization** (MILP) as its core;
   - **decision theory under uncertainty**, specifically Savage's **minimax-regret** criterion, which treats price movements as a "game against nature". This is the only legitimately game-theory-adjacent component, and it is labelled as such;
   - **probability and statistics** (Bayesian estimation, Monte Carlo simulation, robust outlier detection).
3. **Precision is limited by data, not by theory.** The math is exact given its inputs. Recommendation quality depends on the coverage and freshness of price data, which is the project's main risk (§14).
4. **Realistic scale.** The optimizer scales to hundreds of thousands of prices, but *acquiring* that data doesn't. The prototype targets **50–300 products across 3–10 stores**.
5. **"Trust score" means data reliability.** It measures how well recorded prices agree with verified prices. It is **not** a judgement about a business's honesty (see §15).
6. **"Constantly updated" guidelines** means a **versioned configuration file** that is reviewed by hand and records each source and access date. Automatically interpreting health guidance isn't reliable or safe.

### 2.4 Health boundary

- Constraints come only from general population guidance (WHO, FAO/WHO). The prototype supports **adult household members only**, because WHO targets for children differ by age.
- Guidelines describe *habitual* intake, so constraints are applied to the whole planning horizon (e.g. 7 days) rather than to each day.
- The UI shows the health disclaimer on every page that displays a plan.

---

## 3. Hypotheses and success criteria

The prototype exists to **test** hypotheses, not to confirm them. A negative result is a valid and useful outcome.

| ID | Hypothesis | Metric | Proposed threshold* |
|---|---|---|---|
| H1 | Optimized plans cost meaningfully less than the household's habitual purchases | Median weekly **net** saving (after visit costs) against baseline, in % | ≥ 10% |
| H2 | Savings hold up under price uncertainty | Saving at the simulated 90th-percentile cost (P90) | > 0% |
| H3 | Data-entry effort is acceptable | Minutes per week spent entering or maintaining data | ≤ 20 min |
| H4 | Recommendations are practical | Share of recommended items the household actually bought | ≥ 60% |

\* **Thresholds are proposals.** The project owner must confirm or change them in `docs/hypotheses.md` **before data collection starts**, so the goalposts can't move after the results are known.

**Decision rule at the end of the prototype:**

- H1–H4 met → proceed to the roadmap (§16).
- H1 fails → the price-arbitrage opportunity is too small. Stop or pivot.
- H1 passes but H3 fails → the value exists but data acquisition is the bottleneck. Invest in data before investing in features.

---

## 4. Functional specification

Priorities use **MoSCoW**: **M**ust, **S**hould, **C**ould. If the schedule slips, features are cut from the bottom up (§11.3).

### F1: Store and product registry (Must)

- **Stores:** name, approximate coordinates, and a **visit cost** in money, derived from distance and the value of time (§5.1).
- **Canonical products:** a store-independent definition, e.g. "Milk, semi-skimmed, UHT", with category, food group, base unit (kg, L or piece), perishability and shelf life.
- **Listings:** a specific package of a canonical product at a specific store, e.g. "Store A, own-brand, 1 L".
- **Acceptance criteria:** every listing maps to exactly one canonical product. Unmapped labels are surfaced in a review queue rather than dropped silently.

### F2: Price ledger (Must)

- **Inputs:** manual entry, CSV import (§7.3) and, optionally, the Open Prices API.
- Each observation records price, date, source, a promotion flag and the derived **unit price** (per kg, per L or per piece). Multipacks and multi-buy offers ("2 for 1", "3 for 2") are converted to an effective unit price.
- **Source hierarchy**, from most to least reliable: `receipt` (verified paid price) → `shelf` (seen in store) → `flyer` (advertised) → `crowdsourced`.
- **Acceptance criteria:** CSV import reports every rejected row with a reason. Unit prices are reproducible from raw fields.

### F3: Data reliability score (Should)

- Per store: a Bayesian estimate of how often unverified prices agree with verified receipt prices, with time decay and a credible interval (§5.3).
- Per observation: a **staleness** indicator based on its age.
- **Acceptance criteria:** stores with too little evidence show "insufficient data" instead of a misleading number.

### F4: Basket optimizer (Must)

- Solves the MILP in §5.1 for a chosen horizon (default 7 days) and household.
- **Outputs:** shopping list grouped by store, total product cost, total visit cost, nutritional summary against each constraint, and the **binding constraints** that drive the cost.
- **Infeasible problems** (e.g. constraints that can't be met with the available products) return a readable diagnosis that names the constraints that must be relaxed (§5.1.4).
- **Acceptance criteria:** a 300-listing × 5-store instance solves within a 30-second time limit. Every returned plan passes an independent constraint checker.

### F5: Uncertainty analysis

| Sub-feature | Priority | Output |
|---|---|---|
| F5.1 Monte Carlo cost simulation (§5.5) | Should | P10 / P50 / P90 plan cost and probability of exceeding the budget |
| F5.2 Minimax-regret plan comparison (§5.6) | Could | Most robust plan among candidates, e.g. 1-store vs 3-store |
| F5.3 Stock-up advisor for non-perishables (§5.7) | Could | "Buy *n* units now" or "don't stock up", with the reason |

### F6: Spending analytics (Should)

- Spending by category, store and month.
- **Personal price index** (Laspeyres, §5.8): the household's own inflation rate.
- **Overpayment detection** (§5.8): purchases priced abnormally high compared with other observations of the same product.

---

## 5. Mathematical models

All models are deterministic given their inputs and a random seed. Notation is summarized in each subsection.

### 5.1 Basket optimization (MILP)

This is an extension of the **diet problem** (Stigler, 1945; Dantzig, 1990) with integer package quantities and fixed store-visit costs, a structure similar to the uncapacitated facility-location problem.

#### 5.1.1 Sets and parameters

| Symbol | Meaning |
|---|---|
| $\mathcal{L}$ | Listings (a specific package of a product at a store) |
| $\mathcal{S}$ | Stores; $\mathcal{L}_s$ = listings at store $s$; $s(\ell)$ = store of listing $\ell$ |
| $\mathcal{I}$ | Canonical products; $\mathcal{L}_i$ = listings of product $i$ |
| $\mathcal{N}$ | Constrained nutrients |
| $\hat p_\ell$ | Expected price per package (§5.4) |
| $m_\ell$ | Edible mass per package (g) |
| $a_{\ell n}$ | Amount of nutrient $n$ per package, $= \tfrac{m_\ell}{100}\, v_{i(\ell),n}$, where $v$ is the value per 100 g |
| $e_\ell$ | Energy per package (kcal) |
| $E$ | Household energy target over the horizon, $= H \sum_k E_k$ ($H$ days, $E_k$ daily target of member $k$) |
| $P$ | Number of household members |
| $c_s$ | Visit cost of store $s$: $c_s = 2 d_s \kappa + v\,\tau_s$ (round-trip distance × cost per km + value of time × time). Set $c_s \approx 0$ for a store that is passed anyway |
| $u_\ell$ | Maximum packages of $\ell$ (stock and consumption limit) |
| $M_i$ | Maximum mass of product $i$ that can be eaten before it spoils |
| $K, B$ | Maximum number of stores; optional budget |
| $\delta, \varphi$ | Energy tolerance (default 0.10); maximum energy share of any single product (default 0.25) |

#### 5.1.2 Decision variables

```math
x_\ell \in \mathbb{Z}_{\ge 0} \;\; \text{(packages of listing } \ell\text{)}, \qquad y_s \in \{0,1\} \;\; \text{(store } s \text{ is visited)}
```

#### 5.1.3 Model

```math
\min \;\; \sum_{\ell \in \mathcal{L}} \hat p_\ell\, x_\ell \;+\; \sum_{s \in \mathcal{S}} c_s\, y_s
```

subject to:

```math
\begin{aligned}
&\text{(C1) Energy band:} && (1-\delta)\,E \;\le\; \textstyle\sum_\ell e_\ell x_\ell \;\le\; (1+\delta)\,E \\
&\text{(C2) Absolute nutrient bounds:} && L_n \;\le\; \textstyle\sum_\ell a_{\ell n} x_\ell \;\le\; U_n && \forall n \in \mathcal{N} \\
&\text{(C3) Energy-share bounds:} && k_n \textstyle\sum_\ell a_{\ell n} x_\ell \;\le\; \rho_n \sum_\ell e_\ell x_\ell && \text{(e.g. sugars, fats)} \\
&\text{(C4) Fruit and vegetables:} && \textstyle\sum_{\ell \in \mathcal{L}_{FV}} m_\ell x_\ell \;\ge\; 400\,P\,H \\
&\text{(C5) Diversity:} && \textstyle\sum_{\ell \in \mathcal{L}_i} e_\ell x_\ell \;\le\; \varphi \sum_\ell e_\ell x_\ell && \forall i \in \mathcal{I} \\
&\text{(C6) Store linking:} && x_\ell \;\le\; u_\ell\, y_{s(\ell)} && \forall \ell \in \mathcal{L} \\
&\text{(C7) Store limit:} && \textstyle\sum_s y_s \;\le\; K \\
&\text{(C8) Perishability:} && \textstyle\sum_{\ell \in \mathcal{L}_i} m_\ell x_\ell \;\le\; M_i && \forall i \in \mathcal{I} \\
&\text{(C9) Budget (optional):} && \textstyle\sum_\ell \hat p_\ell x_\ell \;\le\; B
\end{aligned}
```

$k_n$ is the energy density of nutrient $n$: 4 kcal/g for sugars and protein, 9 kcal/g for fats. A minimum energy share, such as protein, uses the same form with the inequality reversed. Because the right-hand side of (C3) and (C5) is itself linear in $x$, these constraints stay linear.

**Modelling notes**

- **Why integers:** rounding a continuous LP solution to whole packages can break constraints or lose optimality. Problems of this size remain tractable as MILPs.
- **Why (C5):** without diversity limits, diet-problem solutions are notoriously monotonous ("eat 14 kg of lentils"). This is a well-known pathology of the original Stigler model.
- **Tight linking:** use $u_\ell$ (a realistic upper bound) instead of an arbitrary large constant in (C6). Smaller constants make the LP relaxation tighter and the solve faster.
- **Solver settings:** time limit of 30 s and a relative MIP gap of 0.5%. Always report the solver status and the gap that was reached.

#### 5.1.4 Explainability and infeasibility

- **Binding constraints:** report each constraint's slack. Zero slack means it is driving the cost.
- **Marginal cost of a constraint:** dual values (shadow prices) aren't defined for a MILP. Estimate them by **finite differences**: relax one constraint by one unit (e.g. 1 g of fibre per person-day), solve again and report the change in cost. This is robust and easy to explain.
- **Infeasibility diagnosis:** solve an **elastic** version of the model with non-negative slack variables on (C1)–(C4), heavily penalized in the objective. Non-zero slacks name the constraints that can't be met with the available products.

### 5.2 Nutritional constraints from public guidance

Default values are for **adults**. They are stored in `config/guidelines.yaml` (§7.4) with source and access date.

| Constraint | Default | Form | Source |
|---|---|---|---|
| Energy | User-entered per member; fallback 2,000 kcal/day (a food-labelling reference value, **not** an individual requirement) | (C1), ±10% | FAO/WHO/UNU (2004) for the principle that requirements vary by person |
| Free sugars | < 10% of energy | (C3), $k=4$ | WHO healthy-diet fact sheet |
| Salt | < 5 g/day, modelled as sodium < 2,000 mg/day (salt ≈ sodium × 2.5) | (C2) upper | WHO (2012) sodium guideline |
| Fruit and vegetables | ≥ 400 g/day, excluding starchy tubers (potatoes, cassava, etc.) | (C4) | WHO healthy-diet fact sheet |
| Dietary fibre | ≥ 25 g/day from naturally occurring sources | (C2) lower | WHO (2023) carbohydrate guideline |
| Total fat | ≤ 30% of energy | (C3), $k=9$ | WHO (2023) total-fat guideline |
| Saturated fat | < 10% of energy | (C3), $k=9$ | WHO (2023) fats guideline |
| Protein | 10–15% of energy | (C3) both bounds, $k=4$ | WHO/FAO (2003), TRS 916 population goals |

**Known data limitations (show these in the UI):**

- **Free sugars aren't reported directly** in common nutrition databases. Total sugars include sugars naturally present in fruit and milk. The prototype approximates free sugars as total sugars from products tagged `free_sugar_source` (confectionery, sweetened beverages, juices, honey, syrups and sweetened products). The overestimate for sweetened dairy errs on the conservative side.
- **Fibre values** depend on the analytical method and differ between databases. Use one database per product consistently.
- Trans fat isn't modelled, because database coverage is poor. Its absence from a plan is not a health claim.

### 5.3 Data reliability score

For store $s$, compare each **unverified** observation (shelf, flyer or crowdsourced) with a **verified** receipt price for the same listing within $W$ days (default 7). Event $k$ is a *match* when the two prices are within relative tolerance $\varepsilon$ (default 3%).

```math
\alpha_s = \alpha_0 + \sum_k w_k\, \mathbb{1}[\text{match}_k], \qquad
\beta_s = \beta_0 + \sum_k w_k\, \mathbb{1}[\neg\text{match}_k], \qquad
w_k = 2^{-\Delta t_k / h_{1/2}}
```

- Prior: $\alpha_0 = \beta_0 = 1$ (uniform). Half-life: $h_{1/2} = 60$ days.
- **Reliability** $R_s = \alpha_s / (\alpha_s + \beta_s)$, the posterior mean of a Beta distribution, shown with its 90% credible interval (5th–95th Beta quantiles).
- If $\sum_k w_k < 5$, show **"insufficient data"**.
- **Use in decisions:** rank stores by the **lower credible bound**, which is conservative. In simulation, widen the price uncertainty of unverified observations from low-reliability stores.

### 5.4 Price estimation and staleness

- **Point estimate $\hat p_\ell$:** the most recent receipt price if it is younger than $T_{\text{fresh}}$ (default 14 days); otherwise the most recent observation from the most reliable available source.
- **Uncertainty:** model log-price as a random walk, so variance grows linearly with age:

```math
\sigma_\ell^2(\Delta t) = \sigma_{\text{src}}^2 + \eta_g^2\, \Delta t
```

$\sigma_{\text{src}}$ is the noise of the source type (0 for receipts). $\eta_g$ is the volatility of category $g$, estimated from changes between consecutive log-prices, with a configurable default when data is sparse.

- **Stated assumption:** promotions make real prices jump and then revert, so a random walk *overstates* long-horizon uncertainty. This is acceptable because it errs towards caution.
- **Storage:** keep prices as **integer minor units** (cents) to avoid floating-point rounding. Convert to floats only for optimization and statistics.

### 5.5 Monte Carlo cost simulation

1. Draw $N$ price scenarios (default $N = 2{,}000$) with a **mean-preserving lognormal**:

```math
\log \tilde p_\ell \sim \mathcal{N}\!\left(\log \hat p_\ell - \tfrac{1}{2}\sigma_\ell^2,\; \sigma_\ell^2\right) \;\;\Rightarrow\;\; \mathbb{E}[\tilde p_\ell] = \hat p_\ell
```

2. Price the fixed plan in each scenario (cheap). Optionally solve again on a subsample of about 100 scenarios to estimate the value of re-planning.
3. Report P10, P50 and P90 cost and $\Pr(\text{cost} > B)$.

**Caveat:** sampling each price independently ignores shared shocks, such as a store-wide price rise, and so **underestimates** tail risk. An optional extension adds a store-level factor $z_s \sim \mathcal{N}(0, \sigma_z^2)$ to every log-price in store $s$. Always fix the random seed so results are reproducible.

### 5.6 Minimax-regret plan comparison

Given candidate plans $\Pi$ (e.g. the optimal plan, the best single-store plan, the household's usual basket) and price scenarios $\Omega$ from §5.5:

```math
R(\pi,\omega) = C(\pi,\omega) - \min_{\pi' \in \Pi} C(\pi',\omega), \qquad
\pi^\star = \arg\min_{\pi \in \Pi} \; \max_{\omega \in \Omega} R(\pi,\omega)
```

- Regret is measured **relative to the candidate set** (Savage, 1951). Adding or removing candidates can change the answer, so always list the candidates.
- The maximum over sampled scenarios is sensitive to extreme draws. Also report **P90 regret** as a more stable companion measure.

### 5.7 Stock-up advisor (non-perishables)

A unit consumed $t$ weeks after purchase saves $(\bar p - p_d) - h\,t$, where $p_d$ is the discounted price, $\bar p$ the expected regular price and $h$ the holding cost per unit per week (storage space, spoilage risk and the opportunity cost of money). Buying is worthwhile only while that saving is positive, and only until the next expected promotion:

```math
t^\star = \frac{\bar p - p_d}{h}, \qquad
Q^\star = \min\!\Big(r \cdot \min\big(T_{\text{shelf}},\; T_{\text{promo}},\; t^\star\big),\; Q_{\max}\Big)
```

where $r$ is the consumption rate (units/week), $T_{\text{shelf}}$ the shelf life, $T_{\text{promo}}$ the expected time to the next comparable promotion (default: shelf life, if unknown) and $Q_{\max}$ the storage capacity. Recommend buying only if $Q^\star$ is at least one package. This simplifies the classical *temporary price discount* problem from inventory theory (Silver, Pyke & Thomas, 2017).

### 5.8 Spending analytics

**Personal price index (Laspeyres).** Base-period quantities $q_{i,0}$ come from the household's own purchases:

```math
I_t = 100 \times \frac{\sum_i p_{i,t}\, q_{i,0}}{\sum_i p_{i,0}\, q_{i,0}}
```

Limitations: a Laspeyres index ignores substitution, so it tends to **overstate** the rise in cost of living. Products that disappear need explicit handling, such as carrying forward the last price or replacing the product with a comparable one, and the method used must be documented.

**Overpayment detection (robust z-score).** For unit prices $x_k$ of the same canonical product in the area over the last $W$ days:

```math
M_k = \frac{0.6745\,(x_k - \tilde x)}{\operatorname{MAD}}, \qquad \text{flag if } M_k > 3.5
```

$\tilde x$ is the median and MAD the median absolute deviation (Iglewicz & Hoaglin, 1993). Require at least 5 observations. If MAD = 0, fall back to a fixed threshold (e.g. 20% above the median).

---

## 6. Architecture

```mermaid
flowchart LR
    subgraph IN["Inputs"]
        CSV["CSV import / manual entry"]
        OPR["Open Prices API (optional)"]
        NUTS["USDA FDC / Open Food Facts"]
        GL["guidelines.yaml"]
    end

    CSV --> ING["ingest: validate, normalize units, match products"]
    OPR --> ING
    NUTS --> ING
    ING --> DB[("SQLite")]

    DB --> EST["estimate: prices, staleness, reliability"]
    EST --> OPT["optimize: basket MILP"]
    GL --> OPT
    OPT --> SIM["simulate: Monte Carlo, regret, stock-up"]
    EST --> SIM
    DB --> ANA["analytics: price index, overpayment, spending"]

    OPT --> UI["Streamlit UI"]
    SIM --> UI
    ANA --> UI
```

**Architectural rules**

1. **Functional core, imperative shell.** `estimate`, `optimize`, `simulate` and `analytics` are pure Python. They take plain data structures and return results, with **no database, network or Streamlit imports**. This keeps the core fast to test and independent of the UI.
2. **One-way dependencies:** `app → services → core`. The core never imports from `app`.
3. **All I/O goes through `ingest`** (files, APIs) and `db` (persistence).
4. **Every computed result records its inputs:** parameters, guideline version, data snapshot timestamp and random seed. Any plan can then be reproduced.

---

## 7. Data

### 7.1 Data model

| Entity | Key fields |
|---|---|
| `Household` | members (daily energy target per adult), horizon days, value of time, cost per km, max stores |
| `Store` | id, display name, latitude, longitude, visit cost (derived or overridden) |
| `CanonicalProduct` | id, name, category, food group, base unit, perishable, shelf-life days, `free_sugar_source` flag |
| `Listing` | id, store id, canonical product id, label, package size, package unit, edible fraction, barcode (optional) |
| `PriceObservation` | id, listing id, price (minor units), currency, observed date, source (`receipt` / `shelf` / `flyer` / `crowdsourced`), promotion flag, promotion end date, unit price (derived) |
| `NutritionProfile` | canonical product id; per 100 g: energy (kcal), protein, total fat, saturated fat, total sugars, fibre (g), sodium (mg); source database and source id |
| `Purchase` | id, observation id, quantity, receipt id |
| `PlanRun` | id, created at, parameters (JSON), guideline version, data snapshot, seed, solver status, MIP gap, result (JSON) |

### 7.2 Data sources and licenses

| Source | Used for | License and obligations |
|---|---|---|
| Household's own receipts and observations | Prices (primary source) | Owned by the user; kept local |
| [USDA FoodData Central](https://fdc.nal.usda.gov/) | Nutrition per 100 g | Public domain (CC0 1.0); USDA asks for credit. The API needs a free data.gov key (`DEMO_KEY` is available for low-volume testing) |
| [Open Food Facts](https://world.openfoodfacts.org/) | Nutrition and barcodes for packaged products | Database under **ODbL 1.0** (attribution + share-alike for derived databases); contents under DbCL; images CC BY-SA |
| [Open Prices](https://prices.openfoodfacts.org/) | Optional crowdsourced prices | Data under **ODbL 1.0**; proof images CC BY-SA 4.0. Check coverage for your area before relying on it. Some API endpoints need authentication |
| WHO / FAO publications | Constraint values | Cited and encoded by hand in `guidelines.yaml` |

**Attribution:** any screen that shows Open Food Facts or Open Prices data must display "© Open Food Facts contributors" (ODbL).

### 7.3 CSV import format

UTF-8, comma-separated, one row per price observation, dates in ISO 8601.

```csv
date,store,label,canonical_product,package_size,package_unit,pack_count,price,currency,quantity,source,is_promo
2026-12-01,Store A,"Own-brand semi-skimmed milk 1 L",milk_semi_skimmed_uht,1,L,1,0.95,EUR,2,receipt,false
2026-12-01,Store A,"Rolled oats 500 g",oats_rolled,500,g,1,1.29,EUR,1,receipt,false
2026-12-03,Store B,"Canned chickpeas 6x400 g",chickpeas_canned_drained,400,g,6,3.90,EUR,1,shelf,true
```

| Column | Rule |
|---|---|
| `package_size` + `package_unit` | Size of **one** unit: `g`, `kg`, `ml`, `L` or `piece` |
| `pack_count` | Units in a multipack (default 1) |
| `price` | Price actually paid (or displayed) for the whole pack, using a decimal point |
| `quantity` | Number of packs bought (receipts only) |
| `canonical_product` | Optional. Rows without it go to the mapping review queue |

Rows that fail validation are **never silently dropped**. They go to an import report with a line number and reason.

### 7.4 Guideline configuration (`config/guidelines.yaml`)

```yaml
version: "2026-12-06"            # bump on every change; stored with each PlanRun
population: adults
sources:
  - id: who_healthy_diet
    title: "WHO – Healthy diet (fact sheet)"
    url: https://www.who.int/news-room/fact-sheets/detail/healthy-diet
    accessed: 2026-12-06
  - id: who_2023_carbohydrate
    title: "WHO – Carbohydrate intake for adults and children (2023)"
    url: https://www.who.int/publications/i/item/9789240073593
    accessed: 2026-12-06
constraints:
  - id: free_sugars
    kind: max_energy_share
    nutrient: free_sugars_proxy   # see README §5.2, known limitations
    kcal_per_g: 4
    value: 0.10
    source: who_healthy_diet
  - id: sodium
    kind: max_per_person_day
    nutrient: sodium_mg
    value: 2000                   # ≈ 5 g salt
    source: who_healthy_diet
  - id: fruit_vegetables
    kind: min_group_mass_per_person_day
    food_group: fruit_veg_non_starchy
    value_g: 400
    source: who_healthy_diet
  - id: fibre
    kind: min_per_person_day
    nutrient: fibre_g
    value: 25
    source: who_2023_carbohydrate
```

The file is validated at start-up against a Pydantic schema. An invalid file stops the application with a clear error. The app never falls back silently to defaults.

---

## 8. Technology stack and decisions

### 8.1 Stack

| Layer | Choice | Rationale |
|---|---|---|
| Language | **Python ≥ 3.12** | One language covers optimization, statistics, data handling and the UI |
| Environment | **uv** | Fast, reproducible dependency management with a lockfile |
| UI | **Streamlit** | Forms, tables and interactive charts in days rather than weeks. Its limited layout control is acceptable for a prototype |
| Optimization modelling | **PuLP** | Readable algebraic modelling. Can switch solvers without code changes |
| Solvers | **HiGHS** (via `highspy`), **CBC** (bundled with PuLP) as fallback | Free, open source and fast enough for this problem size |
| Data | **pandas**, **NumPy** | Standard, well documented |
| Statistics | **SciPy** | Beta quantiles, robust statistics, random-number generation |
| Persistence | **SQLite** via **SQLModel** | No server, no cost, a single file. A later move to PostgreSQL is straightforward |
| Validation | **Pydantic** | Schemas for CSV rows, configuration and API payloads |
| Charts | **Plotly** | Interactive, supported natively by Streamlit |
| Product matching | **RapidFuzz** | Fuzzy-match *suggestions* only; a human confirms every mapping |
| HTTP | **httpx** | Clients for the FoodData Central and Open Prices APIs |
| Quality | **pytest**, **Hypothesis**, **Ruff**, **mypy** (core modules) | Tests, property-based tests, linting and formatting, type checking |
| Packaging | **Docker** | Runs the same way anywhere with one command |

### 8.2 Key decisions

Record each decision as a short Architecture Decision Record (ADR) in `docs/decisions/`.

| ADR | Decision | Alternative rejected | Why |
|---|---|---|---|
| 001 | Streamlit for the UI | FastAPI + React | A second stack would use about 30–40% of the time box. Validation doesn't need a custom front end |
| 002 | SQLite | PostgreSQL | No operations overhead. Single user, single process |
| 003 | PuLP + HiGHS/CBC | Google OR-Tools, commercial solvers | Gentler learning curve, free, and enough for problems of a few thousand variables |
| 004 | No scraping | Retailer scrapers | Legal and ToS risk, maintenance cost, schedule risk |
| 005 | Functional core with no I/O | Logic mixed into UI callbacks | Testability and reproducibility |
| 006 | Prices stored as integer minor units | Floats | Prevents rounding drift in money arithmetic |

---

## 9. Repository layout

```text
tantalus-pardon/
├── README.md
├── pyproject.toml               # dependencies, tool configuration (ruff, pytest, mypy)
├── uv.lock
├── Dockerfile
├── .env.example                 # FDC_API_KEY=..., never commit .env
├── config/
│   └── guidelines.yaml          # versioned constraint definitions (§7.4)
├── data/
│   ├── seed/                    # demo stores, products, nutrition (fictional store names)
│   └── tantalus.db              # SQLite database (git-ignored)
├── docs/
│   ├── hypotheses.md            # pre-registered thresholds (§3)
│   ├── decisions/               # ADRs (§8.2)
│   └── results.md               # experiment report (§13)
├── src/tantalus/
│   ├── config.py                # settings and guideline loading/validation
│   ├── db.py                    # engine, session, migrations-lite
│   ├── domain/models.py         # SQLModel entities (§7.1)
│   ├── ingest/                  # csv_import.py, units.py, matching.py, fdc.py, open_prices.py
│   ├── estimate/                # prices.py (§5.4), reliability.py (§5.3)
│   ├── optimize/                # model.py, solve.py, explain.py, elastic.py (§5.1)
│   ├── simulate/                # monte_carlo.py (§5.5), regret.py (§5.6), stockup.py (§5.7)
│   ├── analytics/               # price_index.py, outliers.py, spending.py (§5.8)
│   ├── services/                # orchestration: load data → call core → persist PlanRun
│   └── app/
│       ├── streamlit_app.py     # entry point
│       └── pages/               # data entry, plan, simulation, analytics, settings
└── tests/
    ├── fixtures/                # small hand-built datasets with known answers
    ├── unit/                    # mirrors src/tantalus/
    └── property/                # Hypothesis-based invariants (§12.3)
```

---

## 10. Getting started

> These are the target commands once the Week 1 scaffolding exists.

**Prerequisites:** Python ≥ 3.12, [uv](https://docs.astral.sh/uv/), git, a free [FoodData Central API key](https://fdc.nal.usda.gov/api-key-signup) and, optionally, Docker.

Clone the repository:

```bash
git clone <repository-url> tantalus-pardon
```

Install dependencies:

```bash
cd tantalus-pardon && uv sync
```

Configure secrets (then edit `.env` and add your API key):

```bash
cp .env.example .env
```

Load the demo dataset:

```bash
uv run python -m tantalus.ingest.seed
```

Run the application:

```bash
uv run streamlit run src/tantalus/app/streamlit_app.py
```

Run the tests, linter and type checker:

```bash
uv run pytest && uv run ruff check . && uv run mypy src/tantalus
```

Run with Docker:

```bash
docker build -t tantalus-pardon . && docker run -p 8501:8501 --env-file .env tantalus-pardon
```

---

## 11. Delivery plan

**Important: real data collection starts on Day 1.** The validation experiment (§13) needs several weeks of the household's receipts. Keep every receipt from Day 1 and enter it as soon as the importer works.

### 11.1 Week-by-week plan

| Week | Objective | Tasks | Exit criteria |
|---|---|---|---|
| **0 (Day 1, half day)** | Set up and pre-register | Repository, uv, Ruff, pytest, pre-commit; write `docs/hypotheses.md`; choose 3–10 stores; start keeping receipts | Hypothesis thresholds committed; CI-equivalent `pytest` + `ruff` passes on an empty project |
| **1** | Data foundation (F1, F2) | Entities and database; unit normalization including multipacks and multi-buy offers; CSV importer with error report; canonical-product mapping queue; nutrition loader (FDC) for 50–150 staples; store registry with visit cost; Streamlit data-entry and price-table pages | ≥ 100 real observations imported with zero silent rejections; every row has a reproducible unit price; ≥ 80% of canonical products have a nutrition profile |
| **2** | Optimizer (F4) | Guideline loader + schema; MILP builder; solver wrapper (time limit, gap, status); independent constraint checker; elastic infeasibility diagnosis; binding-constraint and finite-difference explanations; shopping-list page | Known-optimum tests pass; 300 × 5 instance solves in ≤ 30 s; infeasible input returns the names of the violated constraints |
| **3** | Uncertainty and reliability (F3, F5) | Price estimator with staleness variance; reliability score; Monte Carlo; minimax regret; stock-up advisor; simulation page | Monte Carlo reproducible with a fixed seed; with all σ = 0 the simulation equals the deterministic cost; reliability shows "insufficient data" correctly |
| **4** | Analytics, validation, release (F6) | Price index; overpayment detection; spending dashboard; run the experiment; write `docs/results.md`; Dockerfile; tag `v0.1.0` | Report covers H1–H4 with all weekly data points; app runs from a clean clone with the documented commands |

### 11.2 Weekly routine

- **Monday:** pick tasks for the week against the exit criteria.
- **Daily:** log hours and blockers in `docs/log.md` (two lines are enough).
- **Friday:** check the exit criteria. If the project is **more than 2 working days behind**, apply the cut list immediately rather than hoping to catch up.

### 11.3 Cut list (apply in this order if behind schedule)

1. F5.3 Stock-up advisor
2. F5.2 Minimax-regret comparison
3. Open Prices import
4. Overpayment detection
5. Docker packaging (run locally instead)

**Never cut:** F1, F2, F4, the independent constraint checker, or the validation experiment. Without them, the prototype can't answer its questions.

---

## 12. Engineering guidelines

### 12.1 Definition of done (per feature)

- [ ] Code is in the right layer (§6) and core functions have type annotations
- [ ] Unit tests cover the normal path, edge cases and at least one failure case
- [ ] `ruff check`, `ruff format --check` and `pytest` pass
- [ ] Reachable from the UI, with errors shown as readable messages
- [ ] This README or `docs/` updated if behaviour or configuration changed

### 12.2 Conventions

- **Formatting and linting:** Ruff, with the configuration in `pyproject.toml`.
- **Typing:** `mypy --strict` on `estimate`, `optimize`, `simulate` and `analytics`.
- **Randomness:** never use the global RNG. Pass a `numpy.random.Generator` built from an explicit seed.
- **Money:** integer minor units in storage, `Decimal` at the edges, floats only inside numerical code.
- **Dates:** ISO 8601, timezone-aware where a time is stored.
- **Commits:** [Conventional Commits](https://www.conventionalcommits.org/) (`feat:`, `fix:`, `test:`, `docs:`, `refactor:`).
- **Branches:** short-lived feature branches merged into `main`. `main` must always run.
- **Secrets:** only in `.env`, which is git-ignored. Never in code, configuration files or commits.

### 12.3 Testing strategy

| Level | What to test | Examples |
|---|---|---|
| Unit | Parsing, normalization, formulas | `"6x400 g" → 2,400 g`; "3 for 2" effective price; salt ↔ sodium conversion |
| Known optimum | Optimizer on tiny instances solvable by hand | 2 products × 2 stores where the optimal basket and cost are calculated on paper |
| Independent checker | Every plan in every test | Recompute nutrients and cost from raw data and assert that all constraints hold |
| **Property-based** (Hypothesis) | Invariants that must hold for any input | Removing a constraint never *increases* optimal cost · adding a store with $c_s = 0$ never increases cost · scaling all prices and visit costs by $k > 0$ scales cost by $k$ · reliability with no evidence equals the prior mean |
| Statistical | Simulation correctness | σ = 0 ⇒ every scenario equals the deterministic cost · the sample mean of simulated prices is within 3 standard errors of $\hat p$ |
| Regression | Whole pipeline on a fixture dataset | Snapshot of plan cost and constraint report; changes must be explained in the commit |

**Coverage target:** ≥ 80% line coverage on the core modules. Coverage is a minimum, not a goal in itself.

---

## 13. Validation experiment protocol

**Participants:** the developer's household, optionally plus 3–5 volunteer households using their own local instance.
**Duration:** at least 4 consecutive weeks of receipts, collected from Day 1.

### 13.1 Baselines

Two comparisons, because they answer different questions:

| Comparison | Question | Method |
|---|---|---|
| **A: Same items** | How much is lost by *where* the household shops? | Price the household's actual weekly items at the cheapest feasible store combination, including visit costs. No product substitution |
| **B: Same nutrition** | How much is lost by *what* the household buys? | Run the optimizer with constraints set to *at least* the nutritional totals of the household's actual basket. The comparison stays fair even if the actual basket doesn't meet WHO targets |

Report **net savings** (after visit costs) for both, as a percentage of actual spending.

### 13.2 Procedure

1. Record actual purchases each week (receipts).
2. Before shopping, generate the recommended plan and **save the `PlanRun`**.
3. Record which recommended items were actually bought (adherence, H4).
4. Time all data-entry work (H3).
5. At the end, compute H1–H4 and run a **sensitivity analysis** on the value of time $v$ (e.g. 0, 5, 10 and 20 per hour), because net savings depend heavily on it.

### 13.3 Interpreting results

- With one or a few households over a few weeks, the sample is **very small**. Results are **descriptive**. Report every weekly data point, the median and the range. Don't claim statistical significance.
- Report negative and null results with the same prominence as positive ones.
- Record anything unusual, such as holidays, guests or a missing store visit, in `docs/results.md`.

---

## 14. Risk register

| ID | Risk | Likelihood | Impact | Mitigation | Early warning sign |
|---|---|---|---|---|---|
| R1 | Price data too sparse or stale for useful plans | High | High | Receipts from Day 1; staleness modelled as uncertainty; visible freshness indicators | < 50 observations by the end of Week 1 |
| R2 | Net savings small once visit costs are included | Medium | High | This is exactly what H1 tests. Sensitivity analysis on $v$ | Comparison A shows < 5% in early weeks |
| R3 | Product matching takes too long | High | Medium | Canonical-product list prepared on Day 1; fuzzy suggestions with human confirmation | > 30% of rows in the mapping queue |
| R4 | Optimizer outputs unrealistic diets | Medium | Medium | Diversity (C5) and perishability (C8) constraints; household review of each plan | One product > 25% of energy, or an obviously odd list |
| R5 | Output read as medical advice | Medium | High | Persistent disclaimer; adult-only, population-level constraints; no health claims | Users asking diet or health questions |
| R6 | Scope creep | High | High | Non-goals (§2.2) are binding; cut list (§11.3); new ideas go to a backlog | Work on anything not in §4 |
| R7 | Nutrition data gaps or inconsistencies | Medium | Medium | One source per product; manual entry for missing staples; known-limitations panel | Missing profiles for staple products |
| R8 | Solver too slow at target scale | Low | Medium | Tight linking bounds; time limit + gap reporting; reduce listings by pre-filtering dominated packages | Solve time > 30 s on the fixture set |

---

## 15. Ethics, privacy and legal

- **Privacy by default:** all personal data (receipts, household composition, store locations) stays in a local SQLite file. There is no telemetry and no third-party analytics. A **public** deployment, if any, must use only fictional demo data.
- **Location:** only store coordinates are stored. The user's position is never tracked.
- **Fairness to businesses:** reliability scores describe *data agreement*, not business conduct. Demo data and screenshots use fictional names ("Store A"). Don't publish rankings of named businesses.
- **Health:** see the disclaimer at the top and §2.4. No feature may make a health claim.
- **Data licensing:** respect ODbL attribution and share-alike for any database derived from Open Food Facts or Open Prices. Credit USDA FoodData Central. The code license (§18) is separate from data licenses.
- **Data acquisition:** no automated collection from retailer websites. Any future data partnership must use official channels and comply with the relevant terms and law.

---

## 16. Roadmap beyond the prototype

Pursue this only if the decision rule in §3 says to proceed. The order follows the expected bottleneck, data first:

1. **Data acquisition:** barcode scanning (Open Food Facts barcodes), faster receipt entry, contributing prices back to Open Prices, official retailer data partnerships.
2. **Better models:** correlated price shocks, promotion-cycle detection, multi-week planning with inventory carried between weeks.
3. **Product:** FastAPI backend and a progressive web app for mobile use; household sharing.
4. **Infrastructure:** PostgreSQL + PostGIS, authentication, backups.
5. **Professional review:** have a registered dietitian review the constraint set before any wider release.

---

## 17. Glossary

| Term | Definition |
|---|---|
| **Binding constraint** | A constraint satisfied with zero slack at the optimum. Relaxing it could lower the cost |
| **Canonical product** | A store-independent product definition to which store listings are mapped |
| **Credible interval** | A Bayesian interval that contains the unknown quantity with a stated posterior probability |
| **Elastic model** | A version of the model with penalized slack variables, used to diagnose infeasibility |
| **Laspeyres index** | A price index that uses base-period quantities as fixed weights |
| **Listing** | A specific package of a canonical product sold at a specific store |
| **LP / MILP** | Linear program / mixed-integer linear program: optimization with a linear objective and linear constraints, where some variables in a MILP must be integers |
| **MAD** | Median absolute deviation, a robust measure of spread |
| **MIP gap** | The relative difference between the best solution found and the best proven bound |
| **Minimax regret** | Choose the option whose worst-case shortfall against the best option in hindsight is smallest |
| **Monte Carlo simulation** | Estimating outcome distributions by repeated random sampling |
| **Staleness** | Age of a price observation, which increases its uncertainty |
| **Unit price** | Price per base unit (kg, L or piece), used to compare different packages |
| **Visit cost** | The money-equivalent cost of travelling to and shopping at a store |

---

## 18. License

To be decided by the project owner before any public release. A permissive license such as MIT or Apache-2.0 suits the code. Data obtained from third parties keeps its original license (§7.2), and ODbL share-alike applies to any distributed database derived from Open Food Facts or Open Prices.

---

## 19. References

**Optimization and decision theory**

- Stigler, G. J. (1945). The cost of subsistence. *Journal of Farm Economics*, 27(2), 303–314.
- Dantzig, G. B. (1990). The diet problem. *Interfaces*, 20(4), 43–47.
- Savage, L. J. (1951). The theory of statistical decision. *Journal of the American Statistical Association*, 46(253), 55–67.
- Silver, E. A., Pyke, D. F., & Thomas, D. J. (2017). *Inventory and Production Management in Supply Chains* (4th ed.). CRC Press.

**Statistics and price indices**

- Gelman, A., Carlin, J. B., Stern, H. S., Dunson, D. B., Vehtari, A., & Rubin, D. B. (2013). *Bayesian Data Analysis* (3rd ed.). CRC Press.
- Iglewicz, B., & Hoaglin, D. C. (1993). *How to Detect and Handle Outliers*. ASQC Quality Press.
- IMF, ILO, Eurostat, UNECE, OECD, & World Bank (2020). *Consumer Price Index Manual: Concepts and Methods*.

**Nutrition guidance**

- World Health Organization. *Healthy diet* (fact sheet). https://www.who.int/news-room/fact-sheets/detail/healthy-diet
- World Health Organization (2023). *Carbohydrate intake for adults and children: WHO guideline.* https://www.who.int/publications/i/item/9789240073593
- World Health Organization (2023). *Saturated fatty acid and trans-fatty acid intake for adults and children* and *Total fat intake for the prevention of unhealthy weight gain in adults and children: WHO guidelines.*
- World Health Organization (2012). *Guideline: Sodium intake for adults and children.*
- WHO/FAO (2003). *Diet, Nutrition and the Prevention of Chronic Diseases.* WHO Technical Report Series 916.
- FAO/WHO/UNU (2004). *Human Energy Requirements.* FAO Food and Nutrition Technical Report Series 1.

**Data sources**

- USDA FoodData Central. https://fdc.nal.usda.gov/ (API guide: https://fdc.nal.usda.gov/api-guide)
- Open Food Facts. https://world.openfoodfacts.org/
- Open Prices. https://prices.openfoodfacts.org/ (documentation: https://openfoodfacts.github.io/open-prices/)

---

*Tantalus-Pardon: putting the fruit back within reach, one calculation at a time.*
