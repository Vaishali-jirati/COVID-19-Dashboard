import pandas as pd

# Load dataset
df = pd.read_csv("owid-covid-data.csv")

# Keep country-level rows only (exclude aggregate world/continent rows)
df = df[df["continent"].notna()].copy()

# Parse date column and sort by country + date
df["date"] = pd.to_datetime(df["date"], errors="coerce")
df = df.dropna(subset=["date", "location"])
df = df.sort_values(["location", "date"]).reset_index(drop=True)

# Select relevant columns for waves, mortality, and vaccination rollout
cols = [
    "iso_code",
    "continent",
    "location",
    "date",
    "population",
    "total_cases",
    "new_cases",
    "new_cases_smoothed",
    "total_deaths",
    "new_deaths",
    "new_deaths_smoothed",
    "total_cases_per_million",
    "new_cases_smoothed_per_million",
    "total_deaths_per_million",
    "new_deaths_smoothed_per_million",
    "total_vaccinations",
    "people_vaccinated",
    "people_fully_vaccinated",
    "people_fully_vaccinated_per_hundred",
    "new_vaccinations_smoothed_per_million",
    "stringency_index",
]
df = df[[c for c in cols if c in df.columns]].copy()

# Clean daily counts
for col in ["new_cases", "new_deaths"]:
    if col in df.columns:
        df[col] = df[col].fillna(0).clip(lower=0)

# Forward-fill cumulative totals within each country
cum_cols = [
    "total_cases",
    "total_deaths",
    "total_vaccinations",
    "people_vaccinated",
    "people_fully_vaccinated",
]
for col in cum_cols:
    if col in df.columns:
        df[col] = df.groupby("location")[col].ffill().fillna(0)

# Fill population within country
if "population" in df.columns:
    df["population"] = df.groupby("location")["population"].ffill()

# Normalize cases and deaths per million where missing
if "population" in df.columns:
    if "total_cases_per_million" in df.columns:
        calc_cases_pm = (df["total_cases"] / df["population"]) * 1_000_000
        df["total_cases_per_million"] = df["total_cases_per_million"].fillna(calc_cases_pm)

    if "total_deaths_per_million" in df.columns:
        calc_deaths_pm = (df["total_deaths"] / df["population"]) * 1_000_000
        df["total_deaths_per_million"] = df["total_deaths_per_million"].fillna(calc_deaths_pm)

    if "people_fully_vaccinated_per_hundred" in df.columns:
        calc_vax_pct = (df["people_fully_vaccinated"] / df["population"]) * 100
        df["people_fully_vaccinated_per_hundred"] = (
            df["people_fully_vaccinated_per_hundred"].fillna(calc_vax_pct)
        )

# Case Fatality Rate (%) safely
df["cfr_pct"] = df.apply(
    lambda r: (r["total_deaths"] / r["total_cases"]) * 100 if r["total_cases"] > 0 else 0.0,
    axis=1,
)

# 7-day rolling averages for smooth trend analysis
df["cases_7d_avg"] = df.groupby("location")["new_cases"].transform(
    lambda s: s.rolling(7, min_periods=1).mean()
)
df["deaths_7d_avg"] = df.groupby("location")["new_deaths"].transform(
    lambda s: s.rolling(7, min_periods=1).mean()
)

# Remove any infinite values
df = df.replace([float("inf"), float("-inf")], 0)

# Save cleaned dataset
df.to_csv("covid_cleaned.csv", index=False)

print("Cleaning complete!")
print("Cleaned rows:", len(df), "| Countries:", df["location"].nunique())
print("Date range:", df["date"].min().date(), "to", df["date"].max().date())