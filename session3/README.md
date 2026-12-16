> **Post-presentation revision:** Read the [integrated feedback report](professor_feedback/README.md) and [executed revised notebook](professor_feedback/session3_revised.ipynb) for hypotheses, institutional definitions, reporting-time checks, shared-space model comparisons and sample-size/stability experiments. This page and its original notebook remain the presentation baseline.

# CDS 303 Final Project 3

**Team:** Seungeun Choi and Junhwa Hong

**Audience:** Metropolitan Police Department (MPD) Crime Analysts

**Analysis:** [Executed notebook](session3.ipynb)

How do crime composition and land use vary across Washington, D.C. census tracts, particularly in commercial-oriented areas, and what neighborhood profiles can be identified? The analysis covers 206 tracts and uses 2025 reported crime data and mapped land use. Each profile reports averages of tract-level shares, with equal weight per tract. Crime percentages describe the composition of reported incidents. Land percentages refer to mapped land area.

**Post-presentation extended analysis**

The [extended report](extension/README.md) and [executed notebook](extension/temporal_analysis.ipynb) supplement the original Ward K = 9 baseline. Across 206 tracts, commercial land share tracked other-theft share (Spearman ρ = 0.524), while land-use and crime diversity showed little association. Commercial and institutional tracts had similar average other-theft reporting shifts. Cluster 3 retained a higher midnight share after excluding homicide. The extension compares three feature sets and keeps the original classification and SHAP results.

## Key Methods

Project 2 aggregated reported offense counts and land-use areas by census tract and joined the resulting shares on GEOID. We standardized the eight crime shares and nine land-use shares used in Project 2. PCA scores come from an explicit `pca.transform()`. The first ten PCs retained 82.22% of standardized variance. We compared K-means and Ward clustering on original standardized shares and on the retained scores for K = 2–13. The team retained Ward linkage with Euclidean distance at K = 9 based on its silhouette of 0.1785 and the interpretability of the original-variable profiles. Individual tract characteristics, data quality, and centroid distances informed the decision to retain the three smallest groups as descriptive cases.

The Random Forest used 100 trees and seed 42, with a stratified 70:30 split and five stratified cross-validation folds within the training partition. It used the 17 original percentages without further scaling and was evaluated against a training majority-class baseline. TreeSHAP explained the six class probabilities for all 61 test tracts using 100 training tracts as background. Supplementary analyses filtered fixed Ward profiles, compared a separate PCA-based K-means K = 3 model with 20 initializations, and applied three definitions based only on land use.

![Silhouette scores by cluster count for K-means and Ward on standardized shares and retained PCA scores](figures/silhouette-comparison.png)

The silhouette comparison identified Ward on the retained PCs at K = 9 as the leading candidate. The absolute score indicates limited separation.

## Ward profiles

| Cluster | Tracts | Share of tracts | Profile |
|---|---:|---:|---|
| 1 | 91 | 44.17% | Residential and Mixed Theft |
| 2 | 44 | 21.36% | Commercial-Oriented and Other Theft |
| 3 | 27 | 13.11% | Vacant Land and Violent Crime Composition |
| 4 | 15 | 7.28% | Institutional Land and Other Theft |
| 5 | 15 | 7.28% | Elevated Industrial and Vacant Land with Vehicle Theft |
| 6 | 1 | 0.49% | Religious Land and Motor Vehicle Theft |
| 7 | 10 | 4.85% | Other Land Use and Theft |
| 8 | 1 | 0.49% | Mixed and Vacant Land with Theft |
| 9 | 2 | 0.97% | Recreational Land and Theft |

![Number of census tracts in each Ward cluster](figures/ward-cluster-distribution.png)

![Ward cluster membership projected onto the first two principal components](figures/ward-pca-scatter.png)

The largest profile contains 91 tracts. Three profiles contain one or two tracts. The scatterplot shows the first two PCs, while the fitted groups use ten.

![Heatmap of mean crime composition by Ward cluster](figures/ward-crime-profiles.png)

![Heatmap of mean land-use composition by Ward cluster](figures/ward-land-use-profiles.png)

