# CDS303 — DC Crime and Land-Use Profiles

**Seungeun Choi · Junhwa Hong | Audience: MPD Crime Analysts**

The current Session 3 analysis combines the original tract profiles with the instructor-feedback revision: literature-motivated hypotheses, reporting-time checks, institutional subtypes, engineered variables and clustering robustness.

## Current analysis

- **[Session 3 report with figures](session3/professor_feedback/README.md)**
- **[Executed revised notebook](session3/professor_feedback/session3_revised.ipynb)**
- [Comparison and integration decisions (한국어)](session3/professor_feedback/COMPARISON_KO.md)
- [Teammate coverage audit](session3/professor_feedback/COVERAGE_AUDIT.md)
- [Dependencies and reproduction](session3/professor_feedback/README.md#reproduce-the-revision)

The revision uses 206 census tracts. The 2025 Ward nine-group solution remains the detailed descriptive reference; an engineered five-group, 2024–2025 pooled solution is a more stable, coarser sensitivity alternative. Weak separation, feature-space choices and the fixed later land-use snapshot limit interpretation.

Commercial and institutional profiles have similar typical-tract other-theft **reporting** patterns. Institutional land in the focal group is mainly educational and cultural. More incident records improve the engineered recipe's repeatability more than its silhouette. These are descriptive findings, not causal effects or crime-risk estimates.

The report embeds 11 figures and links the other nine. The notebook includes executed outputs and was checked with 37 code cells, including all fixed-recipe experiments, RF/SHAP and the available raw-source audit. The coverage audit maps all 22 teammate source cells and reconciles 12 CSVs.

## Project stages

| Stage | Report and artifacts |
|---|---|
| Session 1: research design | [Research report](session1/session1.md) |
| Session 2: integration and PCA | [Integration report](session2/README.md) · [Integrated tract data](session2/tract_combined_unscaled.csv) |
| Session 3: presentation baseline | [Baseline report](session3/README.md) · [Baseline notebook](session3/session3.ipynb) |
| Session 3: teammate temporal extension | [Temporal report](session3/extension/README.md) · [Temporal notebook](session3/extension/temporal_analysis.ipynb) |
| Session 3: current feedback revision | [Current report](session3/professor_feedback/README.md) · [Current notebook](session3/professor_feedback/session3_revised.ipynb) |

The older progress report and notebook previously on main are preserved in [the historical main snapshot](session3/archive/main_before_feedback/README.md). Session 1 and Session 2 work already on main is retained.

## Data sources and reference periods

- [DCGIS Crime Incidents in 2025](https://opendata.dc.gov/datasets/DCGIS::crime-incidents-in-2025): reporting-year baseline. The feedback revision also tests archived 2023 and 2024 offense-count aggregates.
- [DCGIS Existing Land Use](https://opendata.dc.gov/datasets/DCGIS::existing-land-use): the official metadata describes an August 2026 lot extract and an August 2025 use-code lookup. The same available land-use snapshot is held fixed across crime periods; it is not a reconstruction of historical parcel use.
- [2025 Census TIGER/Line tracts](https://www2.census.gov/geo/tiger/TIGER2025/TRACT/): geographic framework.

See the stage reports and [input provenance](session3/professor_feedback/data/provenance.json) for assignment rules, denominators, archived source hashes and limitations. Raw incident files are not added by this revision.
