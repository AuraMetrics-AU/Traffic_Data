# Queensland Traffic Data — V7

This project analyses Queensland road-crash records. V7 adds a road-user-adjusted comparison of serious outcomes at shortlisted road sites and a per-hotspot profile of recorded crash types, road users and road conditions, to help councils prioritise local investigation. A crash-level logistic regression with exact SHAP values then explains each of the top 100 sites and names its leading road-design, lighting or road-user lever. These are exploratory comparisons, not causal estimates or treatment recommendations.

**Start with the [documentation index](Write_Ups/Documentation_Index.md).** It links the project documents: goals and tasks, data and resources, data engineering, analytics methods, model engineering, implementation design, system architecture, timeline and milestones, and risk management.

**Why these models?** [`Models_and_Techniques_Summary.md`](Write_Ups/Models_and_Techniques_Summary.md) gives the models chosen and why in one page. [`Model_Engineering.md`](Write_Ups/Model_Engineering.md) §8 lists the models considered and not used (Random Forest + SMOTE, K-Means, DBSCAN, XGBoost and others) with the reason for each, and §2.1 sets out the selection criteria.

## Project files

- [`Traffic_Incidents_V7.ipynb`](Traffic_Incidents_V7.ipynb) — main analysis notebook, in CRISP-ML(Q) order. Run it from the project directory.
- [`Traffic_Incidents_V6.ipynb`](Traffic_Incidents_V6.ipynb) — the previous release, kept for comparison.
- [`Traffic_Incidents.ipynb`](Traffic_Incidents.ipynb) — the team's original Google Colab pilot notebook (Random Forest with SMOTE, K-Means and Apriori). Its results are the pilot evidence in the model-selection write-ups.
- Helper modules, kept beside the notebook:
  - [`traffic_location_recovery.py`](traffic_location_recovery.py) — location recovery (cached).
  - [`traffic_road_sites.py`](traffic_road_sites.py) — junction and link network for site screening.
  - [`traffic_hotspot_profiles.py`](traffic_hotspot_profiles.py) — road-user-adjusted expectations, matched per-site factor profiles, and exact SHAP values with per-site SHAP profiles.
  - [`traffic_spatial_lookup.py`](traffic_spatial_lookup.py) — public-layer helpers and a standalone spatial matching utility.
- The six source CSVs at the project root — crash locations, factors, casualties, vehicle types, driver demographics, and restraints/helmet use.
- [`Data dictionaries/`](<Data dictionaries/>) — publisher field definitions for the six source crash and casualty CSVs (one CSV per dataset plus a combined [`Data dictionaries.md`](<Data dictionaries/Data dictionaries.md>)).
- [`Public spatial data/`](Public%20spatial%20data/) — spatial reference layers. See [`sources.json`](<Public spatial data/sources.json>) for providers, source links and attribution.
- [`Traffic release manifest V7.json`](Traffic%20release%20manifest%20V7.json) — input, code and output checksums, software versions, and screening constants.
- [`tests/`](tests/) — unit tests for the hotspot-profile and SHAP functions.
- [`requirements.txt`](requirements.txt) — the package versions V7 was last run with.
- [`Tableau data V7/`](<Tableau data V7/>) — analysis tables for Tableau, including the adjusted site shortlist, `result_hotspot_factor_profile.csv`, and the four SHAP tables (`result_hotspot_shap_summary.csv`, `result_hotspot_shap_profile.csv`, `result_hotspot_shap_levers.csv`, `result_shap_field_importance.csv`).
- [`Queensland Traffic V7 - Esri Maps.html`](Queensland%20Traffic%20V7%20-%20Esri%20Maps.html) — interactive maps, including the road-site screening map.
- [`Write_Ups/`](Write_Ups/) — project write-ups (start at the documentation index) and [`Write_Ups/figures/`](Write_Ups/figures/) draw.io diagrams (editable `.drawio` and exported `.png`), including the AT2 slide figures and suggested risk matrix.
- [`Improvements/`](Improvements/) — version reviews; `Review_Improvements_05.md` is the V5 review that led to V6.
- [`ML Model Cheat Sheet.xlsx`](<ML Model Cheat Sheet.xlsx>) — model families, metrics and trade-offs; the model register in `Model_Engineering.md` uses its headings.
- [`Assignment-02/`](Assignment-02/) — the AT2 team report and presentation, plus the methodology section, slides and suggested risk matrix drafted for them. Course material and saved Canvas pages are kept local and git-ignored.
- [`Queensland Traffic V7.twbx`](Queensland%20Traffic%20V7.twbx) — packaged Tableau workbook, including the hotspot factor profile. [`Queensland Traffic V7.twb`](Queensland%20Traffic%20V7.twb) is the same workbook linked to the files in `Tableau data V7/`, which must stay beside it. `Queensland Traffic V7 (direct extract).twbx` is a fallback that connects straight to the extracts.
- [`build_tableau_workbook_v7.py`](build_tableau_workbook_v7.py) — rebuilds the V7 workbook files from `Tableau data V7/` (needs `tableauhyperapi`).
- [`Archive/`](Archive/) — earlier analysis versions: V2–V4, the full V5 release in `Archive/V5/`, and the pre-review V5 snapshot in `Archive/V5 before review/`.