Cluster 2 averaged **25.95% commercial land** and **63.38% other theft**. Cluster 1 averaged **70.33% residential land** and **37.92% other theft**. Cluster 4 averaged **42.86% institutional land** and **56.62% other theft**, so a high other-theft share also appeared outside the commercial-oriented profile. Cluster 3 combined more vacant land with higher shares of several violent offense categories. The religious, mixed and vacant, and recreational profiles in Clusters 6, 8, and 9 are descriptive cases. Their nearest-centroid distances exceeded the distances among the larger clusters, and the crime-count and mapped-coverage diagnostics qualify their interpretation.

Cluster 5 had the highest mean industrial land share (**8.13%**) and more vacant land than the residential, commercial-oriented, or institutional profiles. Cluster 7 had the highest mean share of the Other land-use category (**55.07%**) and the highest theft-from-auto share (**31.24%**) among groups with at least five tracts.

## Reproducing Ward labels

The supervised dataset contains **202 tracts** from Clusters **1, 2, 3, 4, 5, and 7**. The two singleton clusters cannot occur in both partitions, and the two-tract cluster cannot support a meaningful holdout and five-fold evaluation. **The classification exclusions are a proposed team decision pending final approval.** All four tracts remain in the nine-cluster description.

| Test metric | Random Forest | Majority baseline |
|---|---:|---:|
| Correct labels | 52/61 | 27/61 |
| Accuracy | 85.25% | 44.26% |
| Balanced accuracy | 74.55% | 16.67% |
| Macro precision | 0.942 | 0.074 |
| Macro recall | 0.746 | 0.167 |
| Macro F1 | 0.786 | 0.102 |

The 141 training and 61 test tracts included all six labels. Mean training cross-validation balanced accuracy was **0.712** (SD **0.158**), versus **0.167** for the baseline. Cluster 2 had **85.7% precision** and **92.3% recall**. Cluster 5 recall was **20%** (one of five tracts), illustrating how overall agreement can mask weak performance on one group.

![Confusion matrix of Random Forest predictions against held-out Ward labels](figures/confusion-matrix.png)

The matrix shows that three of the four missed Cluster 5 tracts were classified as Cluster 1 and one as Cluster 2.

## SHAP explanations

The leading global SHAP features were **residential land, other theft, and commercial land**. Other theft and commercial land led for Cluster 2. Higher other-theft shares and some of the highest commercial shares raised Cluster 2 probabilities; higher residential shares tended to favor Cluster 1. Assault with a dangerous weapon and homicide helped distinguish Cluster 3, and institutional land was most important for Cluster 4. Section 5 includes six beeswarms and verifies the SHAP output against the probability columns in `rf.classes_`.

![Global SHAP feature importance across test tracts and fitted Ward classes](figures/shap-global-importance.png)

### Class-specific beeswarms

Each dot represents a test tract. Color shows its feature value and horizontal position shows how that feature moved the model's probability for the class. Read each plot on its own horizontal scale. The plots explain model predictions and do not establish causal effects.

![SHAP beeswarm for Cluster 1, Residential and Mixed Theft](figures/shap-beeswarm-cluster-1.png)

Higher residential shares generally pushed predictions toward Cluster 1. Higher other-theft shares generally pushed them away.

![SHAP beeswarm for Cluster 2, Commercial-Oriented and Other Theft](figures/shap-beeswarm-cluster-2.png)

Other theft had the strongest contribution overall. The highest commercial shares had large positive contributions for some tracts, even though the median commercial-land contribution among tracts above the test-set median commercial share was still negative.

![SHAP beeswarm for Cluster 3, Vacant Land and Violent Crime Composition](figures/shap-beeswarm-cluster-3.png)

Higher assault with a dangerous weapon and homicide shares supported Cluster 3 predictions, consistent with its offense profile.

![SHAP beeswarm for Cluster 4, Institutional Land and Other Theft](figures/shap-beeswarm-cluster-4.png)

The largest institutional land shares made the strongest positive contributions for Cluster 4. High other-theft shares also supported some Cluster 4 predictions, consistent with the descriptive profile.

![SHAP beeswarm for Cluster 5, Elevated Industrial and Vacant Land with Vehicle Theft](figures/shap-beeswarm-cluster-5.png)

