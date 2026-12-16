# Final Project 3 rubric checklist

This checklist links implemented evidence and distinguishes data limits from missing implementation. It is not a claim about the instructor's grade.

| Requirement | Evidence in the current submission | Scope or limitation |
|---|---|---|
| RQ and audience | Report introduction; MPD Crime Analysts | Composition and tract profiles, not causal risk estimation |
| Data integration and PCA summary | 206 tracts, 8 crime + 9 land shares, StandardScaler, 10 PCs/82.22%; [Project 2 notebook](../../session2/CDS303_Project2.ipynb) | Raw reconstruction is optional and separately documented |
| Algorithm, parameters and cluster count | Ward/Euclidean on ten PCs; K=2–13 comparisons; alternative features/weights/K; final interpretive justification | K=9 is a descriptive choice with weak separation, not a unique optimum |
| Appropriate clustering evaluation | Own/common-space silhouette, group sizes, 30 paired stability repetitions and sample-size controls | Metrics across different spaces are not interchangeable |
| Membership visualization and counts/proportions | [Size/projection figure](figures/cluster_sizes_and_projection.png); [complete named table](tables/cluster_summary.csv) | PC1–PC2 show only 28.42% of standardized variance |
| Every cluster named and profiled on original variables | Nine named groups with count/percentage, original shares, heatmaps, box plots and rare-case interpretation | C7 is corrected to Other land use / theft mix; rare groups are cases |
| Classification target matches clustering | RF fits all nine Ward labels on the original 17 shares, all 206 tracts retained | 145 training/61 test; rare four are training-only |
| RF rationale and reproducible settings | Small-data nonlinear surrogate; 100 trees, seed 42; no classifier scaling/PCA; [split counts](tables/rf_split_counts.csv) | RF is not used as evidence that clusters are intrinsically meaningful |
| No IDs/labels/membership-derived predictors | Explicit feature-list/shape assertions | GEOID is index only, never a predictor |
| Confusion matrix and accuracy/precision/recall/F1 | [Matrix](figures/rf_confusion.png), [test table](tables/rf_test_metrics.csv), [class table](tables/rf_class_metrics.csv), training-only CV | Metrics are estimable only for the six classes represented in the holdout; rare entries are not reported as zero performance |
| Global SHAP visualization and interpretation | Probability TreeSHAP; global held-out importance; training-only 100-tract reference; reconstruction assertions | Average across nine outputs; not PCA variance or a causal effect |
| SHAP summary for each fitted class | Nine separate output summaries, C1–C9 | All use 61 held-out tracts; C6/C8/C9 have no true held-out members |
| High/low contributions and profile comparison | [Nine-cluster comparison](tables/cluster_profile_shap_comparison.csv); directional table; substantive interpretation for every class | Signs depend on the feature combination; median split does not prove monotonicity |
| Rare clusters explained honestly | Four explicitly marked training-case waterfalls and [local contribution table](tables/rare_case_shap.csv) | Case explanations are not test performance or stable population patterns |
| Two/three key findings and RQ answer | Three findings and a separate statement of how the RQ is partly answered | Distinguishes observed composition from untested mechanisms |
| Specific audience implications | MPD comparison-set selection, institutional parcel/event-type follow-up and reporting-time dashboard audit | No unsupported staffing or crime-risk recommendation |
| Limitations and future improvements | Data coverage/denominators, fixed later land use, post hoc selection, PCA loss, weak clusters, classifier/SHAP reference, spatial dependence and rarity | Need verified venue/time/exposure data and genuinely comparable observations |
| Run notebook beginning to end with outputs | Current Project 3 default workflow and optional available raw baseline audit executed; [validation record](tables/validation.json) | Optional raw polygon reconstruction was not rerun in this revision |
| Reports/notebooks/data access for all stages | [Repository main report](../../README.md); Project 1/2 links; [data access](../../DATA_ACCESS.md) | Project 1 companion is explicitly retrospective because the original notebook was not located; Project 2 workflow is restored |
| Team contributions and AI disclosure | Shared main history includes `choise0401` and `junhwa0913`; teammate source commit and revision assistance are disclosed | Commit history is evidence of repository contributions, not a claim that both people manually authored every generated revision |
| Instructor access | Public GitHub repository; relative file/image links verified | Exact historical raw bytes are not promised by changing live downloads |

## The rare-class limitation is not hidden

No method can derive independent training and test observations from a single tract without obtaining new information. The submission therefore fits and explains every observed label, but explicitly limits validation claims. It does not duplicate rare records, fabricate precision/recall values or change labels only to obtain a score. If the instructor requires out-of-sample metrics for every class, more independently observed comparable cases or a separately justified coarser final partition would be required.
