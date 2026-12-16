<p align="center">
  <img src="assets/hero.svg" width="100%" alt="Shivam Singh — AI/ML, NLP, Generative AI, Agentic AI, Python, SQL and Excel toward useful AI. PG Diploma in AI-ML and Agentic AI Engineering at IIT Gandhinagar." />
</p>

<p align="center">
  <a href="https://www.linkedin.com/in/shivam-s-140466190/"><b>LinkedIn</b></a> &nbsp; / &nbsp;
  <a href="mailto:shivam628m@gmail.com"><b>Get in touch: shivam628m@gmail.com</b></a> &nbsp; / &nbsp;
  <a href="https://github.com/Shiv-25-AI?tab=repositories"><b>Explore my work</b></a>
</p>

## From operational questions to useful AI

I'm Shivam, an electrical engineering graduate moving into **AI/ML and Forward Deployed Engineering**. I bring experience in **data analysis, business analysis, insurance claims operations and international logistics**, with **Advanced Excel for reporting and reconciliation** and **SQL/PostgreSQL for analytical querying**, and I'm pursuing a **PG Diploma in AI-ML and Agentic AI Engineering at IIT Gandhinagar**.

I connect business questions with data: using **Excel** to summarize trends and costs, **SQL** to join and query data, and **Python** to analyze patterns and evaluate models. My focus is turning those findings into clear requirements, practical recommendations and useful AI solutions.

<p align="center"><img src="assets/highlights.svg" width="100%" alt="2+ years at TATA AIG; three consecutive GATE qualifications in 2022, 2023 and 2024; banking triage team baseline evaluated on 3,380 frozen-test messages, with 80.8% auto-routing and 1.7% misroutes among routed messages." /></p>

## Selected work

### [Banking support triage · NLP & cost-aware routing](https://github.com/harshalpatil-IITGN/C2_W10_Build3_Group4)

