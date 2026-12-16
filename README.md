# Final Project 3: Clustering, Classification & Explainable AI

**Current main analysis · [Executed notebook](session3/professor_feedback/session3_revised.ipynb) · [Rubric checklist](session3/professor_feedback/RUBRIC_CHECKLIST.md)**

**DC crime and land-use profiles, reporting time and robustness**

**Seungeun Choi · Junhwa Hong · Audience: MPD Crime Analysts**

[Executed notebook](session3/professor_feedback/session3_revised.ipynb) · [비교·통합 판단 (한국어)](session3/professor_feedback/COMPARISON_KO.md) · [Coverage audit](session3/professor_feedback/COVERAGE_AUDIT.md) · [Presentation baseline](session3/archive/pre_2026-12-16/README.md) · [Teammate temporal extension](session3/extension/README.md)

Commercial and institutional profiles both concentrate on other theft, but their typical tracts have similar **reporting-shift** patterns. Institutional land in the focal institutional group is mainly educational and cultural. Larger incident counts make one engineered clustering recipe more repeatable, but do not produce a strong increase in silhouette. These results support deeper interpretation of the existing profiles rather than a claim that one alternative has discovered clearly separated neighborhood types.

## Research question and revision decisions

How do crime composition and land-use characteristics vary across Washington, D.C. census tracts, particularly in commercial-oriented areas, and what distinct neighborhood profiles can be identified?

This revision combines two complementary analyses. The teammate's `analysis/temporal-extension` branch supplies continuous hypothesis checks, a carefully audited reporting-shift analysis and original/temporal/focused feature comparisons. The earlier experiments supply institutional subtype evidence, category aggregation, weighted crime/land blocks, repeated subsample stability, geographic sample-size curves and multi-year count controls. The original RF/SHAP analysis is recomputed in the integrated notebook.

**Retain the original 2025 Ward model as the detailed descriptive reference. Use the 2024–2025 engineered five-group model as a recent-pooling sensitivity alternative.** The latter has more repeatable, larger groups, but changes the period, feature set, weighting and number of groups. A higher silhouette in its own representation does not establish that it is a better description of all original dimensions. The comparison is deliberately purpose-dependent.

| Instructor feedback | Concrete response | Notebook evidence |
|---|---|---|
| Develop hypotheses from the introductory literature | State predictions, mechanism, available proxy and evidence needed; distinguish motivation from a finding of the cited paper | Section 2; H1/H2 associations; H3 conditional shift comparison |
| Understand the results more deeply | Compare supported and unsupported predictions; inspect weighting, offense mix and homicide timestamp artifacts | Sections 2, 4 and 8 |
| Engineer/select variables | Aggregate related offenses; compute crime, land and temporal diversity; compare A/B/C and engineered alternatives; check block weights and K | Sections 2, 3 and 6 |
| Clarify institutional meaning | Show actual use codes, source-row counts and C4 subtype areas; identify limits of the post-office example | Section 5 |
| Investigate weak clustering and sample size | Shared-space evaluation, group sizes, 30 paired subsample repetitions, geographic-N curves and incident-count controls | Section 6 |
| Improve presentation | Lead with findings and failed expectations; explain denominators and reporting time; move exhaustive curves to backup | Section 9 and presentation outline below |
| Share work in lab sessions | Record assumptions and decisions for team discussion; acknowledge that retrospective revision cannot replace a missed consultation | Process reflection in Section 9 |

The hypotheses were developed **after the presentation and after seeing the original results**. They are exploratory descriptive checks on the same data. We do not present them as preregistered or independently confirmed.

## Data and analytical unit

- The baseline is **206 unique census tracts**, with 24,145 mapped reports from 24,151 source rows in report year 2025. Six rows lack tract codes. Supplied tract codes determine assignment, consistent with Project 2. Released block coordinates are not treated as precise venue locations.
- All nine offense categories, including arson, remain in share denominators. Eight offense shares and nine named land-use shares form the original 17 predictors. Case-number multiplicity alone is not a duplicate rule.
- Named land shares use mapped area as denominator. Unresolved overlap stays in that denominator and is excluded as a predictor. Diversity rescales over the nine resolved named categories, not all physical tract land. Unmapped or ambiguous land is not measured by that entropy.
- The same later land-use snapshot is held fixed for all crime years. The official metadata describes an August 2026 lot extract and August 2025 use-code lookup. It does not establish historical 2023–2025 conditions for every parcel. This limitation is stronger for pooled years than for the nearby-period 2025 baseline.
- SHIFT describes reporting shifts in this extract. Its minute-level match with local REPORT_DAT and disagreement with START_DATE are documented in the teammate audit. DAY is observed as 07:01–15:00, EVENING as 15:01–23:00 and MIDNIGHT otherwise. These are extract-specific empirical boundaries. Weekend also uses local **report** date.
- Each annual crime file covers all 12 reporting months and the same 206 nonmissing tract codes. Mapped records are 34,220 in 2023, 29,290 in 2024 and 24,145 in 2025. Pool **counts before shares**; a separate equal-year average checks sensitivity to the larger 2023 volume. There are still 206 geographic observations, not 618 independent tract-year samples.

