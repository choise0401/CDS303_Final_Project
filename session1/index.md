# Reported Crime and Land Use Across Washington, D.C. Census Tracts

**CDS 303 · Scientific Data Mining · Final Project**  
**Team members:** Seungeun Choi and Junhwa Hong

## Research question

> How do crime composition and land use vary across Washington, D.C. census tracts, particularly in areas with relatively more commercial land, and what neighborhood profiles can we identify?

Our intended audience is crime analysts at the Metropolitan Police Department (MPD). The profiles suggest tracts and offense types for follow-up comparisons. For example, analysts could compare incident counts, locations, and times in tracts with similar offense mixes but different land uses.

## Data

| Source | How we used it |
|---|---|
| [Crime Incidents in 2025](https://opendata.dc.gov/datasets/DCGIS::crime-incidents-in-2025) | Calculated the percentage of each tract's reported crime records by offense type |
| [DCGIS Existing Land Use](https://opendata.dc.gov/datasets/DCGIS::existing-land-use) | Calculated land-use percentages using the mapped area of each tract |
| [2025 Census TIGER/Line tracts](https://www2.census.gov/geo/tiger/TIGER2025/TRACT/tl_2025_11_tract.zip) | Supplied boundaries and tract identifiers for combining the two datasets |

Session 1 initially considered property assessments and a crime-only clustering design. In Session 2, we switched to mapped land use and joined the two tract-level summaries by GEOID. The final dataset contains **206 tracts**, with **eight crime shares and nine land-use shares**. Crime shares depend on the number of records in each tract, and land-use shares describe the mapped portion of each tract.

## Analysis

| Stage | Method |
|---|---|
| Dimensionality reduction | Standardized the 17 variables and kept 10 principal components, which explain 82.22% of standardized variance |
| Clustering | Used Ward hierarchical clustering on the 10 components and described all nine groups. K-means and Ward on the standardized original variables served as comparisons |
| Classification and explanation | Used Random Forest to reproduce the existing Ward labels from the 17 original tract variables and SHAP to explain its predictions |
| Follow-up comparisons | Checked the pattern in tracts selected using only land use, including the highest quarter by commercial land share |

Three of the Ward groups contain one or two tracts each. We describe their four tracts as individual cases. The Random Forest and SHAP results cover the other six groups, with 202 tracts in total. Classifier performance measures agreement with the existing labels.

## Project sessions

| Session | What it covers |
|---|---|
| [Session 1 · Paper Summary and Research Design](session1.md) | Explainable clustering framework, study design, and preliminary feasibility checks |
| [Session 2 · Data Integration and PCA](../session2/README.md) | Final variables and denominators, preprocessing checks, and component selection |
| [Session 3 · Ward, Random Forest, and SHAP](../session3_ward_rf_shap_revision.ipynb) | Nine tract profiles, classification and explanations for six groups, and checks on the commercial profile |
