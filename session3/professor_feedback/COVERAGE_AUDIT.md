# Coverage audit against the teammate temporal extension

**Reference:** [`analysis/temporal-extension` at d55acdb](https://github.com/choise0401/CDS303_Final_Project/commit/d55acdb32b642d285f214fe667805cefade07a99), [source notebook](../extension/temporal_analysis.ipynb), 22 cells indexed from zero. The reference branch was checked again before this revision and had not changed.

The core calculations and evidence are retained. Ten derived result tables agree with the source at numeric tolerance **1e-10**, and the two archived aggregate/audit input tables also agree. The group-size table has identical values after sorting; tied `value_counts` rows had a different presentation order. This check supports computational retention and reproducibility, not independent validation of the research conclusions.

## Source-cell reconciliation

| Source cell | Content | Where retained or refactored |
|---:|---|---|
| 0 | RQ, audience, literature motivation, exploratory H1–H3, snapshot policy | Introduction; Sections 1–2; references |
| 1 | Load tract snapshot/counts/case audit; unique IDs; total checks | Section 1; case-level check moved to `audit_raw_sources.py` |
| 2 | Three raw exports; SHA, case/tract multiplicities, date/shift/interval/duplicate diagnostics; shift cube | Full archived three-file audit retained; Section 1.1 optional recheck and `audit_raw_sources.py`; local baseline independently rechecked |
| 3 | Shift/weekend validity; all tract–offense counts equal Project 2 | Section 1 assertions and optional raw cube reconstruction |
| 4 | Report versus start time; empirical shift boundaries; 9,468 disagreements; entropy definition | Sections 1, 2 and 4; raw recheck output |
| 5 | Original 17 variables; violent/property shares; nine-category crime/land entropy; shift/weekend/time entropy | Section 2 feature code and complete tract-feature/correlation outputs |
| 6 | Reason for continuous correlations and minimum-count sensitivity | Section 2.1 |
| 7 | H1/H2 Spearman and Pearson; arson exclusion; count restriction | Section 2.1; `tables/associations.csv` |
| 8 | A/B/C design; compositional redundancy; feature omissions; shared-space/ARI interpretation | Sections 2, 3 and 6.1 |
| 9 | 144 fits; K=2–13; Ward/K-means; standardized/PCA; retained PCs; size/label tables | Section 3; all PCA, score, size and Ward-label outputs |
| 10 | Equal-tract profiles; model-specific group numbers; rare cases | Sections 3.1–3.2 |
| 11 | A/B/C full means; cross-tabulations; rare-case membership | Section 3.1 code retained; Section 3.2 explains overlaps and writes explicit membership CSVs |
| 12 | Conditional denominators; equal-tract versus pooled weights; minimum 20 selected reports | Section 4 |
| 13 | 180 timing rows; all/theft/violent/property and homicide exclusions; citywide offense shifts | Section 4; complete `timing.csv` and `offense_shifts.csv` |
| 14 | Homicide midnight convention; interpret report time cautiously | Section 4; optional raw audit and unchanged labels for exclusions |
| 15 | Continuous H1/H2 association figure and count coloring | Section 8; `figures/associations.png` |
| 16 | All nine groups' crime/land diversity distributions | Section 8; `figures/diversity.png` |
| 17 | Tract-average all-report timing versus pooled offense timing | Section 8; `figures/shifts.png` |
| 18 | C2/C4 conditional other theft under two weighting schemes | Sections 4 and 8; `figures/other_theft.png` |
| 19 | A/B/C cumulative PCA and K curves | Section 8; `figures/models.png` |
| 20 | All nine profile means and standardized heatmap colors | Section 8; `figures/profiles.png` |
| 21 | H1 support, H2 absence, H3 sensitivity, C3 homicide exclusion, retain-A decision and implications | Sections 2.1, 3.2, 4, 6.2 and 9; README findings and limitations |

## Saved-table reconciliation

| Source table | Rows × columns | Status | Scope |
|---|---:|---|---|
| `associations.csv` | 6 × 5 | MATCH | Recomputed |
| `correlations.csv` | 26 × 27 | MATCH | Recomputed; exported index is one column |
| `offense_shifts.csv` | 9 × 5 | MATCH | Recomputed |
| `pca.csv` | 45 × 5 | MATCH | Recomputed |
| `scores.csv` | 144 × 7 | MATCH | Recomputed |
| `shift_counts.csv` | 3,006 × 5 | MATCH | Archived input; also exactly reproduced from the available raw baseline |
| `sizes.csv` | 1,080 × 7 | MATCH after sorting | Recomputed; no group-count differences |
| `snapshot_audit.csv` | 3 × 23 | MATCH | Archived three-export input, preserved intact |
| `timing.csv` | 180 × 9 | MATCH | Recomputed |
| `tract_features.csv` | 206 × 10 | MATCH | Recomputed; includes GEOID |
| `ward_labels.csv` | 206 × 4 | MATCH | Recomputed |
| `ward_profiles.csv` | 27 × 29 | MATCH | Recomputed |

[Machine-readable result](tables/teammate_result_reproduction.csv). Run `python verify_teammate_coverage.py` after executing the notebook to compare the revision with the inherited source tables. The full repository layout is required. No network retrieval is needed.

## Details strengthened in this pass

- **B/C membership consequences:** at Ward K=9, B1 combines 36 original C2 and nine C4 tracts. B preserves the four rare-case memberships, while C disperses them. This explains a cost of adding time or replacing detailed variables, rather than showing only a score change.
- **Best K versus fixed K:** A/B/C's best own-PC Ward K values are 9/12/2. The fixed K=9 comparison is not each alternative's best score. C's two-way score of 0.2946 does not recover nine profiles.
- **Citywide timing context:** C3 has the highest baseline midnight share and temporal entropy 0.971, but midnight is still its smallest shift. Violent reports are 40.02% midnight citywide versus 17.15% of all reports. One tract without other theft and ten without violent reports are excluded from the corresponding conditional means.
- **Raw-file reproducibility:** the available local baseline has a different raw byte hash from the teammate's baseline but identical case–tract multiplicities, every offense/shift total and weekend count. The raw check also reproduces 127 homicide timestamps at 00:00, 1,695 missing end times, one reversed interval and 9,468 START_DATE/SHIFT disagreements. The two other historical export files were not locally available for a new raw rerun; their original audit remains clearly attributed.
- **Readable repository:** input CSVs, scripts, plots and tables are now inspectable files. The previous encoded input bundle is removed. Full raw incident records are not republished.

## Deliberate changes, not accidental omissions

- Repeated setup and narrative were condensed and code was reorganized. The optional raw audit is a named helper rather than a long setup cell.
- Exact venue identities, opening hours, exposure/risk measures and historical parcel use are not present in the data. The revision does not fill these gaps with assumptions.
- Weekend and temporal entropy remain in profiling; they are not automatically added as redundant clustering predictors.
- A/B/C use the source's `n_init='auto'` for the 144-fit reproduction. D/E and sample-size experiments explicitly use `n_init=20`. The two settings are disclosed.
- The source did not retrain RF after its temporal extension. The current revision fits all nine Ward labels and supplies nine SHAP output summaries. Holdout/CV metrics concern six assessable classes; the four rare cases stay in training and receive clearly marked local explanations. The earlier six-class model remains in the historical baseline.
- Institutional subtypes, D/E, count controls, paired stability, weight/K checks and definition sensitivity extend the source rather than replace its H1–H3 evidence.

The audit does not claim that every possible analysis has been done. It establishes that the teammate's substantive calculations and cautions were retained and makes the remaining data limits and choices reviewable.
