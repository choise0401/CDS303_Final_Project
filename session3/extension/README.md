# When do D.C. neighborhoods report different kinds of crime?

**Project 3 extended analysis for MPD crime analysts** · [Executed notebook](temporal_analysis.ipynb) · [Presentation baseline](../archive/pre_2026-12-16/README.md) · [Project 2 integration](../../README.md)

Commercial and institutional tracts have different land uses, yet their typical other-theft reports follow similar daily patterns. The largest contrast among the four focal profiles is the midnight share in Cluster 3. Its interpretation changes once we examine how homicide timestamps are recorded.

## Research question and motivation

How do crime composition and land-use characteristics vary across Washington, D.C. census tracts, particularly in commercial-oriented areas, and what distinct neighborhood profiles can be identified from these patterns?

The instructor asked for deeper interpretation, hypotheses grounded in the presentation literature, better variable selection, attention to time of day and clearer communication of decisions. We retain the original nine profiles and ask what was reported, where and when. These are **exploratory hypotheses developed after the presentation**. The original results informed them, so the comparisons provide descriptive evidence on the same data.

[Boessen and Hipp (2015)](https://escholarship.org/uc/item/0j64t10h) examined land use and crime across spatial scales in seven cities. Their findings motivate examining land use while recognizing that tract averages can hide block-level differences. [Gathright and Hermann (2024)](https://www.washingtonpost.com/dc-md-va/2024/05/29/dc-grocery-store-theft-security/) describe theft concerns at D.C. grocery stores. That account motivates H1. The file cannot isolate shoplifting within other theft. The three predictions below are our own.

## Data and integration

The [snapshot audit](tables/snapshot_audit.csv) compares three local extracts with Project 2. We converted UTC timestamps to America/New_York before selecting 2025 report dates. Project 2 used the supplied six-digit tract code with prefix 11001 for final assignment because released block coordinates can cross boundaries. We reused this decision and checked the [assignment audit](../../session2/crime_assignment_audit.csv) by case number and tract, including multiplicities. File order and OBJECTID can change across exports.

| Local file | Rows | Valid GEOID | Tracts with changed offense counts |
|---|---:|---:|---:|
| Crime_Incidents_in_2025.csv | 24,151 | 24,145 | 0 |
| Crime_Incidents_in_2025 (1).csv | 24,154 | 24,148 | 5 |
| Crime_Incidents_-_2025.csv | 24,156 | 24,150 | 7 |

Only the first file matched both the case–tract audit and all 1,854 tract–offense counts. The other files differ by seven and nine absolute cell counts. Combining extracts would mix reporting snapshots. Dropping affected tracts would change the baseline sample. Rebuilding all projects on a later extract would answer a different comparison. We used the matching file throughout. Project 2 did not archive a raw checksum, so agreement cannot establish byte identity with its original file.

- All 24,151 rows have valid 2025 local report dates, case numbers, offenses and shifts. No exact duplicate rows or repeated OBJECTIDs appeared. Three homicide case numbers each occur twice with distinct IDs. We kept all six rows under the baseline record definition.
- Six rows lack tract codes. Every nonmissing code matched. The aggregate join preserved **24,145 reports across 206 unique GEOIDs**. [Shift counts](tables/shift_counts.csv) sum to the [original counts](../../session2/tract_crime_counts.csv) before and after the one-to-one tract join. No raw incident file is duplicated here.
- Every SHIFT label agrees with local REPORT_DAT at minute precision. Observed DAY runs from 07:01 through 15:00, EVENING from 15:01 through 23:00 and MIDNIGHT from 23:01 through 07:00. These empirical boundaries describe this extract. Binning START_DATE instead disagrees on 9,468 rows. END_DATE is missing on 1,695 rows and one interval runs backward. We analyze **reporting shifts**. Weekend means Saturday or Sunday by local report date.

## Additional Analysis (+α) — Feature engineering

[Tract features](tables/tract_features.csv) use percentages of all tract reports except where a conditional denominator is stated. Violent combines homicide, robbery, sex abuse and assault with a dangerous weapon. Property combines arson, burglary, motor vehicle theft, theft from auto and other theft. These are analytical groupings of the nine source categories.

Normalized Shannon entropy divides the negative sum of each proportion times its natural logarithm by the logarithm of the number of categories. Zero contributes zero. The notebook rejects missing inputs or zero totals. A single dominant category with all others absent scores zero and an even split scores one. Crime uses nine categories including four arson reports, land uses nine named categories rescaled over resolved area, and time uses three shifts. Baseline land shares keep mapped area as denominator. Arson remains in all-report denominators even though its sparse column is absent from A and B.

[Correlations](tables/correlations.csv) help check redundancy. Violent and property sum to 100%, so including both doubles the weight of one contrast. Likewise, shift shares sum to 100%. We keep all three symmetrically in B, select two in C and reserve weekend and temporal entropy for profiling. The latter summarizes evenness but loses the identity of the busiest shift.

## Evidence for the three hypotheses

![Commercial share and diversity comparisons for 206 tracts](figures/associations.png)

**H1 — More commercial land accompanies a larger other-theft share.** Retail activity could make theft reports a larger part of the local mix. Across 206 equally weighted tracts, Spearman ρ = **0.524** and Pearson r = 0.460. Restricting to 169 tracts with at least 50 reports gives ρ = 0.564. The positive association supports H1 descriptively. A larger fraction could also reflect fewer reports of other offenses. Commercial acreage does not measure customer traffic.

**H2 — More diverse land use accompanies a more diverse offense mix.** Mixed activities might create a wider range of reported events. The [association checks](tables/associations.csv) show little evidence for this prediction. Spearman ρ = **−0.020** and Pearson r = −0.020. Excluding arson and renormalizing over eight categories gives ρ = −0.020. The 50-report restriction yields −0.059. These checks address small denominators and category choice, while leaving possible nonlinear or local relationships open.

![Distributions of crime and land-use entropy in all nine groups](figures/diversity.png)

C2 has higher land diversity than residential C1 but substantially lower crime diversity. C2 and C4 both concentrate on one large offense category despite distinct land profiles. Entropy alone cannot tell which category dominates.

**H3 — Commercial C2 and institutional C4 may differ in other-theft reporting shifts.** Different operating schedules could produce different patterns. Other theft represents 63.38% and 56.62% of their average tract reports, respectively. The next comparison uses only other theft within each tract.

![Other theft in commercial and institutional groups by two weighting schemes](figures/other_theft.png)

| Other-theft comparison | Day | Evening | Midnight |
|---|---:|---:|---:|
| C2, mean of 44 tracts | 42.72% | 46.32% | 10.96% |
| C4, mean of 15 tracts | 44.59% | 45.15% | 10.26% |
| C2, pooled 4,559 reports | 42.79% | 46.11% | 11.10% |
| C4, pooled 1,288 reports | 41.38% | 50.54% | 8.07% |

**Weak evidence for H3 at tract level.** All three mean gaps are below two percentage points. With at least 20 other-theft reports per tract, the evening comparison reverses to 45.93% across 41 C2 tracts versus 46.81% across 12 C4 tracts. Pooling gives high-volume tracts more influence and puts C4 ahead by 4.43 points. This distinction matters when describing a typical tract versus workload. Similar means do not establish statistical equivalence. We lack opening hours and reporting delay information for individual venues.

## What the baseline profiles missed

![Extended Ward profiles with means and standardized colors](figures/profiles.png)

| Baseline group | Tracts | Violent | Midnight, all reports | Crime diversity | Land diversity |
|---|---:|---:|---:|---:|---:|
| C1 Residential and Mixed Theft | 91 | 10.66% | 15.67% | 0.622 | 0.403 |
| C2 Commercial-Oriented and Other Theft | 44 | 6.70% | 15.21% | 0.474 | 0.574 |
| C3 Vacant Land and Violent Crime Composition | 27 | 24.61% | 24.57% | 0.768 | 0.524 |
| C4 Institutional Land and Other Theft | 15 | 8.00% | 13.04% | 0.488 | 0.553 |

![All-report tract averages alongside pooled shift shares by offense](figures/shifts.png)

C3 has the highest mean midnight share of all nine groups and the most even shift distribution (entropy 0.971). Midnight remains its smallest shift. Across the city, the 2,486 [violent reports](tables/timing.csv) divide into 17.98% day, 42.00% evening and 40.02% midnight. The equivalent pooled midnight share for all reports is 17.15%. In the timing table, cluster 0 means all tracts. Blank percentages indicate that no tract met the denominator threshold. Conditional means exclude one tract without other theft and ten without violent reports.

**The homicide timestamp check changes the interpretation.** All 127 [homicide records](tables/offense_shifts.csv) have local report times of exactly 00:00. A recording convention could contribute to this pattern. Holding labels fixed and excluding homicide gives two different conclusions.

- Within violent reports, the C3 versus C2 midnight gap shrinks from 45.36% versus 41.48% to 39.12% versus 39.03%. The apparent contrast is sensitive to one category.
- Across all remaining reports, C3 still averages 22.54% midnight versus 14.88% in C2. Even within property reports, C3 averages 17.61% versus 13.48%. Offense mix alone offers an incomplete explanation of the overall gap.

## Baseline versus extended models

Following Demo 06, standardize each feature, fit PCA with seed 2000 and explicitly transform scores. Keep the smallest PC set reaching 80%. Following Demo 07, compare Euclidean Ward and K-means (seed 2025) at K = 2–13 on standardized variables and retained PCs. Ward merges groups to limit increases in within-group variation. K-means provides a centroid comparison. We hold Ward K = 9 fixed to assess the original named groups at the same resolution.

![PCA cumulative variance and silhouette curves for retained scores](figures/models.png)

| Ward K = 9 | Inputs | PCs | Variance | Own PC silhouette | Common silhouette | ARI vs A |
|---|---:|---:|---:|---:|---:|---:|
| A Original shares | 17 | 10 | 82.22% | 0.1785 | 0.1430 | 1.0000 |
| B Original plus three shifts | 20 | 11 | 82.51% | 0.1365 | 0.0976 | 0.4369 |
| C Focused alternative | 8 | 4 | 81.40% | 0.2152 | 0.0232 | 0.1963 |

**Additional Analysis (+α)** compares memberships with adjusted Rand index and scores all partitions on the same 17 standardized features. ARI measures chance-adjusted agreement regardless of label numbering. Common-space comparisons favor the baseline dimensions. The scores offer complementary evidence and cannot determine usefulness alone.

C retains violent share, other theft, crime and land diversity, commercial and institutional shares, day and midnight. It preserves focal contrasts at the cost of explicit residential, vacant and other categories. Evening is recoverable by subtraction. The best retained-PC Ward scores occur at K = 9 for A, 12 for B and 2 for C. C's two-way split (0.295) cannot describe the nine distinct baseline profiles. B combines 36 C2 and nine C4 tracts in one group. B preserves the rare C6, C8 and C9 memberships as groups 8, 6 and 9 respectively. C disperses their four tracts into larger groups. Small groups remain case descriptions.

**Keep A as the primary model.** Timing adds useful distinctions within existing profiles. Neither alternative clearly improves recovery of the detailed land and offense patterns. The [baseline forest and SHAP results](../archive/pre_2026-12-16/README.md#shap-explanations) remain unchanged. The six-class forest achieved 85.25% accuracy and 74.55% balanced accuracy. Residential land, other theft and commercial land led globally. Institutional land distinguished C4, and assault and homicide helped identify C3. SHAP explains predictions of labels derived from the same features. Classifier agreement cannot independently validate the clusters. We did not retrain it.

Inspect [PCA results](tables/pca.csv), [144 comparisons](tables/scores.csv), [sizes and percentages](tables/sizes.csv), [Ward assignments](tables/ward_labels.csv) and [original-variable means](tables/ward_profiles.csv). Group numbers are specific to each model.

## Practical implications and limitations

MPD analysts could compare high-volume institutional tracts with the rest of C4, check midnight defaults and reporting lags by offense, and examine whether C3's property pattern persists across years. Venue subtype, opening hours, foot traffic and more precise occurrence intervals would help assess competing explanations. These shares do not estimate risk, rates, causation or staffing needs. Small counts, geographic aggregation, incomplete mapped land coverage, differing source dates, spatial dependence and weak separation limit generalization. The same tracts informed both the hypotheses and their assessment.

## Reproduction and assignment coverage

1. Start in `session3/extension/` with Python 3.13. Use a separate environment from the baseline. Install the tested dependencies with `python -m pip install numpy==2.4.1 pandas==2.3.3 scipy==1.17.0 scikit-learn==1.8.0 matplotlib==3.10.8 ipykernel==7.4.0 nbclient==0.11.0 nbformat==5.11.1`.
2. Open the notebook in that environment and choose Restart Kernel and Run All. Keep the repository layout and saved shift counts and snapshot audit. The default run reads those two files and Project 2 outputs. It validates every offense count, then regenerates all downstream tables and figures.
3. For raw verification, set `CRIME_DIR` before launching the kernel to the directory containing the matching first CSV above. The notebook checks its SHA-256 and refuses a changed snapshot. For a full three-file audit include the second and third files there, or set `CRIME_ALT` to the third file's full path. Only a complete comparison replaces the archived audit. Live exports may differ. A fresh download cannot guarantee reproduction of the historical audit.
4. Check 206 tracts, 24,145 matched records, 17/20/8 inputs and 10/11/4 retained PCs. Raw and aggregate runs produced identical CSV and PNG checksums.

The [baseline report](../archive/pre_2026-12-16/README.md) covers the assignment's nine named profiles, classification, confusion matrix and six fitted-class SHAP plots. This supplement extends clustering evaluation, interpretation and implications. The [project index](../../README.md) links all three stages. Repository publication, team participation and instructor access require separate verification.

## References and disclosure

- Boessen, A., & Hipp, J. R. (2015). [Close-ups and the scale of ecology: Land uses and the geography of social context and crime](https://escholarship.org/uc/item/0j64t10h). *Criminology, 53*(3), 399–426. DOI 10.1111/1745-9125.12074.
- Gathright, J., & Hermann, P. (2024, May 29). [Grocers in D.C. deploy bag bans, receipt scanners in shoplifting battle](https://www.washingtonpost.com/dc-md-va/2024/05/29/dc-grocery-store-theft-security/). *The Washington Post*.
- [Project data sources](../archive/pre_2026-12-16/README.md#sources) and [DC Crime Cards reporting-date guidance](https://octo.dc.gov/service/dc-crime-cards). Shift boundaries were checked directly against the extract.
- CDS303 Demos 04, 06 and 07, Week 11 dimensionality reduction, Week 13 clustering lectures and Final Project 3 instructions.
- **Generative AI disclosure.** OpenAI Codex assisted with source review, code generation, execution, data checks, visualizations, interpretation and writing for this post-presentation extension. The original analyses were preserved.
