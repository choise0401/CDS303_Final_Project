# Data and notebook reproduction

The public repository contains the aggregate inputs required for all three runnable notebook companions. No authentication or live data download is needed for their default modes. Keep the repository layout when running them.

| Notebook | Default inputs | Scope |
|---|---|---|
| [Project 1 exploration supplement](session1/CDS303_Project1_Exploration_Reproduction.ipynb) | Project 2 tract–offense counts and the archived 2025 shift cube | Retrospective exploration companion; not the missing original Project 1 notebook |
| [Project 2 integration/PCA](session2/CDS303_Project2.ipynb) | `session2/tract_combined_unscaled.csv` | Restored supplied workflow; default archived-table/PCA mode |
| [Project 3 current analysis](session3/professor_feedback/session3_revised.ipynb) | `session3/professor_feedback/data/` and `sample_size/data/` | Full clustering, hypothesis checks, sample-size experiments, nine-label RF and SHAP |

## Environment

Use Python 3.12 and install the pinned packages in [Project 3 requirements](session3/professor_feedback/requirements.txt). Project 2 also needs `seaborn==0.13.2`. A Jupyter interface can run each notebook from its own directory. The sequential runner can also execute them from the repository root:

```bash
python -m pip install -r session3/professor_feedback/requirements.txt
python -m pip install seaborn==0.13.2
python session3/professor_feedback/execute_notebook.py session1/CDS303_Project1_Exploration_Reproduction.ipynb
python session3/professor_feedback/execute_notebook.py session2/CDS303_Project2.ipynb
python session3/professor_feedback/execute_notebook.py session3/professor_feedback/session3_revised.ipynb
```

Restart the kernel before running a different notebook. All three default modes were executed independently with saved outputs. Project 2 default mode does not rerun its optional raw geometry path.

## Source data and historical snapshots

- [DCGIS Crime Incidents in 2025](https://opendata.dc.gov/datasets/DCGIS::crime-incidents-in-2025): report-year baseline. The archived local CSV has 24,151 rows, six missing tract codes and 24,145 mapped report rows. Use the supplied tract codes consistently with Project 2; released block coordinates are not precise venue locations.
- Earlier-year incident records are from the same DCGIS annual crime collection, using the 2023 and 2024 files. The exact file names, byte lengths and SHA-256 hashes are recorded in [annual source provenance](session3/professor_feedback/sample_size/data/source_manifest.json). The provided [annual tract–offense counts](session3/professor_feedback/sample_size/data/annual_tract_offense_counts.csv) are sufficient to rerun all multi-year experiments.
- [DCGIS Existing Land Use](https://opendata.dc.gov/datasets/DCGIS::existing-land-use) and [official metadata](https://www.arcgis.com/sharing/rest/content/items/4dbc33ec9ee44e2092f23ea072501533/info/metadata/metadata.xml?format=default&output=html): use-code mapping and parcel-derived land composition. The metadata describes an August 2026 lot extract with an August 2025 code lookup; the fixed snapshot is not historical parcel reconstruction for each crime year.
- [2025 Census TIGER/Line tracts](https://www2.census.gov/geo/tiger/TIGER2025/TRACT/), file `tl_2025_11_tract.zip`: tract boundaries.
- [OCTO Crime Cards guidance](https://octo.dc.gov/service/dc-crime-cards): statistics use report dates. The shift/time anomalies in this analysis were additionally checked in the archived source.

Live exports can change. A fresh download is not guaranteed to reproduce the archived row counts or bytes. The default workflows therefore use the exact provided aggregates. The three-export [snapshot audit](session3/professor_feedback/data/snapshot_audit.csv) is preserved; the independently rerun [local baseline audit](session3/professor_feedback/tables/raw_snapshot_recheck.csv) is kept separate. These two known baseline raw byte hashes reproduce identical case–tract multiplicities and shift/weekend counts:

```text
0532b816260207e849ba23a52630ce83bc22dc99852e93cf0f31e9bc2a8b7f89
93f4659820d18c941e3b08734660725ca49e245c980ea00d21b52d6dc61a83a7
```

## Optional raw reconstruction

The restored Project 2 notebook contains the preserved integration code behind `RUN_RAW_PREPROCESSING`. That path additionally requires GeoPandas/Shapely and the original local inputs:

```text
session2/raw_data/Crime_Incidents_in_2025.csv
session2/raw_data/Existing_Land_Use/  (one .shp plus its companion files)
session2/raw_data/tl_2025_11_tract.zip
```

Set `CRIME_CSV` to override the crime path. Use the matching archived 24,151-row crime snapshot and original land geometry. Raw outputs are written to a new timestamped export directory and compared with the archived tract table before use. This revision executed CSV/PCA mode, not the optional polygon reconstruction. The archived C4 subtype allocation is checked for area conservation in Project 3; full polygon regeneration separately requires GDAL and the same source ZIPs.

For Project 3's optional raw audit, set `CRIME_DIR` or use `audit_raw_sources.py --crime-dir /path/to/files`. Unknown baseline bytes or changed case/tract totals are rejected. No raw files are silently substituted for the frozen analytical inputs.

## Historical notebook availability

The original Project 1 exploratory notebook was not located in the repository or inspected saved submission ZIP. Its new companion is explicitly retrospective and uses the final consistent 2025 aggregates; it is not represented as the historical original. Project 2's notebook is restored from the supplied integration/PCA code and verified merged workflow. These qualifications are retained so readers can distinguish historical evidence from restored reproducible deliverables.