**Team project · IIT Gandhinagar | My role: Baseline and Operating-Point Owner.** Contributed the keyword router and routing configuration; my role covered baseline thresholds and fraud-routing policy. [See team attribution](https://github.com/harshalpatil-IITGN/C2_W10_Build3_Group4/blob/main/docs/CONTRIBUTIONS.md#shivam-singh-shiv-25-ai).

**Question:** How should a banking support message reach one of seven queues, or a person, while controlling misroutes and missed fraud?

The team compared keyword rules, **TF-IDF + logistic regression**, and a PyTorch model, using confidence thresholds, out-of-scope detection and human fallback.

| Recommended baseline · team frozen-test results | Evidence |
| :--- | :--- |
| Test set | **3,380 messages** |
| Auto-routed | **80.8%** · 2,730 of 3,380 |
| Misroutes among auto-routed | **1.7%** · 46 of 2,730 |
| Fraud sent to a wrong queue | **1 of 240** fraud messages |

*Educational banking scenario. On the separate 40-message field sample B, auto-routing fell to 37.5% and misroutes reached 26.7% of auto-routed messages. The recommendation was a launch with human checking; these figures do not establish production performance or real bank savings.*

**Focus:** NLP baselines, threshold trade-offs, error analysis and business-aware model selection. **Team tools:** Python · scikit-learn · PyTorch (comparison model).

### [MarketLane · Repeat purchase & service recovery](https://github.com/Shiv-25-AI/marketlane-service-recovery)

**Question:** Which customers with a recent service issue should enter a capacity-limited human review queue?

Built a notebook analysis with data-quality checks, historical features, logistic regression and chronological holdout evaluation. Compared the model with a fixed purchase-history rule under the same **900 reviews per month** capacity.

| Evidence | Result |
| :--- | :--- |
| Evaluation set | **15,600 customer-months** · October–December 2025 holdout |
| ROC-AUC | **0.648** model vs **0.531** baseline |
| Eventual nonbuyers in the review queue | **72.6%** model vs **61.9%** fixed rule |
| Capacity-matched difference | **291 additional eventual nonbuying customer-months** across 2,700 review slots |

*Study uses synthetic data and repeated customers. These are ranking results; incremental purchases, retention gains and cost savings were not established.*

**Tools:** Python · Pandas · NumPy · scikit-learn · statsmodels · Jupyter

[Explore the notebook](https://github.com/Shiv-25-AI/marketlane-service-recovery/blob/main/MarketLaneWorking.ipynb) · [Read the business summary](https://github.com/Shiv-25-AI/marketlane-service-recovery/blob/main/Business_summary.pdf) · [View the data model](https://github.com/Shiv-25-AI/marketlane-service-recovery/blob/main/ER_diagram.pdf)

### [Hotel overbooking · Cancellation risk & decision optimization](https://github.com/arsumjavaid-cs/hotel-overbooking-optimization)

**Team project.** Evaluated cancellation-risk models and nightly oversell policies for two hotels in Portugal. The recommended **Model C with v3 settings**, re-scored with a EUR 300 penalty per walked guest, generated **EUR 88,611 simulated net gain** and approximately **1,166 additional occupied room-nights** versus no overselling.

| Team achievement · exploratory 2017 backtest | Saved result |
| :--- | :--- |
| Incremental net gain vs no overselling | **EUR 88,611** · simulated |
| Additional occupied room-nights | **1,165.85** · simulated expected value |
| Aggregate guest-walk rate · both hotels | **4.59 per 1,000 check-ins** · target at most 10 |
| City Hotel · aggregate guest-walk rate | **4.94 per 1,000 check-ins** |
| Resort Hotel · aggregate guest-walk rate | **3.86 per 1,000 check-ins** |
| Worst City Hotel month | **39.29 per 1,000 check-ins** · exceeded the target |

**Business outcome:** the retained settings balanced additional room occupancy against guest-relocation costs and met the walk target across each hotel's aggregate evaluation period. Later re-tuning did not improve the recommended policy consistently.

*Saved simulation/backtest results, not realized hotel revenue. The repository labels 2017 as exploratory. The aggregate walk target was met; individual months could exceed it, as the City Hotel peak shows.*

[View saved scores](https://github.com/arsumjavaid-cs/hotel-overbooking-optimization/blob/main/build_week2_hotel_rms_v3/outputs_v4/score_2017.json) · [Read the decision summary](https://github.com/arsumjavaid-cs/hotel-overbooking-optimization/blob/main/build_week2_hotel_rms_v3/README_v4.md)

**Evaluation context:** training before July 2016; validation July–December 2016; January–August 2017 evaluation; EUR 300 relocation cost per walked guest.

**Focus:** cancellation-risk modelling, probabilistic simulation and translating model outputs into revenue-management decisions. **Tools:** Python · Pandas · NumPy · scikit-learn.

### [Kalpa Health · Data & business analysis](https://github.com/rohitpandeyai-star/c2-build1-brief-A-group-4-public)

**Healthcare analytics team coursework · IIT Gandhinagar.** My resume records work on data cleaning, duplicate checks, table joins, grouped analysis and documenting analytical decisions. This is the shared Build 1 repository, with notebooks, SQL and project documentation; several documentation pages still contain starter templates.

**Focus:** data quality, traceable transformations and explaining findings in the context of business questions. **Tools:** Python · Pandas · NumPy · SQL.

<details>
<summary><b>Supporting coursework resource</b></summary>

[newkit · Kalpa Health starter materials](https://github.com/Shiv-25-AI/newkit) contains starter notebooks, SQL, validation helpers and documentation templates used as coursework resources.

</details>

## What I bring

| Foundation | Experience and focus |
| :--- | :--- |
| **Excel data analysis** | Advanced Excel, PivotTables, filtering, sorting, shipment-volume and cost analysis, reconciliation and operational reporting |
| **SQL data analysis** | SQL and PostgreSQL; JOINs, GROUP BY, aggregate functions, subqueries and window functions for analytical querying |
| **Python data analysis** | Pandas and NumPy; cleaning, missing-value handling, duplicate checks, validation, joins and exploratory analysis |
| **Business analysis & delivery** | Translating operational questions into requirements and insights; BRDs, workflow analysis, root cause analysis, stakeholder coordination and UAT |
| **Applied ML & NLP** | Feature engineering, logistic regression, TF-IDF text classification, chronological evaluation and threshold trade-offs in team projects |
| **Decision analysis** | Capacity-limited review queues, human fallback, asymmetric error costs and service constraints |
| **Current learning** | Machine learning, deep learning, NLP, LLMs, RAG and agentic AI; evaluation, guardrails and deployment concepts |

At **TATA AIG**, I analyzed claims data and workflows, investigated discrepancies and translated operational needs into business requirements and system tests. At **Rainbow Aviation**, I used **Advanced Excel and PivotTables** for daily and monthly shipment and cost reporting, reconciliation and operational analysis. My ongoing **SQL/PostgreSQL** work builds on that foundation through joins, aggregations, subqueries and window functions. These data and business analysis skills shape how I approach AI/ML problems.

## My professional journey

<p align="center"><img src="assets/journey.svg" width="100%" alt="2017–2021: B.E. Electrical Engineering; 2022–2024: GATE qualified three consecutive years; March–July 2024: Excel data analysis and reporting at Rainbow Aviation; July 2024–September 2026: business and claims-data analysis at TATA AIG; September 2026–March 2027 expected: SQL analytics, AI-ML and Agentic AI Engineering studies at IIT Gandhinagar, in progress." /></p>

<details>
<summary><b>Research & credentials</b></summary>

- **Research publication:** The Chasmic Concept of Space Vector Pulse Width Modulation · Volume 7, Issue 1 · January–April 2021.
- **MTA:** Introduction to Programming Using Python.
- **GATE Electrical Engineering:** qualified in 2022, 2023 and 2024.

</details>

## The learning owl · Contribution rhythm

<p align="center"><img src="assets/owl-contributions.svg" width="100%" alt="Owl-themed contribution calendar with public GitHub activity, active days and streaks; updated automatically." /></p>

<sub>Public GitHub contribution counts · UTC dates · streaks are limited to the displayed window. Updated daily by this repository's workflow. Owl: [Twemoji](https://github.com/twitter/twemoji), Twitter and contributors, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).</sub>

---

> “From circuits to claims to code, I follow one principle: understand the system, question the data, and build something useful.”
>
> — My engineering compass

**Let's connect:** I'm interested in early-career AI/ML, Generative AI, Agentic AI and Forward Deployed Engineering opportunities that connect technical work with real operational needs. [Find me on LinkedIn](https://www.linkedin.com/in/shivam-s-140466190/).