Higher industrial and vacant land shares supported some Cluster 5 predictions. The low held-out recall limits how consistently those signals can be interpreted.

![SHAP beeswarm for Cluster 7, Other Land Use and Theft](figures/shap-beeswarm-cluster-7.png)

Lower residential shares generally supported Cluster 7. High shares of Other land use also contributed strongly for some tracts.

## Sensitivity and interpretation

| Commercial definition or sample | Tracts selected | Other-theft gap vs. remaining tracts |
|---|---:|---:|
| Ward profile, full sample | 44 | +24.56 pp |
| Fixed Ward profile with at least 20 crimes and 50% mapped coverage | 26 | +25.11 pp |
| Supplementary K-means on ten PCs | 60 | +30.43 pp |
| Upper quarter by commercial land share | 52 | +16.77 pp |
| Upper tenth by commercial land share | 21 | +23.00 pp |
| Most commercial land-use-only cluster | 61 | +0.76 pp |

In the filtered Ward comparison, 151 tracts remained. Cluster 2 averaged 62.78% other theft, compared with 37.66% for the rest. The larger gaps for clusters built from both crime and land-use shares partly reflect use of other theft as a clustering input. The data support a descriptive commercial and other-theft pattern whose magnitude depends on the definition of commercial-oriented areas.

MPD analysts can use these profiles to identify comparable tracts and examine their crime mix, including institutional tracts with a large other-theft share. Check incident totals and relevant exposure measures before drawing conclusions about crime burden.

## Limitations

- The silhouette indicates limited separation. Uneven cluster sizes, four exclusions from the supervised analysis, and small test supports constrain generalization.
- Low crime counts can make shares unstable. Land-use shares reflect partial mapped coverage and unresolved overlap. The crime and land-use source vintages may differ.
- Changing the commercial-area definition changes the size of the observed gap. Using crime shares to form the profiles can amplify the differences being described.
- Ward clustering used all tracts before the classification split. Validation measures agreement with generated labels for the six included classes. The data and SHAP attributions do not establish causal effects or forecast crime. Further work could establish profiles independently of outcomes and compare them across years or geographically held-out tracts.

## Reproduce the analysis

Run [session3.ipynb](session3.ipynb) from a fresh Python kernel with the working directory set to `session3/`. It reads [the integrated Session 2 CSV](../session2/tract_combined_unscaled.csv). The preprocessing and original data provenance are documented in the [Project 2 report](../README.md).

The verified kernel used Python 3.12.7 and the following direct analysis dependencies:

```sh
python -m pip install numpy==1.26.4 pandas==2.2.2 scipy==1.13.1 scikit-learn==1.5.1 matplotlib==3.9.2 seaborn==0.13.2 yellowbrick==1.5 shap==0.49.1
```

The former `%pip install yellowbrick` cell was converted to a setup note to make notebook execution independent of package downloads. The comment-only Section 2.4 heading cell was restored to Markdown. The existing modeling, plotting, and profiling code and seeds were preserved. The notebook checks the 206 tract rows and original Ward counts, the six-class input and split, and the SHAP class mapping.

## Sources

