# Final Project 3 — Progress Report

**Status:** Work in Progress  
**Last Updated:** December 1, 2026  
**Branch:** Clustering

## 1. Project Overview

This project investigates how crime composition and land-use characteristics vary across Washington, D.C. census tracts, with particular attention to commercial-oriented areas.

The objective is to identify meaningful neighborhood profiles that can provide useful insights for MPD Crime Analysts.

This document summarizes the analysis completed so far, the reasoning behind the selected clustering model, and the remaining tasks for Final Project 3.

## 2. Data Preparation and PCA

The integrated dataset from Final Project 2 was reused for this analysis.

- Observations: 206 census tracts
- Selected crime variables: 8
- Selected land-use variables: 9
- Total input features: 17
- Standardization: StandardScaler

PCA was reproduced using the same selected variables as in Final Project 2.

The first ten principal components were retained based on the previously established 80% cumulative explained variance threshold.

| Item | Result |
|---|---:|
| Original features | 17 |
| Retained principal components | 10 |
| Cumulative explained variance | 82.22% |

The retained PCA scores were used as one of the candidate inputs for clustering.

## 3. Clustering Experiments

Four clustering configurations were examined.

| Experiment | Algorithm | Input |
|---|---|---|
| A | K-means | Standardized original variables |
| B | K-means | Retained PCA scores |
| C | Hierarchical clustering (Ward) | Standardized original variables |
| D | Hierarchical clustering (Ward) | Retained PCA scores |

Each configuration was evaluated using K values ranging from 2 to 13.

The evaluation included:

- Silhouette scores
- Elbow method for K-means
- Dendrograms for hierarchical clustering
- Cluster size distributions
- Preliminary cluster profiles using original variables

### 3.1 Silhouette Score Results

| Model | Best K | Highest Silhouette Score |
|---|---:|---:|
| K-means — Original | 8 | 0.1376 |
| K-means — PCA | 10 | Approximately 0.177 |
| Hierarchical — Original | 11 | 0.1129 |
| Hierarchical — PCA | 9 | Approximately 0.179 |

PCA-based configurations generally achieved higher silhouette scores in their respective feature spaces.

However, silhouette scores calculated in different feature spaces should be compared with caution.

### 3.2 Elbow Method Results

| Input | Suggested K |
|---|---:|
| Standardized original variables | 4 |
| Retained PCA scores | 8 |

The elbow method and silhouette scores suggested different numbers of clusters. Therefore, neither metric was used as the sole criterion for final model selection.

## 4. Final Model Selection

Several configurations with relatively high silhouette scores produced extremely small clusters, including singleton clusters.

These configurations may identify unusual census tracts, but they present challenges for meaningful interpretation and subsequent classification.

Additional configurations with fewer clusters were therefore examined.

| PCA-based K-means | Silhouette Score | Minimum Cluster Size |
|---|---:|---:|
| K = 2 | Approximately 0.171 | 67 |
| K = 3 | 0.1635 | 40 |
| K = 5 | 0.1521 | 15 |
| K = 6 | 0.1502 | 12 |

Preliminary cluster profiles were also examined using the original crime and land-use variables.

### Selected Configuration

- Algorithm: K-means
- Input: PC1–PC10
- Number of clusters: 5
- Random state: 2025
- Silhouette score: 0.1521
- Minimum cluster size: 15

The five-cluster configuration was selected because it provides a reasonable balance between cluster separation, cluster size, interpretability, and relevance to the research objective.

Although K = 3 achieved a higher silhouette score, K = 5 revealed more detailed residential crime profiles and an additional neighborhood profile characterized by a relatively high share of other land use.

K = 6 provided further detail but produced a smaller minimum cluster size and a slightly lower silhouette score.

The selected configuration should not be interpreted as a statistically unique optimal solution.

## 5. Preliminary Cluster Profiles

| Cluster | Census Tracts | Proportion | Preliminary Profile |
|---|---:|---:|---|
| 1 | 23 | 11.17% | Residential and theft from auto |
| 2 | 53 | 25.73% | Commercial-oriented and other theft |
| 3 | 85 | 41.26% | Residential and mixed theft composition |
| 4 | 15 | 7.28% | Other land use and theft |
| 5 | 30 | 14.56% | Vacant land and violent crime composition |
| Total | 206 | 100% | |

### Key Preliminary Findings

**Cluster 1**

- Residential land share: 61.82%
- Theft from auto share: 47.66%

**Cluster 2**

