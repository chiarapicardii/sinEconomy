# SIN PROJECT: Open data analysis of public financial investments on Italian Contaminated Sites (SIN)

Datasets covered by: [Data License: CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

Codes covered by: [Code License: MIT](https://opensource.org/license/mit)

## Project Overview
It is an open-data research project developed for the **Open Access and Digital Ethics** course (A.Y. 2025/2026) within the Master's Degree in *Digital Humanities and Digital Knowledge* (DHDK) at the University of Bologna. 

The SIN PROJECT aims at analyzing public financial investments and their administrative execution in the Italian environmental remediation policies. Specifically, the study focuses on the Sites of national interest (SIN, <em>Siti di interesse nazionale</em>) to evaluate whether state resources are effectively allocated to reduce contamination in the areas posing as the highest ecological and health risk in the country.

The study integrates administrative records from **OpenCoesione** (public funding for environmental remediation) with the official **MASE / ISPRA SIN Registry** (Sites of National Interest / *Siti di Interesse Nazionale*). It evaluates spatial allocation paradoxes and administrative spending execution across Italian contaminated perimeters.


## 📂 Repository Structure

```text
├── datasets/
│   ├── source/                            # Original source files (OpenCoesione, MASE)
│   └── processed/                        # Integrated SINEconomy_merged.csv & summary CSVs
├── SINEconomy_Pipeline.knwf              # Executable KNIME workflow

├── serialization/
│   ├── DATASET_RDFConversion.py          # Python RDF serialization script
│   ├── SINEconomy_metadata_v2.ttl        # DCAT-AP_IT Metadata catalog (.ttl)
│   └── SINEconomy_data.ttl               # Triplified dataset (.ttl)
|   └── METADATA_rdfConversion.py         # Python RDF metadata serialization script

├── LICENSE                               # MIT License file for source code
└── README.md                           
