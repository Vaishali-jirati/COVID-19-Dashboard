# Assumptions

 Source: Our World in Data COVID-19 dataset, 1 Jan 2020 to 1 Apr 2022.
- Only country rows are kept (rows with a continent). World, continents and income groups
  (13 aggregate rows) were removed. Result: 226 countries.
- Missing daily new_cases (4,197 rows) and new_deaths (22,059 rows) were set to 0, and negative
  values would be set to 0 (there were none). This may understate days with no report.
- Cumulative totals (cases, deaths, vaccinations) were forward-filled within each country; values
  still missing at the start were set to 0.
- Per-million columns and people_fully_vaccinated_per_hundred were calculated from counts and
  population where they were missing.
- Case fatality rate (%) = total deaths / total cases x 100, set to 0 when there are no cases. It uses
  confirmed cases only, so it is not the true death rate.
- 7-day averages use a rolling window of up to 7 days (min_periods=1).
- 7 countries have no vaccination data at all; they show 0% in this file instead of missing.
- Reported deaths and cases differ between countries because of different testing and reporting.