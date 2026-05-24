# BRFSS SQL Analysis: Preventive Care Disparities Across Race, Income, and Geography

## Project Overview
This project uses SQL to analyze health disparities in preventive care utilization across the United States using the CDC Behavioral Risk Factor Surveillance System (BRFSS) 2023 dataset — a nationally representative survey of over 433,000 adult respondents. The analysis examines whether race/ethnicity, income level, and geographic location are associated with disparities in routine medical checkup rates, with findings directly relevant to community health needs assessment (CHNA) and health equity planning.

---

## Objectives
- Identify disparities in preventive care utilization across racial and ethnic subgroups
- Examine the relationship between income level and routine checkup rates
- Visualize state-level variation in preventive care access across the U.S.
- Produce clean, reproducible analytical outputs suitable for public health program planning

---

## Tools & Technologies
- **SQL (SQLite)** — querying, aggregation, and cohort analysis
- **Python (pandas, pyreadstat)** — data conversion, ETL pipeline, and CSV export
- **DB Browser for SQLite** — database management and query execution
- **Tableau Public** — interactive dashboard visualization (link below)

---

## Dataset
- **Source:** CDC Behavioral Risk Factor Surveillance System (BRFSS) 2023
- **Link:** https://www.cdc.gov/brfss/annual_data/annual_data.htm
- **Format:** XPT (SAS Transport Format), converted to CSV via Python
- **Size:** 433,323 respondent records
- **Key Variables:**
  - `CHECKUP1` — Time since last routine medical checkup
  - `_RACEGR3` — Race/ethnicity group
  - `INCOME3` — Annual household income level
  - `_STATE` — State FIPS code

---

## Project Structure
```
BRFSS-SQL-Analysis/
├── convert.py            # Python script to convert XPT to CSV
├── brfss_analysis.py     # Python script to run queries and export CSV results
├── brfss_analysis.sql    # Raw SQL queries
├── race_checkup.csv      # Results: screening rates by race/ethnicity
├── income_checkup.csv    # Results: screening rates by income level
├── state_checkup.csv     # Results: screening rates by state
└── README.md
```

---

## How to Run This Project

### Prerequisites
- Python 3.11+
- pip packages: `pandas`, `pyreadstat`
- DB Browser for SQLite (https://sqlitebrowser.org)

### Step 1 — Install dependencies
```bash
pip3 install --only-binary=all pandas
pip3 install pyreadstat
```

### Step 2 — Download the BRFSS 2023 XPT file
Download from: https://www.cdc.gov/brfss/annual_data/annual_data.htm
Save as `LLCP2023.XPT` in your Downloads folder.

### Step 3 — Convert XPT to CSV
```bash
python3 convert.py
```

### Step 4 — Load CSV into DB Browser for SQLite
1. Open DB Browser for SQLite
2. Create a new database called `brfss.db`
3. Import `brfss_2023.csv` as a table named `brfss`

### Step 5 — Run the analysis
```bash
python3 brfss_analysis.py
```
This will generate three CSV files:
- `race_checkup.csv`
- `income_checkup.csv`
- `state_checkup.csv`

---

## Key Findings

### Preventive Care by Race/Ethnicity
Analysis of 7 racial/ethnic subgroups revealed notable disparities in routine checkup rates, with some groups showing significantly lower preventive care utilization — consistent with broader health equity research on structural barriers to care access.

### Preventive Care by Income Level
Results across 13 income brackets demonstrate a clear income gradient in preventive care utilization. Lower income respondents consistently showed lower checkup rates, highlighting the role of socioeconomic status as a key social determinant of health (SDOH).

### Preventive Care by State
State-level analysis across all 50 states, Washington D.C., and U.S. territories revealed significant geographic variation in checkup rates, identifying high-risk states that may benefit from targeted public health interventions and Medicaid program outreach.

---

## Relevance to Public Health Practice
This analysis mirrors core workflows in government health program analytics, including:
- Community Health Needs Assessment (CHNA)
- Medicaid/CHIP program evaluation
- Health equity and SDOH analysis
- Public health surveillance and disease monitoring

---

## Author
**Bray-Yon Moss**
M.S. Public Health, Health Informatics — Augusta University (2026)
📧 braytmoss19@gmail.com
🔗 github.com/braytmoss19-tech