The teammate's raw extract and the local raw extract have different SHA-256 hashes. The local 2025 raw file matches Project 2 case–tract multiplicities and every saved tract/offense/shift count, including weekend counts, exactly. This supports aggregate agreement, not byte identity. [Provenance](session3/professor_feedback/data/provenance.json), the [snapshot audit](session3/professor_feedback/data/snapshot_audit.csv) and [annual source hashes](session3/professor_feedback/sample_size/data/source_manifest.json) distinguish the sources. Raw incident files are not duplicated in this folder.

## Hypotheses and a separate methodological check

[Boessen and Hipp (2015)](https://doi.org/10.1111/1745-9125.12074) motivate considering multiple land uses and spatial scales. Their crime count/rate study is not direct evidence for our tract-composition hypotheses. The presentation's [Gathright and Hermann (2024) grocery-theft account](https://www.washingtonpost.com/dc-md-va/2024/05/29/dc-grocery-store-theft-security/) motivates a local theft question. It does not establish that the source's broad other-theft category is shoplifting. H1–H3 are our own predictions; The sample-size experiment separately addresses the instructor’s methodological suggestion.

| Hypothesis | Measurement | Observed evidence | Judgment |
|---|---|---|---|
| H1: commercial land accompanies a larger other-theft share | Continuous tract shares; Spearman/Pearson; count restriction | Spearman 0.524 overall and 0.564 among 169 tracts with at least 50 reports | Descriptive support; neither rate nor causal effect |
| H2: diverse land use accompanies diverse crime | Normalized Shannon entropy over nine land and nine crime categories | Spearman −0.020 overall and −0.059 with at least 50 reports; removing arson leaves about −0.020 overall | Little support for an overall monotone relationship |
| H3: institutional theft is more daytime-oriented and commercial theft more evening/night-oriented | Within-other-theft report shares; equal-tract, pooled and count-restricted comparisons | Typical-tract gaps below two percentage points; evening ordering reverses under count restriction; pooled C4 is more evening-oriented | Weak, weighting-sensitive evidence; occurrence mechanism unresolved |
| Methodological check: increasing observations improves clustering | Geographic-N resampling, pooled incident counts and count control under fixed recipes | No consistent geographic-N silhouette increase; pooling improves the engineered recipe's repeatability more than its silhouette | More rows do not guarantee better separation |

![Continuous associations before interpreting clusters](session3/professor_feedback/figures/associations.png)

A high other-theft share can reflect more theft, fewer reports of other types, or both. Crime and land-use diversity describe evenness and lose category identity. C2 has more varied land use than C1 (0.574 vs 0.403) but less varied crime (0.474 vs 0.622). This counterexample helps explain why the expected diversity relationship is absent.

### Reporting time: conditional denominators change the story

| Other theft only | Day | Evening | Midnight |
|---|---:|---:|---:|
| C2, mean of 44 tracts | 42.72% | 46.32% | 10.96% |
| C4, mean of 15 tracts | 44.59% | 45.15% | 10.26% |
| C2, pooled 4,559 reports | 42.79% | 46.11% | 11.10% |
| C4, pooled 1,288 reports | 41.38% | 50.54% | 8.07% |

![Other-theft reporting shifts under two weighting schemes](session3/professor_feedback/figures/other_theft.png)

The comparison uses other theft as its own denominator, rather than mixing timing with different offense compositions. The small evening difference reverses when retaining tracts with at least 20 other-theft reports: C2 45.93%, C4 46.81%. A typical tract and the aggregate report workload are different summaries. Similarity does not establish statistical equivalence. This analysis uses **2025** timing; the pooled alternative does not supply a new multi-year timing test.

All 127 homicide records have local report times of exactly 00:00. Holding the baseline labels fixed and excluding homicide reduces the C3/C2 violent-midnight comparison from 45.36%/41.48% to 39.12%/39.03%. Across all remaining offenses, C3 still averages 22.54% midnight versus C2 14.88%. Within property reports, it averages 17.61% versus 13.48%. Recording conventions and offense composition explain part, but not all, of the overall contrast. These results cannot identify when the crimes occurred. C3 has the largest midnight share of the nine baseline groups and temporal entropy 0.971, but midnight is still its smallest shift. Citywide violent reports have 40.02% midnight reporting versus 17.15% of all reports. Conditional means exclude one tract without other theft and ten without violent reports; missing conditional shares are not zero. Cluster 0 in the full timing table denotes all tracts.

### Institutional means actual source uses

The supplied source contains 1,010 institutional rows across eight use codes. These are land records, not independently verified facility counts. Religious land is a separate category.

| Use code | Source description | Source rows | Share of C4 institutional area |
|---|---|---:|---:|
| 036 | Dormitory | 61 | 1.74% |
| 082 | Medical | 68 | 4.08% |
| 083 | Educational | 395 | 65.99% |
| 084 | Public Service | 157 | 0.87% |
| 085 | Embassy, Chancery, etc. | 240 | 2.29% |
| 086 | Museum, Library, Gallery | 59 | 23.46% |
| 088 | Health Care Facility | 27 | 1.57% |
| 189 | Special Purpose-Memorial | 3 | No allocated C4 area |

![Composition of C4 institutional land](session3/professor_feedback/figures/institutional_subtypes.png)

The area denominator is **institutional land within C4**, not all C4 land or the entire city. The archived polygon allocation unions duplicate same-code geometry, excludes conflicts with other land categories and separately tracks institutional code overlaps in EPSG:5070. Its C4 institutional totals match the submitted snapshot to under one square metre. The notebook checks area conservation against the current labels and snapshot.

**Post-office example:** no institutional source description explicitly matches “post office,” “postal” or “USPS.” That does not prove a postal facility is absent or commercial. The file supplies use descriptions rather than verified venue names. An actual facility must be linked to its parcel/SSL and source use code; we cannot assign it from its everyday name or the broad Public Service label. The [official metadata](https://www.arcgis.com/sharing/rest/content/items/4dbc33ec9ee44e2092f23ea072501533/info/metadata/metadata.xml?format=default&output=html) supplies the institutional code mapping, not a venue-specific postal decision.

## Profile labels must show the underlying mix

C1 and C2 both have residential as their largest mean land category, but their commercial means are 4.80% and 25.95%, residential means 70.33% and 36.54%, and other-theft means 37.92% and 63.38%. “Commercial-oriented” therefore means relatively enriched, not majority commercial. The notebook uses this clarification rather than relabeling C2 as exclusively commercial.

C3 and C5 share a vacant-enriched description, but differ in assault share (11.91% vs 2.38%), homicide share (2.64% vs 0.16%), theft from auto (13.40% vs 25.99%) and industrial land (0.34% vs 8.13%). These are multivariate profiles, not land-use classes. Dots and boxes in the notebook reveal within-group variation and overlap. Standardized mean contrasts are descriptive, not significance tests.

![Within-group spread behind overlapping names](session3/professor_feedback/figures/overlapping_profile_spread.png)

The [profile brief](session3/professor_feedback/tables/profile_brief.csv), [full profiles](session3/professor_feedback/tables/ward_profiles.csv) and [pair contrasts](session3/professor_feedback/tables/overlapping_label_contrasts.csv) make the numerical basis reviewable. C6/C8/C9 contain one, one and two tracts; they remain descriptive cases and do not support population-level conclusions.

## Complete named cluster summary

The final descriptive partition uses **all 206 tracts in nine Ward groups**. Names describe multivariate enrichment, not exclusive land-use classes. Percentages below are the proportion of observations; land/crime percentages in profile tables are equal-tract means of original shares. C6/C8/C9 are explicitly rare cases.

| Cluster | Name | Tracts | Percent of tracts |
|---|---|---|---|
| 1 | Residential / mixed theft | 91 | 44.17% |
| 2 | Residential with higher commercial share / other theft | 44 | 21.36% |
| 3 | Vacant-enriched / violent composition | 27 | 13.11% |
| 4 | Institutional-enriched / other theft | 15 | 7.28% |
| 5 | Vacant-enriched / vehicle theft | 15 | 7.28% |
| 6 | Rare religious case | 1 | 0.49% |
| 7 | Other land use / theft mix | 10 | 4.85% |
| 8 | Rare mixed/vacant case | 1 | 0.49% |
| 9 | Rare recreational cases | 2 | 0.97% |

![Cluster counts, proportions and a limited two-PC projection](session3/professor_feedback/figures/cluster_sizes_and_projection.png)

The Ward fit uses ten PCs, retaining 82.22%. PC1–PC2 retain only 28.42%; the projection is a display of membership, not proof of good separation. Ward linkage with Euclidean distance favors compact groups. K=2–13, original-variable profiles, rare-case content and practical comparison needs are considered alongside silhouette, rather than maximizing one score. K=9 retains detailed original-feature contrasts but is not a unique natural partition: silhouette is 0.1785 and subsample stability is weak. The five-group alternatives provide coarser, more repeatable comparisons at the cost of different feature emphasis/resolution.

C7's correct name is **Other land use / theft mix**, based on its 55.1% Other land mean. An earlier generated industrial label was incorrect and has been corrected in code, figures and this report. C5, rather than C7, has the notable industrial-land contrast with C3.

## Models, feature selection and common-space evaluation

| Model | Inputs and transformation | Role |
|---|---|---|
| A | Original 8 crime + 9 land shares; StandardScaler; 10 PCs (82.22%); Ward K=9 | Detailed 2025 baseline |
| B | A + all three report-shift shares; 11 PCs; Ward K=9 | Test whether timing creates clearer separation |
| C | Violent, other theft, crime diversity, commercial, institutional, land diversity, day, midnight; 4 PCs; Ward K=9 | Focused temporal alternative; omits explicit residential/vacant measures |
| D | Engineered 10; crime/land weights 25:75; PCA 80%; K-means K=5; 2025 | Coarser, land-emphasized alternative |
| E | Same recipe as D; pooled 2024–2025 offense counts | Preferred recent-pooling sensitivity candidate |

The engineered ten contain four crime shares (violent, vehicle-related, other theft, burglary), five land shares (residential, commercial, institutional, vacant, industrial) and nine-category land diversity. Standardized columns receive multipliers sqrt(0.25/4) and sqrt(0.75/6) for the two blocks. This makes block emphasis explicit. It is an exploratory weighting informed by earlier searches, not an externally validated optimum. A 25/50/75% crime-weight × K=4/5/6 check, with 30 paired subsamples each, exposes its sensitivity in the [complete table](session3/professor_feedback/tables/weight_and_K_sensitivity.csv).

That check reveals a trade-off rather than a unique winner. At 75% land weight, K=4 is slightly more stable than K=5 (ARI 0.919 vs 0.907), but has a lower own-space silhouette (0.284 vs 0.308). Equal crime/land weights at K=5 reduce silhouette to 0.216 and stability to 0.692. E's advantage therefore depends on a land-emphasized objective and should not be presented as invariant to reasonable weighting choices.

| Model | Own-space silhouette | Fixed-2025 common-17 | Fixed-2025 common-10 | Smallest group |
|---|---:|---:|---:|---:|
| A | 0.179 | **0.143** | −0.017 | 1 |
| B | 0.136 | 0.098 | −0.056 | 1 |
| C | 0.215 | 0.023 | 0.049 | 5 |
| D | 0.302 | 0.107 | **0.206** | 14 |
| E | **0.308** | 0.103 | 0.205 | 14 |

![Model rankings depend on the evaluation dimensions](session3/professor_feedback/figures/integrated_model_comparison.png)

Every partition in this table is evaluated on the **same 2025 values** for each common space, including the pooled labels. Original-17 emphasizes the original study dimensions; engineered-10 emphasizes the reduced design. Neither is neutral ground truth. The separate annual experiment uses fixed 2025 scaling but measures each period's crime composition, so E's common-17 score there is 0.117, not 0.103. These are explicitly different evaluations.

At fixed K=9, B combines 36 original C2 tracts and nine C4 tracts in its B1 group, blurring the distinction of interest. It preserves the four C6/C8/C9 rare-case memberships as B8/B6/B9. C disperses them into larger groups and splits the two recreational cases. The best own-PC Ward K is 9 for A, 12 for B and 2 for C; fixing K=9 compares the same resolution, rather than each alternative's maximum. C's two-way score is 0.2946, but its original-17 score is 0.0880 and it cannot represent nine detailed profiles. [Best-K results](session3/professor_feedback/tables/abc_best_Ward_K.csv), [A/B overlap](session3/professor_feedback/tables/baseline_to_temporal_B_membership.csv), [A/C overlap](session3/professor_feedback/tables/baseline_to_focused_C_membership.csv) and [rare memberships](session3/professor_feedback/tables/rare_profile_memberships.csv) make these differences explicit.

Adding timing does not improve original-space separation. C's own-space improvement also fails to preserve the original dimensions. D/E yield larger and more repeatable groups at a coarser resolution, but should not be claimed to recover all nine detailed profiles. [Membership overlap](session3/professor_feedback/tables/baseline_to_pooled_membership.csv) must be inspected before comparing labels: E's group 2 is not automatically original C2.

Earlier robust-scaling alternatives reached roughly 0.61 in their own space because recreational and industrial land contributed about 88% of transformed variance. Some very high scores isolated only a few tracts. These are not adopted as general crime/land-use solutions. A silhouette increase can reflect a change in the question being asked. The [scaling diagnostics](session3/professor_feedback/tables/earlier_scaling_diagnostics.csv) and [earlier selected models](session3/professor_feedback/tables/earlier_highlighted_models.csv) preserve the evidence for this exclusion.

### Does more data improve the score?

| Engineered K-means K=5 | Mapped reports | Geographic N | Own-space silhouette | Subsample ARI mean ± SD |
|---|---:|---:|---:|---:|
| 2025 | 24,145 | 206 | 0.3019 | 0.8487 ± 0.0975 |
| 2024–2025 | 53,435 | 206 | 0.3076 | 0.9073 ± 0.0537 |
| 2023–2025 | 87,655 | 206 | 0.3049 | 0.9040 ± 0.0781 |

![Geographic sample size experiment](session3/professor_feedback/sample_size/outputs/01_geographic_sample_curve.png)

The engineered recipe remains around 0.30 as geographic N rises from 80 to 206; there is no consistent increase. Each N below 206 has 50 random subsets, while N=206 is the single full dataset. Narrower variation partly reflects sampling a larger fraction of the same finite population. This cannot establish the effect of adding genuinely new regions beyond 206.

Original Ward K=9 declines from 0.1785 in 2025 to 0.1636 in two-year pooling and 0.1413 in three-year pooling. More reports are not a general remedy for poor separation. In count-control simulations, the engineered recipe's mean silhouette is 0.3033 with 2025-sized counts drawn from the three-year pool, versus 0.3049 using that full pool. Its gain in separation is small.

The 30 paired stability repetitions refit preprocessing and clustering on 80% of tracts and compare labels on included tracts with each full-data partition. ARI is label-invariant. **Subsample stability is not external validation or prediction of future-year labels.** The two-year option is a practical candidate because of its repeatability and narrower time span than three-year pooling; its small differences do not establish statistically significant superiority. The comparisons and weight search are post hoc.

## Classification and explanations

### One nine-label surrogate; explicit limits on test coverage

The target is the **same nine Ward labels used in clustering and profiling**. No cluster is merged, dropped or assigned a new label for RF. Inputs are exactly the 17 original crime/land shares, excluding GEOID, labels and membership-derived quantities. A 100-tree Random Forest (seed 42, default square-root feature sampling and unrestricted depth) provides a manageable nonlinear surrogate for a small 206-tract dataset and supports probability TreeSHAP. An ANN is not required and is not added without a methodological need. RF does not need the classifier's inputs to be standardized or replaced by PCs.

Of 206 tracts, the six common classes contain 202. A stratified 70:30 split of those gives 141 training and 61 test tracts. The four C6/C8/C9 cases stay in training because a singleton class cannot supply independent training and test observations. **The final fit uses 145 training tracts, all nine labels and 61 disjoint test tracts.** Rare cases are neither duplicated nor synthesized. Five-fold training-only CV validates common-class tracts while retaining the four rare training cases in each fitting fold. Both models use the same folds.

Test metrics below summarize the six labels represented in the holdout. They are **not nine-class generalization estimates**. The rare rows in the confusion matrix have zero support, not zero estimated recall. Clustering used all 206 tracts before splitting, so even common-class performance measures reproduction of a full-data partition rather than external validation or future crime prediction.

| Held-out label reproduction | Correct | Accuracy | Macro precision | Macro recall | Macro F1 |
|---|---:|---:|---:|---:|---:|
| Nine-label Random Forest | 52/61 | 85.25% | 94.19% | 72.33% | 0.792 |
| Majority baseline | 27/61 | 44.26% | 7.38% | 16.67% | 0.102 |

Training-only RF CV averages are accuracy 0.816 (SD 0.060), common-class macro recall 0.726 (0.144) and macro F1 0.742 (0.156). Fold variation and small class supports limit confidence. C5 recall is 2/5 and C7 recall 2/3; the overall accuracy must not obscure them.

![Confusion matrix with rare classes explicitly marked as unassessed](session3/professor_feedback/figures/rf_confusion.png)

| Cluster | Test support | Precision | Recall | F1 |
|---|---|---|---|---|
| 1 | 27 | 0.794 | 1.000 | 0.885 |
| 2 | 13 | 0.857 | 0.923 | 0.889 |
| 3 | 8 | 1.000 | 0.750 | 0.857 |
| 4 | 5 | 1.000 | 0.600 | 0.750 |
| 5 | 5 | 1.000 | 0.400 | 0.571 |
| 6 | 0 | Not estimable | Not estimable | Not estimable |
| 7 | 3 | 1.000 | 0.667 | 0.800 |
| 8 | 0 | Not estimable | Not estimable | Not estimable |
| 9 | 0 | Not estimable | Not estimable | Not estimable |

Full [split counts](session3/professor_feedback/tables/rf_split_counts.csv), [class metrics](session3/professor_feedback/tables/rf_class_metrics.csv), [test metrics](session3/professor_feedback/tables/rf_test_metrics.csv) and [CV folds](session3/professor_feedback/tables/rf_cv_folds.csv) are available.

### Global SHAP

TreeSHAP explains held-out **probabilities for all nine outputs**. The training-only reference contains all four rare cases plus 96 randomly selected common training tracts, giving a deliberately documented 100-tract reference rather than a citywide exposure distribution. Probability reconstruction is checked. Mean absolute SHAP is computed over the 61 test tracts and nine outputs; no training case enters that global held-out importance calculation.

Residential land (0.0386), other theft (0.0241) and commercial land (0.0154) lead globally. These are average absolute probability contributions, not PCA variance, causal effects or crime risk. Averaging over outputs can hide a class-specific institutional or recreational signal.

![Global nine-label surrogate explanations on held-out tracts](session3/professor_feedback/figures/shap_global.png)

### SHAP compared with each descriptive profile

Each descriptive mean says what a group looks like. SHAP says which inputs this fitted surrogate uses to distinguish a class probability against its reference. A high mean need not be the strongest separator if that feature is also common elsewhere. Signs vary with the other features; a median-split summary does not establish monotonicity. The nine comparisons below are supported by the [direction table](session3/professor_feedback/tables/rf_shap_directions.csv), [mean absolute importance](session3/professor_feedback/tables/rf_shap_importance.csv) and explicit rare-case explanations.

| Cluster | Observed profile | Model explanation | Comparison and limit |
|---|---|---|---|
| 1 | Residential 70.3%; other theft 37.9% | Higher residential values raise C1 probability; higher other theft lowers it. | Consistent with a more residential, less other-theft-dominated profile than C2. |
| 2 | Residential 36.5%, commercial 25.9%; other theft 63.4% | Other theft is the leading separator; high residential values pull away. Very high commercial values often add support. | Commercial land helps, but the forest does not apply a universal positive effect above the city median. C2 is relatively commercial, not majority-commercial. |
| 3 | Vacant 30.8%; assault 11.9%, homicide 2.64% | Homicide and assault lead this output; high theft-from-auto values tend to pull away. | Violent composition distinguishes C3 from the other vacant-enriched profile C5. This is not an estimate of violent-crime risk. |
| 4 | Institutional 42.9%; other theft 56.6% | Very high institutional values give strong positive support; high residential values pull away. | Institutional use is class-specific even though it is not the largest global feature. Moderate above-median values need not have positive contributions. |
| 5 | Vacant 30.4%, industrial 8.13%; vehicle theft 27.4%, theft from auto 26.0% | Industrial land is the leading model separator, despite the vehicle-theft profile name. | SHAP adds information beyond the largest crime shares: industrial mean is only 0.34% in C3. Recall is 2/5, so the result is weakly supported by the small test set. |
| 6 | One tract; religious land 65.2% | Own training case: religious +0.064 and residential +0.103 probability contributions. | Case-specific consistency, not a population pattern. The held-out output summary has no true C6 member; fitted training probability 0.58 is not validation. |
| 7 | Other land use 55.1%; residential 20.3% | Other land use leads this output; extreme values add support while high residential values pull away. | Correct name: Other land use / theft mix. The previous industrial label was not supported. The broad Other source category does not identify a specific venue function. |
| 8 | One tract; vacant 37.4%, mixed 31.2%, residential 31.4% | Own training case: mixed +0.059, residential +0.094 and zero commercial +0.057. | The forest uses a combination rather than mixed land alone. Training-case probability 0.61 cannot establish generalization. |
| 9 | Two tracts; recreational mean 37.5% | Own training cases: recreational adds about +0.120/+0.121, with lower residential shares also adding support. | Consistent with the observed recreational cases; fitted probabilities 0.67/0.58 are in-sample descriptions. No rare-class holdout performance is estimable. |

### Summary plots for all nine outputs

Every plot uses the same 61 held-out tracts, including outputs for which the holdout has no true members. C6/C8/C9 panels explain predicted probabilities on that common context; they do not evaluate rare-case accuracy. Their observed training cases are additionally explained below. Each plot includes a readable name and scope label.

**C1 — Residential / mixed theft**

![C1 probability SHAP summary](session3/professor_feedback/figures/shap_class_1.png)

**C2 — Residential with higher commercial share / other theft**

![C2 probability SHAP summary](session3/professor_feedback/figures/shap_class_2.png)

**C3 — Vacant-enriched / violent composition**

![C3 probability SHAP summary](session3/professor_feedback/figures/shap_class_3.png)

**C4 — Institutional-enriched / other theft**

![C4 probability SHAP summary](session3/professor_feedback/figures/shap_class_4.png)

**C5 — Vacant-enriched / vehicle theft**

![C5 probability SHAP summary](session3/professor_feedback/figures/shap_class_5.png)

**C6 — Rare religious case**

![C6 probability SHAP summary](session3/professor_feedback/figures/shap_class_6.png)

**C7 — Other land use / theft mix**

![C7 probability SHAP summary](session3/professor_feedback/figures/shap_class_7.png)

**C8 — Rare mixed/vacant case**

![C8 probability SHAP summary](session3/professor_feedback/figures/shap_class_8.png)

**C9 — Rare recreational cases**

![C9 probability SHAP summary](session3/professor_feedback/figures/shap_class_9.png)

### Rare observed cases: local training explanations

These four waterfalls explain the actual one/two-observation profiles using the same model and background. They are marked **TRAINING CASE**, cannot validate rare-class generalization and must not be interpreted as stable population effects. In particular, a model can reproduce a distinctive training case without identifying a general neighborhood type. Their [signed contributions and fitted probabilities](session3/professor_feedback/tables/rare_case_shap.csv) are retained separately.

![Training-case explanation for 11001000703](session3/professor_feedback/figures/shap_rare_case_11001000703.png)

![Training-case explanation for 11001002202](session3/professor_feedback/figures/shap_rare_case_11001002202.png)

![Training-case explanation for 11001009901](session3/professor_feedback/figures/shap_rare_case_11001009901.png)

![Training-case explanation for 11001980000](session3/professor_feedback/figures/shap_rare_case_11001980000.png)

### Definition and data-quality sensitivity

The original count/coverage checks and commercial-share/land-only definitions are recomputed in [quality sensitivity](session3/professor_feedback/tables/baseline_quality_sensitivity.csv) and [definition sensitivity](session3/professor_feedback/tables/commercial_definition_sensitivity.csv). Land-only selection avoids using crime to select the comparison group, but remains a same-data association. The top-quarter and top-tenth commercial-share rules yield other-theft gaps of 16.77 and 23.00 percentage points, while the most-commercial land-only K=3 group yields only 0.76 points. The combined-Ward gap of 24.56 points therefore cannot be generalized to every definition; crime itself helped construct those Ward labels.

## Three findings and the research question

1. **Commercial enrichment accompanies more other theft in the offense mix, but the commercial-area definition matters.** The continuous association persists with a count restriction, while land-only clustering produces a much smaller contrast than commercial-share cutoffs. A combined-feature cluster difference alone is not independent confirmation.
2. **Similar theft composition does not imply different reporting schedules.** The typical C2/C4 other-theft shift gaps are small and weighting-sensitive. C4 institutional area is predominantly educational and cultural. The data do not support a simple institutional-day/commercial-night occurrence claim, and homicide midnight conventions change part of the violent-timing interpretation.
3. **The tracts support useful comparative profiles more strongly than sharply separated neighborhood types.** Land diversity does not track crime diversity overall; overlapping residential/vacant profiles differ in offense mix and class-specific discriminators. More reports improve the engineered recipe's repeatability much more than its silhouette.

The research question is **partly answered**: we characterize composition and interpretable contrasts across tracts, especially commercial/institutional and the two vacant-enriched profiles. We do not establish natural boundaries, causal land-use mechanisms, occurrence schedules, population-adjusted risk or generalization for the rare profiles.

## Practical interpretation and presentation

For MPD analysts, these findings inform specific comparisons and checks:

- **Other-theft audit comparisons:** match tracts on commercial share and report volume, then compare offense composition. Inspect how results change under continuous land shares and land-only definitions before treating a combined cluster as an operational area.
- **Institutional venue follow-up:** start with the high-volume C4 tracts, connect their educational/cultural parcel subtypes to verified venue identifiers and inspect whether other theft denotes the same event types. Do not classify a post office by name without its parcel/use code.
- **Reporting-time dashboard quality:** flag default 00:00 homicide records and investigate report delays before describing a midnight occurrence pattern or using that chart to argue for a shift allocation.

 Venue identity, actual opening hours and exposure measures would be needed before a staffing or risk inference. The data do not establish that institutional incidents occur during the day or commercial incidents at night.

The revised presentation can use six main slides:

1. Research question and exploratory H1–H3, with literature motivation.
2. The 206-tract unit, denominators, actual institutional categories and reporting-time definition.
3. H1 support and the unsupported H2 prediction, with continuous associations.
4. H3's weak conditional contrast and the homicide timestamp sensitivity.
5. A versus E: original-space detail, coarser-group stability and the limits of sample-size increases.
6. RF/SHAP interpretation, practical implications and remaining uncertainty.

Keep full K curves, weight sweeps and rare cases as backup. Use numerical profile descriptions rather than exclusive land-use names. Report time, weighting and denominators should appear on relevant plots. The missed opportunity for discussion during designated lab sessions is acknowledged in the notebook; this revision cannot retrospectively supply that consultation.

Limits include post hoc hypotheses and tuning, spatial dependence, small conditional counts, compositional constraints, weak separation, mapped-land coverage and conflicts, changing crime periods, fixed later land use, timestamp conventions, unobserved venues and reporting delays, and lack of population/activity exposure. No causal, crime-risk, forecasting or resource-allocation claim follows from these results.

## Reproduce the revision

Clone the `analysis/session3-feedback-integration` branch and retain the repository layout. Use Python 3.12 in an isolated environment. From `session3/professor_feedback/`:

```bash
python -m pip install -r requirements.txt
python execute_notebook.py session3_revised.ipynb
```

Alternatively use **Restart Kernel and Run All** in a Jupyter interface. All aggregate inputs, helper code, figures and result tables are ordinary files in this folder; the notebook no longer embeds an encoded input archive. A default run needs no raw incident download or web access. The sequential runner records rich outputs and fails on a cell error. Both routes execute the same cells.

The raw-source audit is optional. Point `CRIME_DIR` at the archived baseline CSV before running the notebook, or run:

```bash
python audit_raw_sources.py --crime-dir /path/to/archived/crime/files
```

This rechecks the existing Project 2 case–tract assignment audit and all shift/weekend counts, and writes `tables/raw_snapshot_recheck.csv`. It does not mix exports or replace the saved three-export historical audit. The current integration independently rechecked the local 24,151-row baseline (SHA-256 beginning `93f46598`) against the case audit and every saved aggregate; the other two export snapshots remain archived evidence from the teammate, not newly executed raw checks.

The institutional geometry is also an archived allocation: summaries and area conservation are checked against the snapshot in the main notebook. Optional full polygon reconstruction needs GDAL and the original ZIPs:

```bash
python rebuild_institutional_geometry.py --land-zip /path/to/Existing_Land_Use.zip --tract-zip /path/to/tl_2025_11_tract.zip
```

The default `RERUN_SAMPLE_EXPERIMENTS=True` regenerates the 894 sample/period/count-control/stability fits. Set it to `False` for a faster review of the archived local experiment outputs. The additional nine weight/K combinations and 270 subsample fits run separately in the main notebook. All outputs are written under this revision folder; neither the original baseline nor the teammate extension is overwritten.

Reproduction checks include all tract/offense counts, shift/weekend counts, baseline group sizes `[91,44,27,15,15,1,10,1,2]`, valid entropy inputs, share totals, C4 institutional area conservation, 206 labels per model, 30 stability repetitions per period/recipe, the 206/17 classifier input, nine fitted labels, 145/61 split and unassessed rare-class holdout metrics, disjoint train/test IDs, and SHAP probability reconstruction. Executed versions (`tables/executed_versions.json`, available after running the notebook) record the runtime.

The archived institutional allocation is an archived spatial result. Recomputing polygon intersections additionally requires GDAL and the original shapefile ZIPs. The main notebook reproduces the subtype summaries and verifies area conservation; it does not claim to recreate those source geometries. A live current layer may differ. Raw annual reaggregation likewise requires the hashed incident CSVs; provided tract–offense aggregates suffice for every included clustering experiment.

## Rubric coverage and reproducible deliverables

The [rubric checklist](session3/professor_feedback/RUBRIC_CHECKLIST.md) links every required analysis component, including all nine names/counts/proportions, nine fitted target labels, nine SHAP summaries and profile comparisons. Held-out validation of C6/C8/C9 remains unidentifiable from one/two cases and is not claimed. [Data and access instructions](DATA_ACCESS.md) explain default versus optional raw modes and the restored earlier-stage notebooks.

## Completeness check against the teammate analysis

The [coverage audit](session3/professor_feedback/COVERAGE_AUDIT.md) maps all **22 source cells** and reconciles **12 saved CSVs**: ten recomputed result tables plus two archived inputs. All agree at numeric tolerance 1e-10, after sorting the group-size table's tied rows. The [machine-readable comparison](session3/professor_feedback/tables/teammate_result_reproduction.csv) records dimensions and status. This is a retention/reproduction check, not independent scientific validation. The raw optional audit, B/C membership consequences, rare-case handling, zero conditional denominators and reporting-shift caveats are explicitly retained. Repetitive setup/prose was condensed without dropping those calculations.

## References and contributions

- Boessen, A., & Hipp, J. R. (2015). [Close-ups and the scale of ecology: Land uses and the geography of social context and crime](https://doi.org/10.1111/1745-9125.12074). *Criminology, 53*(3), 399–426. Primary text checked for the multi-scale motivation.
- Gathright, J., & Hermann, P. (2024, May 29). [Grocers in D.C. deploy bag bans, receipt scanners in shoplifting battle](https://www.washingtonpost.com/dc-md-va/2024/05/29/dc-grocery-store-theft-security/). *The Washington Post*. Presentation context.
- DCGIS. [Existing Land Use metadata and code mapping](https://www.arcgis.com/sharing/rest/content/items/4dbc33ec9ee44e2092f23ea072501533/info/metadata/metadata.xml?format=default&output=html). Checked December 16, 2026.
- OCTO. [DC Crime Cards report-date guidance](https://octo.dc.gov/service/dc-crime-cards). Shift boundaries and anomalies were checked against the archived extract, rather than inferred from the guidance alone.
- [Project data sources](session3/archive/pre_2026-12-16/README.md#sources); CDS303 Demos 04, 06 and 07, clustering/PCA lectures and Project 3 requirements.
- Teammate temporal extension, commit [`d55acdb`](https://github.com/choise0401/CDS303_Final_Project/commit/d55acdb32b642d285f214fe667805cefade07a99): audit, H1/H2/H3 checks, homicide sensitivity and A/B/C comparisons. Original artifacts remain available.
- Original Session 3 notebook: the earlier six-class RF/SHAP remains as a historical baseline. The current notebook extends fitting and SHAP to all nine labels, with common-class-only holdout evaluation and explicit rare training-case explanations.
- Earlier experiments: institutional source/geometry review, engineered feature/block design and sample-size/pooling stability experiments. Their inputs and scripts are included with provenance.

**Generative AI disclosure.** OpenAI Codex assisted with source comparison, adapting and generating code, execution, checks, visualizations, interpretation and drafting. This disclosure describes assistance with the revision; it does not claim that model validation or the team review can establish causal or independent validity.

## Additional diagnostic figures

The source extension's remaining four figures are retained here as well as in the notebook. The main text above shows the focal findings; these views provide the complete profile, timing and model context.

![Crime and land-use diversity across all nine baseline groups](session3/professor_feedback/figures/diversity.png)

![Tract-average reporting shifts and pooled reporting shifts by offense](session3/professor_feedback/figures/shifts.png)

![A/B/C cumulative PCA variance and own-space silhouette curves](session3/professor_feedback/figures/models.png)

![Baseline profile means and their standardized deviations](session3/professor_feedback/figures/profiles.png)

The additional diagnostics are available at full resolution; all nine SHAP summaries and four training-case explanations appear above:

| Figure | Link |
|---|---|
| More years and the same 206 tracts | [Pooled-year comparison](session3/professor_feedback/sample_size/outputs/02_pooled_years.png) |
| Holding the pooled offense composition fixed while changing record counts | [Incident-count control](session3/professor_feedback/sample_size/outputs/03_incident_count_control.png) |
| Nine-label RF with holdout limited to six common classes | [RF confusion matrix](session3/professor_feedback/figures/rf_confusion.png) |
| C1 probability contributions | [SHAP C1](session3/professor_feedback/figures/shap_class_1.png) |
| C2 probability contributions | [SHAP C2](session3/professor_feedback/figures/shap_class_2.png) |
| C3 probability contributions | [SHAP C3](session3/professor_feedback/figures/shap_class_3.png) |
| C4 probability contributions | [SHAP C4](session3/professor_feedback/figures/shap_class_4.png) |
| C5 probability contributions | [SHAP C5](session3/professor_feedback/figures/shap_class_5.png) |
| C7 probability contributions | [SHAP C7](session3/professor_feedback/figures/shap_class_7.png) |


## Project reports, notebooks and data access

| Stage | Report | Runnable notebook |
|---|---|---|
| Project 1 | [Research-design report](session1/session1.md) | [Retrospective exploration supplement](session1/CDS303_Project1_Exploration_Reproduction.ipynb) |
| Project 2 | [Integration/PCA report](session2/README.md) | [Restored integration/PCA workflow](session2/CDS303_Project2.ipynb) |
| Project 3 | This main report | [Current analysis](session3/professor_feedback/session3_revised.ipynb) |

The original Project 1 exploratory notebook was not located in the saved ZIP/repository search. Its new companion is explicitly retrospective and uses the consistent final aggregates; it is not represented as the historical original. Project 2's runnable companion is restored from supplied integration/PCA code. See [data access and reproduction](DATA_ACCESS.md) for inputs, environment, source hashes and optional raw-mode limits.

Historical materials remain available: [presentation baseline](session3/archive/pre_2026-12-16/README.md), [teammate temporal extension](session3/extension/README.md), and [earlier main progress snapshot](session3/archive/main_before_feedback/README.md). The shared main history contains contributions from GitHub accounts `choise0401` and `junhwa0913`; this is repository-history evidence, not a claim that both people manually wrote every AI-assisted revision.

## Data sources and reference periods

[Data and exact-snapshot instructions](DATA_ACCESS.md) cover DCGIS crime records for 2023–2025, Existing Land Use and 2025 Census TIGER/Line tracts. Default analysis uses provided aggregates. Land use is a fixed later snapshot (metadata: August 2026 lot extract, August 2025 code lookup), not historical parcel reconstruction. The supplied counts are report rows; neither crime shares nor classification probabilities estimate population-adjusted crime risk.
