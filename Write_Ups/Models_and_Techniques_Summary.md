# Models and techniques summary — Queensland road crash analysis

*A compact overview of every model and technique used in `Traffic_Incidents_V7.ipynb` (V7, updated 5 December 2026) and why each was chosen. V7 keeps every V6 model and adds a road-user-adjusted site screen, a matched factor profile and a SHAP explanation of the shortlisted sites. This is the quick read; the full registers, formulas, selection criteria and experiment evidence are in [`Model_Engineering.md`](Model_Engineering.md) (models, §1–2) and [`Analytics_Methods.md`](Analytics_Methods.md) (statistical techniques, §3).*

---

## Models — seven in the register

| Model | Algorithm | Why it exists |
|---|---|---|
| Severity classifier — serious | HistGradientBoosting + L2 Logistic Regression | How likely is a serious outcome given the crash that occurred. Boosting is the non-linear benchmark; logistic is the transparent baseline. They came out equivalent (E25), so logistic regression is recommended. Exploratory only, not operational. |
| Severity classifier — fatal | Same pair, threshold tuned on the validation year | Fatal crashes are about 1.9% of injury crashes, so accuracy is meaningless. Judged on average precision and false alerts (about 9 false per correct). |
| Adjusted odds | Unpenalised logistic regression, Wald 95% intervals | Inferential: how each road user or setting relates to a serious outcome holding the others constant. Superseded the grouped Mantel–Haenszel odds (E12). |
| Road-site screening | Beta-binomial empirical-Bayes excess over stratum expectation, with shrinkage | Ranks junctions and links with more serious crashes than their setting predicts. Chosen because count rankings regress to the mean and clustering failed (E13–E15). A road-safety statistical model, not machine learning. V7 ranks on a road-user-adjusted expectation (year × site type × speed zone × remoteness × road-user group) and keeps the V6 road-setting ranks alongside. |
| Hotspot factor profile (V7) | Site shares against year- and road-setting-matched crashes, with Wilson intervals | Shows which recorded crash types, road users and conditions are over-represented at each shortlisted site. Descriptive, to guide local investigation. |
| Hotspot SHAP explanation (V7) | Unpenalised logistic regression with exact linear SHAP values, computed in `traffic_hotspot_profiles.py` | Explains each of the top 100 sites by field group, names its leading road-design, lighting or road-user lever, and separates the serious share the recorded fields explain from what they don't. Leading levers: speed zone (28 sites), roadway feature (27), single vehicle (14), motorcycle (11). Associations, not treatment effects. |
| Association rules | Apriori (`mlxtend`) | Finds pairs of conditions that co-occur with a serious outcome; 136 rules on the stable window, stable over time (E31). A redundancy filter is pending. |

**Considered and rejected or replaced:** Random Forest + SMOTENC (V5 — resampling hurt precision, E19), K-Means (clusters separated the recording periods, E13), DBSCAN count hotspots (counts regressed to the mean, E14), plus SVM, KNN, MLP, ordinal logistic and XGBoost/LightGBM/CatBoost (screened out in the C1–C7 criteria matrix, mostly on interpretability or new-dependency grounds). The `shap` package was also left out: V7 computes exact SHAP values for its logistic model in project code instead. Details in `Model_Engineering.md` §8, which lists each model considered and why it wasn't used.

## Statistical techniques — eleven named methods

| Technique | Used in | Why chosen |
|---|---|---|
| Wilson score interval | Every share and rate per 100 | Keeps coverage for small *n* and shares near 0 (fatal shares of 1–5%) |
| Exact Poisson interval | Weather fatality rates | Categories with 3–17 fatalities need exact limits |
| Indirect standardisation | Region road mix, area funnels, site screening | Needs only stratum shares; works for small areas; gives an intuitive recorded ÷ expected ratio |
| Funnel limits | Area comparisons | Shows chance variation, so small areas cannot top a list through noise |
| Direct standardisation | Wet against dry by lighting | One comparable number per cell under a common region × speed-zone mix |
| Mantel–Haenszel odds ratio | Matched odds on grouped flags | The only stratified adjustment possible on year × region tables; superseded at crash level by logistic regression |
| Fixed-effects residual correlation | Speed–severity region-year link | Removes region and year composition (0.81 pooled → 0.12 within) |
| Seasonal index | Month seasonality | Removes month-length and year-level effects |
| Beta-binomial empirical Bayes | Road-site screening | Shrinks small-site excess toward the stratum expectation |
| Logistic regression with Wald intervals | Adjusted odds | Crash-level confounding adjustment with intervals |
| Exact linear SHAP values | Hotspot explanation (V7) | Closed form for a logistic model, so exact and additive; no new package needed |

Descriptive techniques (heatmaps with minimum-cell rules, custom treemaps and Sankeys written in-house, Folium/Esri maps) are catalogued in `Analytics_Methods.md` §2; the in-house charts avoid new dependencies and assert their totals in code.

## Why this mix

All choices trace back to six framing constraints (`Model_Engineering.md` §2):

1. **No operational user is defined yet** — every model is chosen for explanation and honest evaluation, not best-possible accuracy.
2. **The inputs describe the crash after it happened** — classifiers estimate severity *given the crash*; they cannot forecast where or when crashes will happen.
3. **No exposure data** — everything compares outcomes among recorded crashes, not risk per trip or person.
4. **The outcome label drifts** — the hospitalisation share rose from 30.5% to 49.1% over 2001–2024, so all models fit inside the stable window (2020–2024) or use year-specific expectations.
5. **The fatal class is rare (1.9%)** — ranking quality (average precision) and false-alert counts replace accuracy.
6. **The environment is pinned** — alternatives needing new packages (XGBoost, the `shap` package, statsmodels) were weighed against that cost and rejected. Where a method was still worth having, it was written in project code: Wald intervals for the adjusted odds, and exact SHAP values for the V7 hotspot explanation.

Every candidate was scored against seven criteria — data fit, effectiveness, interpretability, calibration, robustness, cost, dependency fit (`Model_Engineering.md` §2.1). The selection is backed by 31 logged experiments (E1–E31 in `Analytics_Methods.md` §4), including the negative results, so the "why" is evidence rather than preference.

---

<!-- project-docs-nav -->
**Project documentation:** [Index](Documentation_Index.md) · [Goals and tasks](Analytical_Goals_and_Tasks.md) · [Data and resources](Data_and_Resources.md) · [Data engineering](Data_Engineering.md) · [Analytics methods](Analytics_Methods.md) · [Model engineering](Model_Engineering.md) · **Models and techniques summary** · [Implementation design](Implementation_Design.md) · [System architecture](Analytical_System_Architecture.md) · [Timeline and milestones](Timeline_and_Milestones.md) · [Risk management](Risk_Management.md)
