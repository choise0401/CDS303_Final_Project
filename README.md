# Session 3: Crime and Land Use in Washington, D.C.

**Research question.** How do crime composition and land use vary across Washington, D.C. census tracts, particularly in areas with relatively more commercial land, and what neighborhood profiles can we identify?

We looked at **206 census tracts** using eight reported crime shares and nine land-use shares from Session 2. The goal was to give Metropolitan Police Department (MPD) analysts a way to compare the mix of reported offenses across different types of areas.

- [Session 3 notebook](./session3_rf_shap_EN.ipynb)
- [Session 2 tract-level dataset](../session2/tract_combined_unscaled.csv)

## How we grouped the tracts

We standardized the 17 variables and kept the first **10 principal components**, which explain **82.22%** of the variance. We compared K-means and Ward clustering with 2–13 groups. We used **K-means with three groups** for the main analysis because its profiles were easy to describe and the smallest group still had 35 tracts. Its silhouette score was **0.1689**, suggesting overlap between groups. We kept the nine-group Ward result for comparison, including two groups with only one tract each.

| Cluster | Tracts | Main characteristics |
| --- | ---: | --- |
| 1. Residential and vehicle-related theft | 111 | 63.39% residential land and 28.07% theft from vehicles |
| 2. Relatively commercial and more other theft | 60 | 20.22% commercial land and 65.64% other theft |
| 3. More vacant land and a higher share of some violent offenses | 35 | 28.93% vacant land and 12.22% assault with a dangerous weapon |

The percentages are averages of tract-level shares. In Cluster 2, the average commercial land share was **20.22%** compared with **9.29%** across all tracts. The average other-theft share was **65.64%** compared with **44.07%** overall.

## Random Forest and SHAP

We fit a Random Forest with 100 trees to see how well the original 17 variables could reproduce the K-means labels. The forest matched **54 of 62** test labels (**87.1% accuracy**, **85.4% balanced accuracy**). On that split, the test labels came from clustering all 206 tracts. When we split the tracts first and fitted the scaler, PCA, and K-means using only the training data, balanced accuracy ranged from **67.7% to 88.8%** across five splits. Both checks measure agreement with K-means assignments.

For Cluster 2, **other theft** had the highest mean absolute SHAP value. It stayed first when we changed the SHAP background sample and the forest seed. The next two positions varied among residential land, commercial land, and motor vehicle theft.

## How much does the commercial pattern depend on the grouping?

In the main analysis, Cluster 2 had an other-theft share **30.43 percentage points** higher than the remaining tracts. That gap stayed between **30.74 and 33.32 points** when we excluded tracts with few incidents, low mapped land coverage, or either condition. It was **16.77 points** when we compared the top quarter of tracts by commercial land share with the rest, and **0.76 points** when we formed clusters using land use alone. Other theft helped define the main clusters, so the size of the gap depends on how we group the tracts.

## Limits and next steps

The data describe the **composition of reported crime in 2025**. A higher share of other theft tells us more about the mix of offenses, while comparisons of incident volume or risk need counts and a relevant measure of exposure. Comparable crime and land-use data from other years would help check whether the pattern repeats. Foot traffic or visitor counts would help put commercial areas in context, and information on unmapped land would help explain differences in coverage.
