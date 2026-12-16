# Session 3: Crime, land use, reporting time and clustering robustness

**Seungeun Choi · Junhwa Hong · Audience: MPD Crime Analysts**

[Executed notebook](session3_revised.ipynb) · [비교·통합 판단 (한국어)](#session-3-통합-판단-어떤-장점을-가져왔는지) · [Presentation baseline](../README.md) · [Teammate temporal extension](../extension/README.md)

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

The teammate's raw extract and the local raw extract have different SHA-256 hashes. The local 2025 raw file reproduces every saved tract/offense/shift count, including weekend counts, exactly. This supports aggregate agreement, not byte identity. Provenance (`data/provenance.json`, available after running the notebook), the snapshot audit (`data/snapshot_audit.csv`, available after running the notebook) and annual source hashes (`sample_size/data/source_manifest.json`, available after running the notebook) distinguish the sources. Raw incident files are not duplicated in this folder.

## Hypotheses: what the evidence actually says

[Boessen and Hipp (2015)](https://doi.org/10.1111/1745-9125.12074) motivate considering multiple land uses and spatial scales. Their crime count/rate study is not direct evidence for our tract-composition hypotheses. The presentation's [Gathright and Hermann (2024) grocery-theft account](https://www.washingtonpost.com/dc-md-va/2024/05/29/dc-grocery-store-theft-security/) motivates a local theft question. It does not establish that the source's broad other-theft category is shoplifting. H1–H3 are our own predictions; H4 addresses the sample-size suggestion.

| Hypothesis | Measurement | Observed evidence | Judgment |
|---|---|---|---|
| H1: commercial land accompanies a larger other-theft share | Continuous tract shares; Spearman/Pearson; count restriction | Spearman 0.524 overall and 0.564 among 169 tracts with at least 50 reports | Descriptive support; neither rate nor causal effect |
| H2: diverse land use accompanies diverse crime | Normalized Shannon entropy over nine land and nine crime categories | Spearman −0.020 overall and −0.059 with at least 50 reports; removing arson leaves about −0.020 overall | Little support for an overall monotone relationship |
| H3: institutional theft is more daytime-oriented and commercial theft more evening/night-oriented | Within-other-theft report shares; equal-tract, pooled and count-restricted comparisons | Typical-tract gaps below two percentage points; evening ordering reverses under count restriction; pooled C4 is more evening-oriented | Weak, weighting-sensitive evidence; occurrence mechanism unresolved |
| H4: increasing observations improves clustering | Geographic-N resampling, pooled incident counts and count control under fixed recipes | No consistent geographic-N silhouette increase; pooling improves the engineered recipe's repeatability more than its silhouette | More rows do not guarantee better separation |

*Figure in the executed notebook: Continuous associations before interpreting clusters.*

A high other-theft share can reflect more theft, fewer reports of other types, or both. Crime and land-use diversity describe evenness and lose category identity. C2 has more varied land use than C1 (0.574 vs 0.403) but less varied crime (0.474 vs 0.622). This counterexample helps explain why the expected diversity relationship is absent.

### Reporting time: conditional denominators change the story

| Other theft only | Day | Evening | Midnight |
|---|---:|---:|---:|
| C2, mean of 44 tracts | 42.72% | 46.32% | 10.96% |
| C4, mean of 15 tracts | 44.59% | 45.15% | 10.26% |
| C2, pooled 4,559 reports | 42.79% | 46.11% | 11.10% |
| C4, pooled 1,288 reports | 41.38% | 50.54% | 8.07% |

*Figure in the executed notebook: Other-theft reporting shifts under two weighting schemes.*

The comparison uses other theft as its own denominator, rather than mixing timing with different offense compositions. The small evening difference reverses when retaining tracts with at least 20 other-theft reports: C2 45.93%, C4 46.81%. A typical tract and the aggregate report workload are different summaries. Similarity does not establish statistical equivalence. This analysis uses **2025** timing; the pooled alternative does not supply a new multi-year timing test.

All 127 homicide records have local report times of exactly 00:00. Holding the baseline labels fixed and excluding homicide reduces the C3/C2 violent-midnight comparison from 45.36%/41.48% to 39.12%/39.03%. Across all remaining offenses, C3 still averages 22.54% midnight versus C2 14.88%. Within property reports, it averages 17.61% versus 13.48%. Recording conventions and offense composition explain part, but not all, of the overall contrast. These results cannot identify when the crimes occurred.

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

*Figure in the executed notebook: Composition of C4 institutional land.*

The area denominator is **institutional land within C4**, not all C4 land or the entire city. The archived polygon allocation unions duplicate same-code geometry, excludes conflicts with other land categories and separately tracks institutional code overlaps in EPSG:5070. Its C4 institutional totals match the submitted snapshot to under one square metre. The notebook checks area conservation against the current labels and snapshot.

**Post-office example:** no institutional source description explicitly matches “post office,” “postal” or “USPS.” That does not prove a postal facility is absent or commercial. The file supplies use descriptions rather than verified venue names. An actual facility must be linked to its parcel/SSL and source use code; we cannot assign it from its everyday name or the broad Public Service label. The [official metadata](https://www.arcgis.com/sharing/rest/content/items/4dbc33ec9ee44e2092f23ea072501533/info/metadata/metadata.xml?format=default&output=html) supplies the institutional code mapping, not a venue-specific postal decision.

## Profile labels must show the underlying mix

C1 and C2 both have residential as their largest mean land category, but their commercial means are 4.80% and 25.95%, residential means 70.33% and 36.54%, and other-theft means 37.92% and 63.38%. “Commercial-oriented” therefore means relatively enriched, not majority commercial. The notebook uses this clarification rather than relabeling C2 as exclusively commercial.

C3 and C5 share a vacant-enriched description, but differ in assault share (11.91% vs 2.38%), homicide share (2.64% vs 0.16%), theft from auto (13.40% vs 25.99%) and industrial land (0.34% vs 8.13%). These are multivariate profiles, not land-use classes. Dots and boxes in the notebook reveal within-group variation and overlap. Standardized mean contrasts are descriptive, not significance tests.

*Figure in the executed notebook: Within-group spread behind overlapping names.*

The profile brief (`tables/profile_brief.csv`, available after running the notebook), full profiles (`tables/ward_profiles.csv`, available after running the notebook) and pair contrasts (`tables/overlapping_label_contrasts.csv`, available after running the notebook) make the numerical basis reviewable. C6/C8/C9 contain one, one and two tracts; they remain descriptive cases and do not support population-level conclusions.

## Models, feature selection and common-space evaluation

| Model | Inputs and transformation | Role |
|---|---|---|
| A | Original 8 crime + 9 land shares; StandardScaler; 10 PCs (82.22%); Ward K=9 | Detailed 2025 baseline |
| B | A + all three report-shift shares; 11 PCs; Ward K=9 | Test whether timing creates clearer separation |
| C | Violent, other theft, crime diversity, commercial, institutional, land diversity, day, midnight; 4 PCs; Ward K=9 | Focused temporal alternative; omits explicit residential/vacant measures |
| D | Engineered 10; crime/land weights 25:75; PCA 80%; K-means K=5; 2025 | Coarser, land-emphasized alternative |
| E | Same recipe as D; pooled 2024–2025 offense counts | Preferred recent-pooling sensitivity candidate |

The engineered ten contain four crime shares (violent, vehicle-related, other theft, burglary), five land shares (residential, commercial, institutional, vacant, industrial) and nine-category land diversity. Standardized columns receive multipliers sqrt(0.25/4) and sqrt(0.75/6) for the two blocks. This makes block emphasis explicit. It is an exploratory weighting informed by earlier searches, not an externally validated optimum. A 25/50/75% crime-weight × K=4/5/6 check, with 30 paired subsamples each, exposes its sensitivity in the complete table (`tables/weight_and_K_sensitivity.csv`, available after running the notebook).

That check reveals a trade-off rather than a unique winner. At 75% land weight, K=4 is slightly more stable than K=5 (ARI 0.919 vs 0.907), but has a lower own-space silhouette (0.284 vs 0.308). Equal crime/land weights at K=5 reduce silhouette to 0.216 and stability to 0.692. E's advantage therefore depends on a land-emphasized objective and should not be presented as invariant to reasonable weighting choices.

| Model | Own-space silhouette | Fixed-2025 common-17 | Fixed-2025 common-10 | Smallest group |
|---|---:|---:|---:|---:|
| A | 0.179 | **0.143** | −0.017 | 1 |
| B | 0.136 | 0.098 | −0.056 | 1 |
| C | 0.215 | 0.023 | 0.049 | 5 |
| D | 0.302 | 0.107 | **0.206** | 14 |
| E | **0.308** | 0.103 | 0.205 | 14 |

*Figure in the executed notebook: Model rankings depend on the evaluation dimensions.*

Every partition in this table is evaluated on the **same 2025 values** for each common space, including the pooled labels. Original-17 emphasizes the original study dimensions; engineered-10 emphasizes the reduced design. Neither is neutral ground truth. The separate annual experiment uses fixed 2025 scaling but measures each period's crime composition, so E's common-17 score there is 0.117, not 0.103. These are explicitly different evaluations.

Adding timing does not improve original-space separation. C's own-space improvement also fails to preserve the original dimensions. D/E yield larger and more repeatable groups at a coarser resolution, but should not be claimed to recover all nine detailed profiles. Membership overlap (`tables/baseline_to_pooled_membership.csv`, available after running the notebook) must be inspected before comparing labels: E's group 2 is not automatically original C2.

Earlier robust-scaling alternatives reached roughly 0.61 in their own space because recreational and industrial land contributed about 88% of transformed variance. Some very high scores isolated only a few tracts. These are not adopted as general crime/land-use solutions. A silhouette increase can reflect a change in the question being asked.

### Does more data improve the score?

| Engineered K-means K=5 | Mapped reports | Geographic N | Own-space silhouette | Subsample ARI mean ± SD |
|---|---:|---:|---:|---:|
| 2025 | 24,145 | 206 | 0.3019 | 0.8487 ± 0.0975 |
| 2024–2025 | 53,435 | 206 | 0.3076 | 0.9073 ± 0.0537 |
| 2023–2025 | 87,655 | 206 | 0.3049 | 0.9040 ± 0.0781 |

*Figure in the executed notebook: Geographic sample size experiment.*

The engineered recipe remains around 0.30 as geographic N rises from 80 to 206; there is no consistent increase. Each N below 206 has 50 random subsets, while N=206 is the single full dataset. Narrower variation partly reflects sampling a larger fraction of the same finite population. This cannot establish the effect of adding genuinely new regions beyond 206.

Original Ward K=9 declines from 0.1785 in 2025 to 0.1636 in two-year pooling and 0.1413 in three-year pooling. More reports are not a general remedy for poor separation. In count-control simulations, the engineered recipe's mean silhouette is 0.3033 with 2025-sized counts drawn from the three-year pool, versus 0.3049 using that full pool. Its gain in separation is small.

The 30 paired stability repetitions refit preprocessing and clustering on 80% of tracts and compare labels on included tracts with each full-data partition. ARI is label-invariant. **Subsample stability is not external validation or prediction of future-year labels.** The two-year option is a practical candidate because of its repeatability and narrower time span than three-year pooling; its small differences do not establish statistically significant superiority. The comparisons and weight search are post hoc.

## Classification and explanations

The 100-tree Random Forest predicts six retained Ward labels from the 17 original shares. C6/C8/C9's four tracts are excluded from classification, not merged or removed from descriptive profiling. A stratified 70:30 split gives 141 training and 61 test tracts. Cross-validation uses only training data and the same five folds for RF and a majority-class baseline.

| Held-out label reproduction | Accuracy | Balanced accuracy | Macro F1 |
|---|---:|---:|---:|
| Random Forest | 85.25% | 74.55% | 0.786 |
| Majority baseline | 44.26% | 16.67% | 0.102 |

TreeSHAP explains held-out class probabilities using 100 training tracts as background; summed contributions are checked against the forest's probabilities. Residential land, other theft and commercial land lead the global average. Institutional land matters particularly for C4. The notebook includes all six class-specific beeswarms and directional summaries. These are explanations of the surrogate's use of features, not causal effects or independent validation of labels that were constructed from the full dataset.

*Figure in the executed notebook: Global surrogate explanations.*

The original data-quality checks and commercial-share/land-only definitions are recomputed in quality sensitivity (`tables/baseline_quality_sensitivity.csv`, available after running the notebook) and definition sensitivity (`tables/commercial_definition_sensitivity.csv`, available after running the notebook). Land-only group selection does not use crime, reducing reliance on the combined-feature partition when describing an other-theft contrast. It remains a same-data descriptive association.

The alternative definitions do not all give the same story. The top-quarter and top-tenth commercial-share rules show other-theft gaps of 16.77 and 23.00 percentage points, while the most-commercial group in land-only K-means K=3 shows only 0.76 points. That broader group combines different profiles. Consequently, the large combined-Ward gap (24.56 points) cannot be generalized to every commercial-area definition; crime was also used to construct the Ward labels. This qualification complements the positive continuous H1 association.

## Practical interpretation and presentation

For MPD analysts, the actionable analytical next steps are to verify high-volume institutional tracts, inspect reporting delays and midnight defaults by offense, and compare offense composition among places with similar land uses. Venue identity, actual opening hours and exposure measures would be needed before a staffing or risk inference. The data do not establish that institutional incidents occur during the day or commercial incidents at night.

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

Save `session3_revised.ipynb` in a clean folder and use Python 3.12. Install the tested dependencies in an isolated environment:

```bash
python -m pip install numpy==2.3.5 pandas==2.2.3 scipy==1.17.0 scikit-learn==1.8.0 matplotlib==3.10.8 shap==0.54.1 threadpoolctl==3.6.0 nbformat==5.11.1 nbclient==0.11.0 ipykernel==7.4.0
```

Open the notebook in an existing Jupyter interface and select **Restart Kernel and Run All**. Install a Jupyter interface separately if needed. The first code cell materializes the exact aggregate inputs and helper code bundled inside this notebook. Existing conflicting inputs cause an explicit error. Raw incident downloads and web requests are not required. The figures and tables are already embedded as executed outputs for review without running anything.

The published revision consists of this README and notebook; separate PNGs and CSVs are not published as additional artifacts. Running the notebook regenerates its support files locally. The complete workflow was executed sequentially in IPython with no cell errors, including all default experiments, RF and SHAP. Geometry validation checks archived subtype areas against the snapshot; polygon intersections themselves were not rerun in the integrated analysis.

The default `RERUN_SAMPLE_EXPERIMENTS=True` regenerates the 894 sample/period/count-control/stability fits. Set it to `False` only after a full run has generated the local experiment outputs. The additional nine weight/K combinations and 270 subsample fits run separately in the main notebook. All outputs are written under the notebook working directory; neither the original baseline nor the teammate extension is overwritten.

Reproduction checks include all tract/offense counts, shift/weekend counts, baseline group sizes `[91,44,27,15,15,1,10,1,2]`, valid entropy inputs, share totals, C4 institutional area conservation, 206 labels per model, 30 stability repetitions per period/recipe, the 202/17 classifier subset, disjoint train/test IDs, and SHAP probability reconstruction. Executed versions (`tables/executed_versions.json`, available after running the notebook) record the runtime.

The bundled institutional allocation is an archived spatial result. Recomputing polygon intersections additionally requires GDAL and the original shapefile ZIPs. The self-contained notebook reproduces the subtype summaries and verifies area conservation; it does not claim to recreate those source geometries. A live current layer may differ. Raw annual reaggregation likewise requires the hashed incident CSVs; bundled tract–offense aggregates suffice for every included clustering experiment.

## References and contributions

- Boessen, A., & Hipp, J. R. (2015). [Close-ups and the scale of ecology: Land uses and the geography of social context and crime](https://doi.org/10.1111/1745-9125.12074). *Criminology, 53*(3), 399–426. Primary text checked for the multi-scale motivation.
- Gathright, J., & Hermann, P. (2024, May 29). [Grocers in D.C. deploy bag bans, receipt scanners in shoplifting battle](https://www.washingtonpost.com/dc-md-va/2024/05/29/dc-grocery-store-theft-security/). *The Washington Post*. Presentation context.
- DCGIS. [Existing Land Use metadata and code mapping](https://www.arcgis.com/sharing/rest/content/items/4dbc33ec9ee44e2092f23ea072501533/info/metadata/metadata.xml?format=default&output=html). Checked December 16, 2026.
- OCTO. [DC Crime Cards report-date guidance](https://octo.dc.gov/service/dc-crime-cards). Shift boundaries and anomalies were checked against the archived extract, rather than inferred from the guidance alone.
- [Project data sources](../README.md#sources); CDS303 Demos 04, 06 and 07, clustering/PCA lectures and Project 3 requirements.
- Teammate temporal extension, commit [`d55acdb`](https://github.com/choise0401/CDS303_Final_Project/commit/d55acdb32b642d285f214fe667805cefade07a99): audit, H1/H2/H3 checks, homicide sensitivity and A/B/C comparisons. Original artifacts remain available.
- Original Session 3 notebook: six-class RF, training-only CV, probability SHAP, data-quality and commercial-definition checks. Recomputed here from the original 17 shares.
- Earlier experiments: institutional source/geometry review, engineered feature/block design and sample-size/pooling stability experiments. Their inputs and scripts are included with provenance.

**Generative AI disclosure.** OpenAI Codex assisted with source comparison, adapting and generating code, execution, checks, visualizations, interpretation and drafting. This disclosure describes assistance with the revision; it does not claim that model validation or the team review can establish causal or independent validity.


## Session 3 통합 판단: 어떤 장점을 가져왔는지

### 결론

팀원 분석과 우리 실험은 잘한 부분이 다름. 팀원 분석은 **기존 결과를 왜 그렇게 해석할 수 있는지**를 검토하는 데 강점이 있고, 우리 실험은 **다른 변수·군집 설정과 표본 수에서 얼마나 안정적인지**를 검토하는 데 강점이 있음.

그래서 하나를 통째로 채택하기보다, 기존 2025년 Ward 9개 군집을 상세 프로필의 기준으로 유지하고, 재구성한 10개 변수의 2024–2025년 K-means 5개 군집을 넓은 프로필에 대한 민감도 분석으로 함께 제시함. 목적과 입력이 달라 “실루엣이 더 높으니 무조건 더 좋은 모델”이라고 쓰지 않음.

### 비교와 채택 이유

| 항목 | 팀원 분석의 장점 | 우리 실험의 장점 | 통합본에서 한 일 |
|---|---|---|---|
| 가설 | 문헌과 연결한 H1/H2/H3, 지지되지 않는 결과도 명시 | Institutional 실제 구성과 시간 가설의 전제 확인 | 문헌의 실제 주장과 우리 예측을 구분하고, 예상·측정·판단을 표로 연결 |
| 시간 | SHIFT가 신고 시간이라는 검증, 살인 자정 기록, 조건부 분모와 가중치 비교 | 원자료 재연결 및 기존 군집과 일치 확인 | 2025년 신고 시간 분석 유지, 발생 시간이나 영업시간으로 단정하지 않음 |
| 변수 | 범죄·토지·시간 다양성, 중복 방향 점검, A/B/C 비교 | 유사 범죄 통합, 명시적 범죄·토지 블록 가중치 | A/B/C와 D/E를 함께 평가하고 가중치·K 민감도도 추가 |
| 군집 평가 | 기존 17개 변수의 공통 공간 평가, 원래 군집과 ARI 비교 | 부분표본 반복 안정성, 군집 크기, 사건 수 통제 | 같은 측정값의 공통 공간 평가와 반복 안정성을 구분 |
| Institutional | 추가 데이터 필요성을 설명 | 실제 원자료 8개 코드, C4 세부 용도 면적 확인 | 교육·문화시설 중심이라는 근거와 우체국 분류의 미확인 상태를 명시 |
| 샘플 수 | 주로 2025년 206개 tract의 확장 변수 검토 | 지역 수와 사건 기록 수를 분리한 실험 | 894개 고정 설정 실험 재실행, 지역을 복제해 샘플을 늘리지 않음 |
| RF/SHAP | 기존 분석의 한계와 해석 유지 | 대안 군집을 자동으로 정답 취급하지 않는 평가 | 원래 6개 평가 가능 라벨의 RF/SHAP을 다시 실행, 가짜 외부 검증으로 쓰지 않음 |

### 교수님 피드백을 반영한 핵심 변화

1. **“상업지역이니까 절도가 많음”에서 한 단계 더 나감.** 군집을 만들 때 이미 범죄를 사용했으므로, 군집 간 절도 차이만으로 가설이 검증됐다고 하지 않음. 상업 토지 비율과 other theft 비율의 연속적 관계를 먼저 확인함. 전체 Spearman 0.524, 기록 50건 이상 지역에서는 0.564임. 다만 발생률이나 인과효과는 아님.
2. **예상과 다른 결과를 설명함.** 토지이용 다양성과 범죄 다양성은 거의 관계가 없음(−0.020). 다양성이 높으면 모든 범죄가 다양하게 발생할 것이라는 단순한 예상이 이번 자료에서는 지지되지 않음.
3. **Institutional 낮 / Commercial 밤이라는 예상도 그대로 검토함.** Other theft 안에서 비교하면 C2·C4의 평균 시간대 차이는 2%p 미만임. 사건 수를 기준으로 합치거나 적은 기록의 tract를 제외하면 저녁 비중의 순서가 바뀜. “발생 시간 가설이 맞음”이라고 결론 내릴 근거가 약함.
4. **Institutional을 실제 자료로 설명함.** C4 institutional 면적의 65.99%가 교육시설, 23.46%가 박물관·도서관·갤러리임. 전체 tract 면적의 비중이 아님. 우체국은 이름이 확인되는 개별 시설 자료가 없어 아직 분류를 확정할 수 없음. Public Service를 우체국으로 치환하지 않음.
5. **C1·C2, C3·C5의 이름 문제를 수치로 풀어냄.** C2도 주거 토지가 가장 크지만 C1보다 상업 토지 비중이 높음. C3·C5는 vacant 특성을 공유하면서 폭력범죄 구성과 차량 관련 절도, 산업 토지 비중이 다름. 평균과 분포를 같이 보여주고 배타적인 토지 유형처럼 이름 붙이지 않음.
6. **실루엣 증가와 안정성을 구분함.** 10개 변수·5개 군집에서는 2025년 0.302 → 2년 합산 0.308이고, 반복 안정성 ARI는 0.849 → 0.907임. 점수 상승보다 반복성 개선이 큼. 기존 Ward는 3년을 합치면 0.179 → 0.141로 내려가므로 사건이 늘면 무조건 좋아진다는 결론은 불가능함.
7. **발표의 논리를 바꿈.** 방법 나열보다 질문 → 가설 → 실제 증거 → 예상과 다른 결과 → 모델 선택의 이유 → 한계 순서로 설명함. 전체 실루엣 곡선과 세부 탐색 표는 보조 자료로 둠.

### 어떤 모델이 더 나은가

| 평가 목적 | 권장 해석 |
|---|---|
| 기존 2025년의 17개 변수와 상세 사례를 설명 | A: 기존 Ward K=9를 기준으로 사용. 다만 약한 분리와 1~2개 tract의 희귀 군집 한계 명시 |
| 더 큰 묶음으로 토지이용 중심의 프로필을 안정적으로 비교 | E: 2024–2025년·10개 변수·K-means K=5를 후속 후보로 사용 |
| 시간대 자체의 해석 | 시간 변수를 군집에 무조건 넣기보다, 기존 프로필 안에서 같은 범죄 종류의 조건부 신고 시간 비교를 우선 |
| 객관적인 단일 승자 주장 | 현재 자료로는 부적절. 입력 공간·기간·가중치·K가 다르고, 어느 공통 공간을 쓰느냐에 따라 순위가 달라짐 |

고정된 2025년 원래 17개 변수에서 점수를 계산하면 A 0.143, D 0.107, E 0.103임. 반면 재구성한 10개 변수에서는 D/E가 약 0.205로 더 높음. 평가 기준이 서로 다른 연구 목적을 반영하므로 이 사실을 함께 제시함. E의 반복 안정성은 높지만, 군집이 자연스럽게 뚜렷하게 갈린다고 주장하지 않음.

가중치 25:75도 이전 탐색에서 나온 선택이므로 정답으로 고정하지 않음. 2년 자료에서 범죄 가중치 25/50/75%와 K=4/5/6의 조합을 30번씩 부분표본 재분석해 표에 남김. 반복 실험의 ARI와 “기존 군집과 얼마나 비슷한지”를 나타내는 ARI는 서로 다른 값임.

추가 확인 결과, 토지 가중치 75%에서는 K=4가 K=5보다 조금 더 안정적임(0.919 vs 0.907). 반면 실루엣은 K=5가 높음(0.308 vs 0.284). 범죄·토지 가중치를 50:50으로 바꾸면 K=5 실루엣은 0.216, 안정성은 0.692로 내려감. 따라서 E의 장점은 토지이용을 더 중시하는 목적에 조건부임.

상업지역 정의도 중요함. 상업 토지 상위 25%·10%로 나누면 other theft 차이가 16.77·23.00%p지만, 토지이용만으로 K=3을 만든 뒤 가장 상업적인 군집을 고르면 차이가 0.76%p에 그침. 연속적인 H1의 양의 관계와 별개로, 큰 군집 간 차이가 어떤 상업지역 정의에서도 나타난다고 말하면 안 됨. 좋은 결과만 모으지 않고 이 민감도도 통합본에 남김.

### 수정 위치와 재현 범위

- 이 폴더의 [통합 노트북](session3_revised.ipynb)과 이 README를 주 분석 문서로 사용함. 입력 집계와 보조 코드는 노트북에 포함되어 첫 실행 시 로컬에 생성됨.
- 기존 `session3/session3.ipynb`와 팀원의 `session3/extension/`은 비교 근거로 남김. 원래 결과를 덮어쓰지 않음.
- 노트북은 집계 입력에서 가설·군집·반복 실험·RF·SHAP·그림을 다시 계산함. 원자료와 동일한 모든 공간 교차 연산을 기본 실행에서 다시 하는 것은 아님. Institutional 공간 집계는 기존 결과의 면적 보존과 snapshot 일치를 검증함.
- 2023/2024/2025년을 합쳐도 지역은 206개임. 206개보다 많은 새 지역이 들어왔을 때의 효과는 검증하지 못함.
- 교수님이 말씀하신 lab session에서의 중간 논의는 뒤늦은 수정으로 대체할 수 없으므로, 문서에서 이를 수행했다고 주장하지 않음.

팀원에게 설명한다면: **“네가 한 시간·가설 검토를 중심으로 두고, 우리가 한 institutional 세부 분류랑 변수 재구성·표본 수·안정성 실험을 붙였음. 기존 9개 군집은 설명 기준으로 남기고, 2년 합산 5개 군집은 더 안정적인 큰 분류 후보로 비교함. 실루엣이 높다는 이유만으로 모델을 바꾸지는 않았음.”**
