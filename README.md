# COVID-19 Global Impact Dashboard

This project explores global COVID-19 cases, deaths, and vaccination progress across 226 countries between **1 Jan 2020 and 1 Apr 2022** using the Our World in Data dataset. Instead of looking only at raw case and death totals, the dashboard focuses on population-adjusted numbers and 7-day rolling averages to make country comparisons fairer.

## Main Question
How did COVID-19 waves and fatality rates compare across countries after adjusting for population size, and did vaccination rollouts reduce death spikes during later waves?

## Tools Used
- Python (Pandas) for data cleaning and creating new metrics (`cleaning.py`)
- Power BI for building the interactive dashboard

## Data Cleaning & Assumptions
The raw dataset (`owid-covid-data.csv`) was cleaned using `cleaning.py` to generate `covid_cleaned.csv`. Full details are documented in [`assumptions.md`](assumptions.md), including:
- Kept only country-level rows (226 countries) and removed 13 aggregate rows (World, continents, income groups).
- Filled missing daily `new_cases` (4,197 rows) and `new_deaths` (22,059 rows) with `0`.
- Forward-filled cumulative totals (`total_cases`, `total_deaths`, `people_fully_vaccinated_per_hundred`) within each country, setting initial missing values to `0`.
- Calculated 7-day rolling averages (`cases_7d_avg`, `deaths_7d_avg`) with `min_periods=1` to smooth out weekend reporting drops.
- Added per-million metrics (`total_cases_per_million`, `total_deaths_per_million`) and Case Fatality Rate (`cfr_pct`).

## Key Findings
- **Population size changes country rankings:** Large-population countries top the list in raw counts, while deaths per million show much heavier per-capita impacts in several smaller and mid-sized countries.
- **Multiple wave surges:** The 7-day rolling line chart shows clear wave cycles rather than steady growth, with daily cases peaking sharply in late 2021 and early 2022.
- **Lower death spikes in later waves:** Even though late 2021 and early 2022 had much higher case counts than 2020, countries with higher vaccination coverage saw noticeably smaller death spikes compared to earlier waves.
- **Interactive country comparison:** Using the Location and Date slicers in Power BI makes it easy to isolate individual countries and compare how different regions performed during peak waves.

## Files Included
- `cleaning.py` – Python script used to clean the raw CSV and compute rolling/per-million metrics
- `covid_cleaned.rar` – Compressed cleaned country-level dataset (`covid_cleaned.csv`) loaded into Power BI
- `assumptions.md` – Notes on cleaning choices, missing data counts, and limitations
- `covid_dashboard.pbix` – Power BI report file
- `covid_dashboard.png` – Screenshot of the final dashboard
- `summary.pdf` – 1-page summary of the project and findings

