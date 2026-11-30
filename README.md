# SIN PROJECT: Open data analysis of public financial investments on Italian Contaminated Sites (SIN)

Datasets covered by: [Data License: CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

Codes covered by: [Code License: MIT](https://opensource.org/license/mit)

## Project Overview
It is an open-data research project developed for the **Open Access and Digital Ethics** course (A.Y. 2025/2026) within the Master's Degree in *Digital Humanities and Digital Knowledge* (DHDK) at the University of Bologna. 

The SIN PROJECT aims at analyzing public financial investments and their administrative execution in the Italian environmental remediation policies. Specifically, the study focuses on the Sites of national interest (SIN, <em>Siti di interesse nazionale</em>) to evaluate whether state resources are effectively allocated to reduce contamination in the areas posing as the highest ecological and health risk in the country.

The study integrates administrative records from **OpenCoesione** (public funding for environmental remediation) with the official **MASE / ISPRA SIN Registry** (Sites of National Interest / *Siti di Interesse Nazionale*). It evaluates spatial allocation paradoxes and administrative spending execution across Italian contaminated perimeters.


## Repository Structure

```text
├── datasets/
│   ├── source/                                 # Original source files (OpenCoesione, MASE)
│   ├── SINEconomy_merged.csv                   # Main integrated dataset
│   ├── SIN_by_region.csv                       # Regional summary (INSIDE_SIN vs OUTSIDE_SIN)
│   ├── SIN_extension.csv                       # SIN surface extension (land & marine hectares)
│   ├── SIN_moneyGiven_and_Spent.csv            # Allocated funds vs actual expenses by SIN status
│   ├── economy_by_region.csv                   # Total public funds & projects by region
│   ├── openCoesione_cleaned.csv                # Cleaned & normalized OpenCoesione dataset
│   ├── sin_comuni_added.csv                    # MASE SIN registry enriched with municipalities
│   └── sin_status_summary.csv                  # Macro-category summary (INSIDE_SIN vs OUTSIDE_SIN)
├── serialization/
│   ├── DATASET_RDFConversion.py                # Python RDF dataset serialization script
│   ├── METADATA_rdfConversion.py               # Python RDF metadata serialization script
│   ├── SINEconomy_data.ttl                     # Triplified dataset (.ttl)
│   └── METADATA_SINEconomy_serialized.ttl      # DCAT-AP_IT Metadata catalog (.ttl)
├── SINProject.knwf                             # Executable KNIME workflow
├── index.html                                  # One-page project documentation & D3.js visualizations
├── LICENSE                                     # MIT License file for source code
└── README.md                                   # Project overview and repository documentation
