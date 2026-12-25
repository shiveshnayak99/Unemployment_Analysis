import numpy as np
import pandas as pd

# Display settings so full tables print clearly without "..."
pd.set_option("display.max_columns", None)
pd.set_option("display.max_rows", None)
pd.set_option("display.width", 1000)

# Load the cleaned dataset and parse "date" as a real datetime column
df = pd.read_csv("unemployment_cleaned.csv", parse_dates=["date"])
print(f"Loaded {df.shape[0]} rows and {df.shape[1]} columns.")

# Extract the unemployment rate column into a NumPy array
rates = df["estimated_unemployment_rate_pct"].to_numpy()

# ---------------------------------------------------------
# 1-5. Basic Summary Statistics (using NumPy)
# ---------------------------------------------------------
mean_rate = np.mean(rates)
median_rate = np.median(rates)
max_rate = np.max(rates)
min_rate = np.min(rates)
# ddof=1 gives sample standard deviation (matches Pandas df.std())
std_rate_sample = np.std(rates, ddof=1)
# ddof=0 gives population standard deviation (NumPy default)
std_rate_pop = np.std(rates, ddof=0)

print("\n=== Basic Unemployment Rate Statistics (%) ===")
print(f"1. Mean (Average):                   {mean_rate:.2f}%")
print(f"2. Median (Middle value):            {median_rate:.2f}%")
print(f"3. Maximum (Highest):                {max_rate:.2f}%")
print(f"4. Minimum (Lowest):                 {min_rate:.2f}%")
print(f"5. Standard Deviation (sample):      {std_rate_sample:.2f}%")
print(f"   Standard Deviation (population):  {std_rate_pop:.2f}%")

# Show which record(s) have the maximum and minimum rates
print("\n=== Record(s) with Maximum Unemployment Rate ===")
print(df[df["estimated_unemployment_rate_pct"] == max_rate][
    ["region", "date", "area", "estimated_unemployment_rate_pct"]
].to_string(index=False))

print("\n=== Record(s) with Minimum Unemployment Rate (count) ===")
min_rows = df[df["estimated_unemployment_rate_pct"] == min_rate]
print(f"Number of records with {min_rate:.2f}%: {len(min_rows)}")
print(min_rows[["region", "date", "area", "estimated_unemployment_rate_pct"]]
      .sort_values(["region", "date"])
      .to_string(index=False))

# ---------------------------------------------------------
# 6. Region-wise Average Unemployment Rate
# ---------------------------------------------------------
region_avg = (
    df.groupby("region")["estimated_unemployment_rate_pct"]
    .mean()
    .sort_values(ascending=False)
    .round(2)
)
print("\n=== 6. Region-wise Average Unemployment Rate (%) [Highest to Lowest] ===")
print(region_avg.to_string())

# ---------------------------------------------------------
# 7. Region-wise Maximum Unemployment Rate (with date & area)
# ---------------------------------------------------------
max_idx = df.groupby("region")["estimated_unemployment_rate_pct"].idxmax()
region_max = (
    df.loc[max_idx, ["region", "estimated_unemployment_rate_pct", "date", "area"]]
    .sort_values("estimated_unemployment_rate_pct", ascending=False)
    .reset_index(drop=True)
)
print("\n=== 7. Region-wise Maximum Unemployment Rate (%) [Highest to Lowest] ===")
print(region_max.to_string(index=False))

# ---------------------------------------------------------
# 8. Overall Unemployment Trends
# ---------------------------------------------------------
# Monthly trend using groupby on date
monthly_trend = (
    df.groupby("date")["estimated_unemployment_rate_pct"]
    .agg(records="count", mean_rate="mean", median_rate="median", max_rate="max")
    .round(2)
)
print("\n=== 8a. Monthly Unemployment Trend (%) ===")
print(monthly_trend.to_string())

# Compare broad time periods directly visible in the monthly trend
pre_lockdown = df[df["date"] <= "2020-03-31"]["estimated_unemployment_rate_pct"]
lockdown = df[(df["date"] >= "2020-04-01") & (df["date"] <= "2020-05-31")]["estimated_unemployment_rate_pct"]
june_2020 = df[df["date"] >= "2020-06-01"]["estimated_unemployment_rate_pct"]

print("\n=== 8b. Period Comparison (%) ===")
print(f"Pre-lockdown (May 2019 - Mar 2020):  mean={pre_lockdown.mean():.2f}%, median={pre_lockdown.median():.2f}%, n={len(pre_lockdown)}")
print(f"Peak lockdown (Apr 2020 - May 2020): mean={lockdown.mean():.2f}%, median={lockdown.median():.2f}%, n={len(lockdown)}")
print(f"June 2020 (post-peak):               mean={june_2020.mean():.2f}%, median={june_2020.median():.2f}%, n={len(june_2020)}")

# Rural vs Urban comparison
area_trend = (
    df.groupby("area")["estimated_unemployment_rate_pct"]
    .agg(records="count", mean_rate="mean", median_rate="median", max_rate="max")
    .round(2)
)
print("\n=== 8c. Rural vs Urban Unemployment (%) ===")
print(area_trend.to_string())

# Monthly trend split by Rural vs Urban
monthly_area = (
    df.pivot_table(
        index="date",
        columns="area",
        values="estimated_unemployment_rate_pct",
        aggfunc="mean",
    )
    .round(2)
)
print("\n=== 8d. Monthly Average Unemployment: Rural vs Urban (%) ===")
print(monthly_area.to_string())