## Reproduce the analysis

1. Clone the repository with Git LFS enabled; the large CSV and spatial files are stored using LFS:

   ```bash
   git lfs install
   git clone https://github.com/AuraMetrics-AU/Traffic_Data.git
   cd Traffic_Data
   ```

2. Use Python 3.14.4 and install the packages with `pip install -r requirements.txt`. The versions match those recorded in `Traffic release manifest V7.json`.
3. Open `Traffic_Incidents_V7.ipynb` in Jupyter or VS Code and run the cells from top to bottom. Keep these in the project directory:
   - the six source CSVs;
   - the helper modules;
   - the reference layers in `Public spatial data/`.

   Slow steps are cached in `.cache/` (git-ignored; safe to delete). A warm run takes about a minute.
4. To check the helper functions, run `python -m unittest discover -s tests` (11 tests).
5. To rebuild the Tableau workbook from the notebook exports, install `tableauhyperapi` and run `python build_tableau_workbook_v7.py`. If `/tmp` is full or not writable, set `HYPER_DOMAIN_SOCKET_DIR` to another folder first.
6. To regenerate the diagrams:

   ```bash
   python Write_Ups/figures/make_drawio_diagrams.py --png
   python Write_Ups/figures/make_slide_diagrams.py --png       # AT2 slide figures
   python Write_Ups/figures/make_report_risk_matrix.py --png   # AT2 risk matrix
   ```

   The `--png` export needs the draw.io desktop app.

See [`Implementation_Design.md`](Write_Ups/Implementation_Design.md) §11 for headless runs, Google Colab and the release procedure.

## Interpretation notes

- 2025 is partial wherever complete years are required.
- Property-damage-only crashes are recorded through 2010 only; analyses spanning that change use injury crashes.
- **The hospitalisation share of injury crashes rises from 30.5% (2001) to 49.1% (2024) while the fatal share stays level.** Serious-share comparisons, rules and models therefore use the stable window 2020–2024, and long-run trends use the fatal share.
- The overseas-licensed driver flag ends in 2016 and is not analysed.
- The source data has no crash date (only year, month, weekday and hour), and none is reconstructed.
- There is no exposure data (traffic, population), so results are shares and counts among recorded crashes, not risk per trip or person.
- Driver/crash-factor flags such as speed involvement, drink driving and fatigue are only available in grouped year-and-region tables; they cannot be attributed to individual hotspots. The per-hotspot profile uses crash-level road-user and crash/road-condition fields.
- The G-NAF data incorporates G-NAF © Geoscape Australia, licensed by the Commonwealth of Australia under the G-NAF End User Licence Agreement. Additional spatial-data attribution is recorded in [`sources.json`](<Public spatial data/sources.json>).