- DC Metropolitan Police Department / DCGIS. [Crime Incidents in 2025](https://opendata.dc.gov/datasets/DCGIS::crime-incidents-in-2025).
- DC Office of the Chief Technology Officer, Office of Planning, and Office of Tax and Revenue. [Existing Land Use](https://opendata.dc.gov/datasets/DCGIS::existing-land-use).
- U.S. Census Bureau. [2025 TIGER/Line census tract files](https://www2.census.gov/geo/tiger/TIGER2025/TRACT/), DC file `tl_2025_11_tract.zip`.
- CDS 303, Sohyun Park. `CDS303_Demo_06 (2).ipynb`, cells 7, 10, and 22–24 for standardization, PCA, and score projection. `week11_1_dimensionality_reduction.pdf`, pp. 31–34 for component retention and projection.
- CDS 303, Sohyun Park. `CDS303_Demo_07 (2).ipynb`, cells 8, 12, 24, 26, 28, and 33 for Ward, dendrograms, K-means, silhouette, elbow, and profile summaries. `week13_1_cluster_analysis (1).pdf`, p. 40 for Ward linkage. `week13_2_cluster_analysis (2) (1).pdf`, pp. 23–24 for silhouette interpretation.
- CDS 303, Sohyun Park. `week5_1_Lab3.pdf`, pp. 5–6 for Random Forest parameters and cross-validation. `week3_1_overfitting (1).pdf`, pp. 17–18 for holdout and cross-validation. `week3_2_imbalanced_classes (1).pdf`, pp. 4–9 for confusion matrices and class-level measures.
- CDS 303, Sohyun Park. `CDS303_Demo_04.ipynb`, cells 15, 29, and 39–53 for a stratified holdout, evaluation, SHAP sampling, output checks, and plots. The demo uses an ANN, and this project adapts those steps to the forest. `week7_1_ann(3).pdf`, p. 14 for SHAP interpretation.
- Team working reference. `session3_rf_shap.ipynb`, cells 13, 35–37, 40–42, 50, and 56 for the supplementary K-means settings, Random Forest and TreeSHAP workflows, and sensitivity checks. Cell numbers refer to one-based notebook positions, including Markdown.

## Team contributions and AI disclosure

The primary team notebook contains the feature selection, PCA, original clustering comparison, Ward selection, and small-cluster investigation. Repository history records the Project 3 PCA and clustering changes under the author handle `hllyyllh10`. The supplied teammate notebook contributed the initial Random Forest, TreeSHAP and sensitivity workflows. Repository history separately records Seungeun Choi's Project 2 reporting and source documentation used here. The team should confirm individual Project 3 contribution statements before submission. The working reference does not record an individual author.

OpenAI Codex assisted with the Section 3.5 synthesis, adaptation of the instructor and teammate workflows to Ward labels, construction and execution of Sections 4–7, verification of executed results, and drafting the report. Figures, metrics, and interpretations use the executed Ward-based analysis and the separately fitted sensitivity models. The team should review the interpretations, classification exclusions, and contribution statements before submission.

## Official assignment checklist

Reviewed against the supplied *Final Project 3: Clustering, Classification & Explainable AI* instructions.

| Requirement | Status |
|---|---|
| 1. Clustering using PCA results, with input and algorithm rationale, parameters, cluster-count justification, quality metrics, plots, counts, and proportions | Covered in notebook Sections 1–2 and 3.5, and summarized in this report. The final choice considers silhouette and interpretability. |
| 2. Original-variable profiles, distinguishing or unexpected patterns, descriptive names, and supporting tables and visuals | Covered for all nine clusters in notebook Section 3 and the Ward profiles above. |
| 3. Justified classifier, Ward targets, eligible predictors, split, preprocessing, settings, and confusion matrix and metrics | Covered in notebook Section 4 for the six proposed classes. Team confirmation of the exclusions remains pending. |
| 4. Global and class-specific SHAP plots, direction and interpretation of feature contributions, and comparison with cluster profiles | Covered in notebook Section 5 and this report for all six fitted classes. Clusters 6, 8, and 9 have descriptive profiles and no fitted class probabilities or beeswarms. Confirm with the team and check whether the instructor expects SHAP coverage for all nine descriptive clusters. |
| 5. Key findings, answer to the research question, audience-specific uses, limitations, and future improvements | Covered in notebook Section 7 and the report. |
| Final report, with research question, audience, integration and PCA summary, methods, results, explanations, tables, and figures | Covered in this report and the linked Project 2 documentation. |
| Reproducible Python notebook with code, comments, settings, and saved outputs | Project 3 has a previously verified top-to-bottom run. This documentation review used its saved outputs. |
| Repository overview, three reports, notebooks, sources, and data access | Indexed in the [root README](../README.md). The Project 1 exploration notebook supports its report. A notebook for its separate preliminary service and clustering checks has not been located. |
| Shared repository contributions and generative AI disclosure | Both team members appear in the repository history. Individual Project 3 contribution statements remain pending team confirmation. AI use is disclosed above. |
| Same-team GitHub repository, submitted URL, and instructor access | The same repository remote is configured. Publication of the final changes, URL submission, and instructor access remain unverified. |

