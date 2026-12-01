# Empirical Analysis of Development Issues in Multi-Agent AI Systems (`Mas-experiment`)

An empirical repository mining and issue-classification pipeline designed to study recurring software engineering challenges, failure modes, and keyword trends across open-source Multi-Agent System (MAS) repositories.

## Research Motivation
As LLM-based Multi-Agent Systems rapidly grow in adoption, developers encounter distinct engineering bottlenecks—ranging from inter-agent coordination deadlocks and state drift to tool-calling failures and prompt-parsing errors. Inspired by recent empirical studies on Multi-Agent AI Systems, this project automates the collection, keyword-share tracking, and structured review of real-world GitHub issues to categorize failure patterns.

## Pipeline & Architecture
```text
[GitHub Issue Mining (experiment.py)]
              │
              ├──► Raw Issue Logs (issues.csv / issues_all_dates.csv) [gitignored]
              │
              ▼
[Keyword Share Aggregation] ──► keyword_share.csv & keyword_share_all_dates.csv
              │
              ▼
[Issue Categorization & Audit (review.py)] ──► Structured Taxonomy (review.csv)
```

## Repository Structure
```text
├── experiment.py               # Automated data collection and keyword frequency extraction script
├── review.py                   # Issue filtering, categorization, and validation pipeline
├── keyword_share.csv           # Aggregated keyword distribution across sampled MAS issues
├── keyword_share_all_dates.csv # Temporal keyword-share trends across full collection window
├── review.csv                  # Curated and labeled issue subset for qualitative failure analysis
├── .gitignore                  # Excludes raw scraped dumps (issues*.csv), .env secrets, and venv/
└── README.md                   # Project documentation
```

## Methodology
1. **Data Collection (`experiment.py`):** Queries and extracts issue metadata across target multi-agent repositories, computing relative keyword shares across failure categories (`keyword_share.csv` and `keyword_share_all_dates.csv`).
2. **Qualitative & Automated Review (`review.py`):** Processes extracted records into `review.csv` to audit root causes, reproducibility, and issue resolution patterns.
3. **Data Hygiene:** Raw scraped datasets (`issues.csv`, `issues_all_dates.csv`) and API credentials (`.env`) are excluded via `.gitignore` to keep the repository lightweight and compliant.

## Setup & Reproduction
```bash
git clone https://github.com
cd Mas-experiment

# Create and activate virtual environment
python3 -m venv venv
source venv/bin/activate

# Configure API tokens in .env before running data collection
# Run experiment and review pipelines
python experiment.py
python review.py
```

## Tech Stack
* **Language:** Python 3
* **Data Processing:** CSV / Pandas data pipelines, REST API mining