- Commercial land share: 21.53%
- Other theft share: 67.50%

This profile is particularly relevant to the research question and is consistent with the commercial land and other theft pattern identified in the previous PCA analysis.

**Cluster 3**

- Residential land share: 65.56%
- Other theft share: 39.21%
- Motor vehicle theft share: 22.51%

**Cluster 4**

- Other land-use share: 47.98%
- Theft from auto share: 32.04%

**Cluster 5**

- Vacant land share: 33.57%
- Assault with a dangerous weapon share: 11.98%
- Motor vehicle theft share: 25.29%
- Homicide share: 2.41%

These profiles and descriptive names are preliminary and will be further examined during the formal cluster characterization stage.

## 6. Important Methodological Requirements

The following requirements must be maintained when continuing the analysis.

### Clustering

The selected clustering model uses the first ten principal components.

### Cluster Characterization

Cluster profiles must be interpreted using the original crime and land-use variables rather than PCA scores.

### Random Forest Classification

As emphasized by the instructor, Random Forest must use the original variables as input features, not the principal components.

- Input features: Original 17 crime and land-use variables
- Target variable: Final cluster labels
- Number of target classes: 5

Principal components, census tract identifiers, and cluster labels must not be included as input features.

### SHAP Analysis

SHAP will be applied to the Random Forest classifier to examine how the original crime and land-use variables contribute to cluster classification.

## 7. Important Notebook Variables

| Variable | Description |
|---|---|
| `df` | Integrated dataset |
| `X` | Original 17 selected features |
| `X_scaled` | Standardized original features |
| `scores_df` | PCA scores |
| `X_cluster` | First ten principal components |
| `cluster_results_original` | Original-variable K-means results |
| `cluster_results_pca` | PCA-based K-means results |
| `cluster_results_hierarchical_original` | Original-variable hierarchical results |
| `cluster_results_hierarchical_pca` | PCA-based hierarchical results |
| `final_k` | Selected number of clusters |
| `final_labels` | Selected cluster labels |
| `final_df` | Original features with final cluster labels |

## 8. Current Progress and Remaining Tasks

### Task 1 — Clustering

- [x] Reproduce PCA from Final Project 2
- [x] Evaluate K-means clustering
- [x] Evaluate hierarchical clustering
- [x] Compare silhouette scores
- [x] Apply the elbow method
- [x] Examine cluster size distributions
- [x] Compare preliminary cluster profiles
- [x] Select the final clustering configuration
- [ ] Produce final cluster visualizations
- [ ] Present final cluster counts and proportions in the notebook

### Task 2 — Cluster Characterization

- [ ] Generate final cluster profile visualizations
- [ ] Identify distinguishing characteristics
- [ ] Finalize descriptive cluster names
- [ ] Interpret findings in relation to the research question

### Task 3 — Classification

- [ ] Prepare original input features and cluster labels
- [ ] Perform a train-test split
- [ ] Train a Random Forest classifier
- [ ] Generate a confusion matrix
- [ ] Evaluate accuracy, precision, recall, and F1-score

### Task 4 — SHAP Analysis

- [ ] Generate global feature importance
- [ ] Generate cluster-specific SHAP beeswarm plots
- [ ] Interpret feature contributions
- [ ] Compare SHAP findings with descriptive cluster profiles

### Task 5 — Findings and Discussion

- [ ] Summarize key findings
- [ ] Address the research question
- [ ] Discuss implications for MPD Crime Analysts
- [ ] Discuss limitations and potential improvements

### Final Deliverables

- [ ] Complete and review the notebook
- [ ] Write the final project report
- [ ] Update the main repository README
- [ ] Document team member contributions
- [ ] Complete the AI usage disclosure

## 9. Current Limitations

- Overall silhouette scores are relatively low, indicating limited cluster separation.
- PCA retains approximately 82.22% of the original standardized variance.
- The smallest selected cluster contains only 15 census tracts, which may affect classification evaluation.
- Crime shares represent crime composition rather than absolute crime counts or crime rates.
- Observed relationships between crime composition and land use should not be interpreted as causal relationships.
- Classification performance will indicate how well the classifier reproduces the generated cluster labels rather than independently validating neighborhood types.

## 10. How to Continue

Open [session3.ipynb](./session3.ipynb) and run the existing cells in order.

Continue from:

**Section 2.6 — Final Cluster Visualization & Distribution**

Please preserve the existing clustering results and selected model configuration unless additional changes are discussed with the team.

The final report will be prepared after the remaining analyses are completed.