import numpy as np
import pandas as pd

# Display settings so tables print cleanly
pd.set_option("display.max_columns", None)
pd.set_option("display.max_rows", None)
pd.set_option("display.width", 1000)

# Load cleaned dataset with real datetime values
df = pd.read_csv("unemployment_cleaned.csv", parse_dates=["date"])

print("=== Dataset Date Coverage Check ===")
print(f"Total records: {len(df)}")
print(f"Earliest date: {df['date'].min().date()}")
print(f"Latest date:   {df['date'].max().date()}")
print(f"Total unique months: {df['date'].nunique()}")

# ---------------------------------------------------------
# 1. Assign the exact 3 requested periods
# ---------------------------------------------------------
def assign_period(dt):
    if dt < pd.Timestamp("2020-03-01"):
        return "Pre-COVID (Before Mar 2020)"
    elif dt <= pd.Timestamp("2021-12-31"):
        return "COVID Period (Mar 2020 - Dec 2021)"
    else:
        return "Post-COVID (Jan 2022 onwards)"

df["period"] = df["date"].apply(assign_period)

period_order = [
    "Pre-COVID (Before Mar 2020)",
    "COVID Period (Mar 2020 - Dec 2021)",
    "Post-COVID (Jan 2022 onwards)",
]

print("\n=== Period Coverage & Average Unemployment Rate ===")
summary_rows = []
for p in period_order:
    sub = df[df["period"] == p]
    if len(sub) == 0:
        summary_rows.append({
            "period": p,
            "records": 0,
            "months_present": 0,
            "actual_date_range": "No data in dataset",
            "mean_unemp_pct": np.nan,
            "median_unemp_pct": np.nan,
            "mean_lpr_pct": np.nan,
            "mean_employed": np.nan,
        })
    else:
        summary_rows.append({
            "period": p,
            "records": len(sub),
            "months_present": sub["date"].nunique(),
            "actual_date_range": f"{sub['date'].min().date()} to {sub['date'].max().date()}",
            "mean_unemp_pct": round(sub["estimated_unemployment_rate_pct"].mean(), 2),
            "median_unemp_pct": round(sub["estimated_unemployment_rate_pct"].median(), 2),
            "mean_lpr_pct": round(sub["estimated_labour_participation_rate_pct"].mean(), 2),
            "mean_employed": round(sub["estimated_employed"].mean(), 0),
        })

period_summary = pd.DataFrame(summary_rows)
print(period_summary.to_string(index=False))

# Overall change: Pre-COVID vs available COVID period (Mar-Jun 2020)
pre_df = df[df["period"] == "Pre-COVID (Before Mar 2020)"]
covid_df = df[df["period"] == "COVID Period (Mar 2020 - Dec 2021)"]

pre_mean = pre_df["estimated_unemployment_rate_pct"].mean()
covid_mean = covid_df["estimated_unemployment_rate_pct"].mean()
pp_change = covid_mean - pre_mean
pct_change = (pp_change / pre_mean) * 100

print("\n=== Overall Change (Pre-COVID vs Available COVID Months Mar-Jun 2020) ===")
print(f"Pre-COVID mean (May 2019 - Feb 2020):          {pre_mean:.2f}%")
print(f"COVID period mean (Mar 2020 - Jun 2020 only):  {covid_mean:.2f}%")
print(f"Absolute change (percentage points):           {pp_change:+.2f} pp")
print(f"Relative percentage change:                    {pct_change:+.2f}%")
print("Post-COVID (Jan 2022 onwards):                 N/A (0 records in dataset)")

# Supporting economic indicators (employed & labour participation rate)
pre_lpr = pre_df["estimated_labour_participation_rate_pct"].mean()
covid_lpr = covid_df["estimated_labour_participation_rate_pct"].mean()
pre_emp = pre_df["estimated_employed"].mean()
covid_emp = covid_df["estimated_employed"].mean()
print("\n=== Supporting Economic Context (Pre-COVID vs Mar-Jun 2020) ===")
print(f"Mean Labour Participation Rate: {pre_lpr:.2f}% -> {covid_lpr:.2f}% ({covid_lpr - pre_lpr:+.2f} pp, {((covid_lpr - pre_lpr)/pre_lpr)*100:+.2f}%)")
print(f"Mean Estimated Employed:        {pre_emp:,.0f} -> {covid_emp:,.0f} ({((covid_emp - pre_emp)/pre_emp)*100:+.2f}%)")

# ---------------------------------------------------------
# 2. Month-by-month breakdown inside the available COVID period
# ---------------------------------------------------------
print("\n=== Inside the Available COVID Period (Mar-Jun 2020) ===")
covid_monthly = (
    covid_df.groupby("date")
    .agg(
        records=("estimated_unemployment_rate_pct", "count"),
        mean_unemp_pct=("estimated_unemployment_rate_pct", "mean"),
        median_unemp_pct=("estimated_unemployment_rate_pct", "median"),
        mean_lpr_pct=("estimated_labour_participation_rate_pct", "mean"),
        mean_employed=("estimated_employed", "mean"),
    )
    .round(2)
)
covid_monthly["pp_vs_pre_covid"] = (covid_monthly["mean_unemp_pct"] - pre_mean).round(2)
covid_monthly["pct_vs_pre_covid"] = (((covid_monthly["mean_unemp_pct"] - pre_mean) / pre_mean) * 100).round(2)
print(covid_monthly.to_string())

