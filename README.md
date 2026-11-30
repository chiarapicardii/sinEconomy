# SIN PROJECT: Open data analysis of public financial investments on Italian Contaminated Sites (SIN)

![Data License: CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)]
![Code License: MIT](https://opensource.org/license/mit)])

## Project Overview
The SIN PROJECT is an open-data research aimed at analyzing public financial investments and their administrative execution in the Italian environmental remediation policies. Specifically, the study focuses on the Sites of national interest (SIN, Siti di interesse nazionale) to evaluate whether state resources are effectively allocated to reduce contamination in the areas posing as the highest ecological and health risk in the country.
**SINEconomy** is an open-data research project developed for the **Open Access and Digital Ethics** course (A.Y. 2025/2026) within the Master's Degree in *Digital Humanities and Digital Knowledge* (DHDK) at the University of Bologna, under the supervision of **Prof. Monica Palmirani**.

The study integrates administrative records from **OpenCoesione** (public funding for environmental remediation) with the official **MASE / ISPRA SIN Registry** (Sites of National Interest / *Siti di Interesse Nazionale*). It evaluates spatial allocation paradoxes and administrative spending execution across Italian contaminated perimeters.

---

## 🎯 Key Empirical Findings
* **Spatial Allocation Paradox:** Financial allocations do not strictly follow physical contamination size. For instance, **Sardinia** represents over 50% of the total national SIN surface area but receives significantly fewer funded projects compared to Campania and Puglia.
* **Administrative Execution Gap:** Priority national sites (`INSIDE_SIN`) suffer from severe bureaucratic stagnation, achieving a spending execution rate of only **49.1%**, compared to **72.9%** in ordinary local remediation works (`OUTSIDE_SIN`).

---

## 🛠️ Methodology & Technical Architecture

### 1. Data Engineering (KNIME Analytics Platform)
- Ingestion, cleaning, and normalization of raw CSV records.
- Temporal validation rule: `STARTING_YEAR >= Year_of_institution` to eliminate retroactive classification bias.
- Aggregation into integrated datasets (`SINEconomy_merged.csv`, `sin_status_summary.csv`).

### 2. Semantic Data Modeling (5-Star LOD)
- **DCAT-AP_IT Metadata Standard:** Modeling of `Catalog`, `Dataset`, and `Distribution` entities in RDF Turtle (`.ttl`).
- **Data Provenance:** Tracked via `PROV-O` (`prov:wasDerivedFrom`).
- **Ontologies & Vocabularies:** `CLV` (Core Location Vocabulary Italia), `PROJECT-AP_IT`, `Schema.org`, `DCT`, `FOAF`.
- **Knowledge Graph Linking:** Regional entities linked to **Wikidata** URIs; `INSIDE_SIN` records semantically enriched with Wikidata concept [`wd:Q5164914`](https://www.wikidata.org/wiki/Q5164914) (*contaminated land*).

---

## 📂 Repository Structure

```text
├── data/
│   ├── raw/                      # Original source files (OpenCoesione, MASE)
│   └── processed/                # Integrated SINEconomy_merged.csv & summary CSVs
├── knime/
│   └── SINEconomy_Pipeline.knwf  # Executable KNIME workflow
├── rdf/
│   ├── serialize_rdf.py          # Python RDF serialization script
│   ├── SINEconomy_metadata_v2.ttl# DCAT-AP_IT Metadata catalog (.ttl)
│   └── SINEconomy_data.ttl      # Triplified dataset (.ttl)
├── docs/                         # Final project report & documentation
├── LICENSE                       # MIT License file for source code
└── README.md                     # Project overview
