# Documentation index — Queensland road crash analysis (V7)

*The entry point to the project documentation. Each proposal section has one document; every document links back here and to its neighbours. The analysis itself is [`Traffic_Incidents_V7.ipynb`](../Traffic_Incidents_V7.ipynb), with the previous release in [`Traffic_Incidents_V6.ipynb`](../Traffic_Incidents_V6.ipynb). Some documents still describe the V6 build where V7 left that work unchanged. The project overview and run instructions are in [`README.md`](../README.md).*

---

## Reading order

| # | Proposal section | Document | What it answers |
|---|---|---|---|
| 1 | Analytical goals and tasks | [`Analytical_Goals_and_Tasks.md`](Analytical_Goals_and_Tasks.md) | Which business objectives, which analytical goals (1–2 per objective), which tasks (1–2 per goal), with status and results |
| 2 | Data and resources | [`Data_and_Resources.md`](Data_and_Resources.md) | What data is used: attributes, volumes, quality, how it is collected and refreshed, and what is still needed. Also the computing, software and people resources. |
| 3 | Data engineering | [`Data_Engineering.md`](Data_Engineering.md) | How the data was integrated, reconciled, cleansed, recovered and shaped for analysis |
| 4 | Methodology: analytics methods, experiments and evaluation | [`Analytics_Methods.md`](Analytics_Methods.md) | Every descriptive and comparative analysis, its techniques and formulas, the selection rationale, and the experiment log E1–E31 |
| 5 | Methodology: models, experiments and evaluation | [`Model_Engineering.md`](Model_Engineering.md) | Models chosen and why (selection criteria, §2.1), **models considered and not used, and why (§8)**, algorithms and formulas, the V7 hotspot SHAP explanation (§5.6), metrics, experimental design R1–R7, results, references |
| 6 | Implementation design | [`Implementation_Design.md`](Implementation_Design.md) | Components, interfaces, caching, configuration, validation, environment, libraries, tools and frameworks, deployment and maintenance plans, activities |
| 7 | Analytical system architecture | [`Analytical_System_Architecture.md`](Analytical_System_Architecture.md) | The system figure: layers, interconnections, operations, interactions and communication |
| 8 | Timeline and milestones | [`Timeline_and_Milestones.md`](Timeline_and_Milestones.md) | Completed work, plan T1–T14 with effort, milestones M0–M9, critical path, progress monitoring |
| 9 | Risk management | [`Risk_Management.md`](Risk_Management.md) | 33 risks, from technical to social, with strategies, triggers, owners and the review process |
| — | Models and techniques summary | [`Models_and_Techniques_Summary.md`](Models_and_Techniques_Summary.md) | The seven models, eleven statistical techniques, the models rejected or replaced, and the selection rationale in one compact read |
| — | Background review | [`Review_Improvements_05.md`](../Improvements/Review_Improvements_05.md) | The V5 review that led to V6, with implementation status |

## Quick answers

| Looking for | Go to |
|---|---|
| Why each model was chosen | [`Models_and_Techniques_Summary.md`](Models_and_Techniques_Summary.md) (quick read), then [`Model_Engineering.md`](Model_Engineering.md) §2.1 (criteria) and the "Why" in each model section |
| Which models were dropped, and why | [`Model_Engineering.md`](Model_Engineering.md) §8 "Models considered and not used"; the summary's "Considered and rejected or replaced" paragraph |
| The evidence behind those decisions | [`Analytics_Methods.md`](Analytics_Methods.md) §4, experiment log E1–E31 (including negative results) |
| How the V7 SHAP hotspot explanation works | [`Model_Engineering.md`](Model_Engineering.md) §5.6 |

## How the documents connect

```text
Analytical_Goals_and_Tasks ──► Data_and_Resources ──► Data_Engineering
        │                                                   │
        ▼                                                   ▼
Analytics_Methods ◄──────────── Model_Engineering ◄─────────┘
        │                              │
        └──────────► Implementation_Design ◄──── Analytical_System_Architecture
                              │
                 Timeline_and_Milestones ◄──► Risk_Management
```

- **Goals → methods.** Each analytical task names the method section that implements it and the experiments that validate it (traceability matrix in `Analytical_Goals_and_Tasks.md` §4).
- **Methods → implementation.** Each method names its notebook phase, module and exported table. `Implementation_Design.md` describes how those pieces run, and `Analytical_System_Architecture.md` shows them as a system.
- **Implementation → plan.** Implementation activities A1–A12 map to timeline tasks T1–T14 (`Implementation_Design.md` §20). Monitoring thresholds (§19) act as risk triggers.
- **Plan ↔ risk.** The buffer, critical path and scope-cut order in the timeline are the schedule responses to risks RK-03, RK-23, RK-25 and RK-31. Every risk's mitigation names the task or mechanism that delivers it.

## Diagrams (draw.io)

All diagrams are editable draw.io files in [`Write_Ups/figures/`](figures/), exported to PNG with the draw.io desktop CLI. The project diagrams are generated by `make_drawio_diagrams.py`; the AT2 assignment figures by `make_slide_diagrams.py` and `make_report_risk_matrix.py`, which reuse its helpers.

| Diagram | Source | Image | Used in |
|---|---|---|---|
| Analytical system architecture | `analytical_system_architecture.drawio` | `analytical_system_architecture.png` | Architecture §1 |
| Release-run sequence | `release_run_sequence.drawio` | `release_run_sequence.png` | Architecture §5.1 |
| Implementation components and data flow | `implementation_components.drawio` | `implementation_components.png` | Implementation §2 |
| Business objectives → goals → tasks | `analytical_goals_and_tasks.drawio` | `analytical_goals_and_tasks.png` | Goals §2 |
| Timeline (Gantt) | `timeline_gantt.drawio` | `timeline_gantt.png` | Timeline §1 |
| Risk heat map | `risk_heat_map.drawio` | `risk_heat_map.png` | Risk §2 |
| Data streams (AT2 slides) | `slide_data_streams.drawio` | `slide_data_streams.png` | AT2 methodology slides |
| Methods: pilot to selected (AT2 slides) | `slide_methods_pilot_to_selected.drawio` | `slide_methods_pilot_to_selected.png` | AT2 methodology slides |
| Experimental design (AT2 slides) | `slide_experimental_design.drawio` | `slide_experimental_design.png` | AT2 methodology slides |
| Evaluation metrics (AT2 slides) | `slide_evaluation_metrics.drawio` | `slide_evaluation_metrics.png` | AT2 methodology slides |
| Suggested risk assessment matrix (AT2 report) | `report_risk_matrix.drawio` | `report_risk_matrix.png` | AT2 report, risk appendix |

To regenerate:

```bash
.venv/bin/python Write_Ups/figures/make_drawio_diagrams.py --png
.venv/bin/python Write_Ups/figures/make_slide_diagrams.py --png        # AT2 slide figures
.venv/bin/python Write_Ups/figures/make_report_risk_matrix.py --png    # AT2 risk matrix
```

## Identifier conventions

| Prefix | Meaning | Defined in |
|---|---|---|
| BO, AG, AT | Business objective, analytical goal, analytical task | `Analytical_Goals_and_Tasks.md` |
| E1–E31 | Development and reliability experiments | `Analytics_Methods.md` §4 |
| R1–R7 | Reliability experiments (= E25–E31) | `Model_Engineering.md` §11; notebook Phase 4 |
| A1–A12 | Implementation activities | `Implementation_Design.md` §20 |
| T1–T14, M0–M9 | Timeline tasks and milestones | `Timeline_and_Milestones.md` |
| RK-01–RK-33 | Risks | `Risk_Management.md` |