# Also check peak lockdown (Apr-May 2020) vs Pre-COVID for clarity
apr_may_mean = df[
    df["date"].isin([pd.Timestamp("2020-04-30"), pd.Timestamp("2020-05-31")])
]["estimated_unemployment_rate_pct"].mean()
jun_mean = df[df["date"] == "2020-06-30"]["estimated_unemployment_rate_pct"].mean()
print("\n=== Short-Term Rebound Check (NOT Full Post-COVID Recovery) ===")
print(f"Pre-COVID (May 2019 - Feb 2020): {pre_mean:.2f}%")
print(f"Peak lockdown (Apr - May 2020):  {apr_may_mean:.2f}% ({apr_may_mean - pre_mean:+.2f} pp, {((apr_may_mean - pre_mean)/pre_mean)*100:+.2f}% vs Pre-COVID)")
print(f"June 2020 (latest month):        {jun_mean:.2f}% ({jun_mean - pre_mean:+.2f} pp, {((jun_mean - pre_mean)/pre_mean)*100:+.2f}% vs Pre-COVID)")
print(f"Change from Apr-May to June 2020: {jun_mean - apr_may_mean:+.2f} pp ({((jun_mean - apr_may_mean)/apr_may_mean)*100:+.2f}%)")

# ---------------------------------------------------------
# 3. Region-wise Comparison Table
# ---------------------------------------------------------
reg_pre = pre_df.groupby("region")["estimated_unemployment_rate_pct"].agg(pre_n="count", pre_mean="mean")
reg_covid = covid_df.groupby("region")["estimated_unemployment_rate_pct"].agg(covid_n="count", covid_mean="mean")
reg_june = (
    df[df["date"] == "2020-06-30"]
    .groupby("region")["estimated_unemployment_rate_pct"]
    .mean()
    .rename("june_2020_mean")
)

region_cmp = reg_pre.join(reg_covid, how="outer").join(reg_june, how="outer")
region_cmp["pp_change"] = region_cmp["covid_mean"] - region_cmp["pre_mean"]
region_cmp["pct_change"] = (region_cmp["pp_change"] / region_cmp["pre_mean"]) * 100
region_cmp["june_minus_pre_pp"] = region_cmp["june_2020_mean"] - region_cmp["pre_mean"]
region_cmp["post_covid_mean"] = np.nan  # No 2022+ data

region_cmp = region_cmp.sort_values("pp_change", ascending=False).round(2)

print("\n=== Region-wise Comparison (Sorted by Largest pp Increase: Mar-Jun 2020 vs Pre-COVID) ===")
print(region_cmp.to_string())

# Top 5 by percentage point increase & Top 5 by relative % change
print("\n=== Top 5 Regions by Absolute Increase (Percentage Points) ===")
print(region_cmp.head(5)[["pre_mean", "covid_mean", "pp_change", "pct_change"]].to_string())

print("\n=== Top 5 Regions by Relative Percentage Increase (%) ===")
print(
    region_cmp.sort_values("pct_change", ascending=False)
    .head(5)[["pre_mean", "covid_mean", "pp_change", "pct_change"]]
    .to_string()
)

print("\n=== Regions Where Average DECREASED in Mar-Jun 2020 vs Pre-COVID ===")
print(
    region_cmp[region_cmp["pp_change"] < 0][["pre_mean", "covid_mean", "pp_change", "pct_change"]]
    .to_string()
)

# How many regions in June 2020 were still above vs at/below their Pre-COVID average?
june_valid = region_cmp.dropna(subset=["june_2020_mean"])
above = (june_valid["june_minus_pre_pp"] > 0).sum()
at_or_below = (june_valid["june_minus_pre_pp"] <= 0).sum()
missing_june = region_cmp["june_2020_mean"].isna().sum()
print("\n=== June 2020 Status vs Pre-COVID Baseline (by Region) ===")
print(f"Still ABOVE Pre-COVID average:     {above} regions")
print(f"At or BELOW Pre-COVID average:     {at_or_below} regions")
print(f"Missing in June 2020:              {missing_june} region(s) -> {region_cmp[region_cmp['june_2020_mean'].isna()].index.tolist()}")

# ---------------------------------------------------------
# 4. Rural vs Urban COVID Impact Comparison
# ---------------------------------------------------------
area_pre = pre_df.groupby("area")["estimated_unemployment_rate_pct"].mean()
area_covid = covid_df.groupby("area")["estimated_unemployment_rate_pct"].mean()
area_june = df[df["date"] == "2020-06-30"].groupby("area")["estimated_unemployment_rate_pct"].mean()
area_cmp = pd.DataFrame({
    "pre_covid_mean": area_pre,
    "covid_mar_jun_mean": area_covid,
    "pp_change": area_covid - area_pre,
    "pct_change": ((area_covid - area_pre) / area_pre) * 100,
    "june_2020_mean": area_june,
    "june_vs_pre_pp": area_june - area_pre,
}).round(2)
print("\n=== Rural vs Urban Impact (%) ===")
print(area_cmp.to_string())

# ---------------------------------------------------------
# 5. Save region comparison table to CSV for easy internship reporting
# ---------------------------------------------------------
output_table = "covid_region_comparison.csv"
region_cmp.reset_index().to_csv(output_table, index=False)
print(f"\nSaved region comparison table to: {output_table}")
