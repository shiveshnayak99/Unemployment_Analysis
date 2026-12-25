import os
import matplotlib
matplotlib.use("Agg")  # Save figures cleanly without opening pop-up windows
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import matplotlib.ticker as mtick
from matplotlib.patches import Patch
import numpy as np
import pandas as pd
import seaborn as sns

# ---------------------------------------------------------
# Setup: Output folder, data loading, and visual theme
# ---------------------------------------------------------
OUTPUT_DIR = "plots"
os.makedirs(OUTPUT_DIR, exist_ok=True)

df = pd.read_csv("unemployment_cleaned.csv", parse_dates=["date"])

# Clean, restrained, readable theme
sns.set_theme(style="whitegrid", context="notebook")
plt.rcParams.update({
    "font.size": 10.5,
    "axes.titlesize": 13.5,
    "axes.titleweight": "bold",
    "axes.labelsize": 11,
    "axes.edgecolor": "#cccccc",
    "grid.color": "#e5e7eb",
    "grid.linewidth": 0.8,
    "figure.facecolor": "white",
    "axes.facecolor": "white",
})

# Colorblind-friendly, restrained palette
NAVY = "#1f4e79"
TEAL = "#2a9d8f"
CORAL = "#c84b31"
SLATE = "#6b7280"
LIGHT_BLUE = "#cfe2f3"

# =========================================================
# 1. Line Chart: Unemployment Rate Over Time
# =========================================================
monthly_all = df.groupby("date")["estimated_unemployment_rate_pct"].mean().reset_index()
monthly_rural = (
    df[df["area"] == "Rural"]
    .groupby("date")["estimated_unemployment_rate_pct"]
    .mean()
    .reset_index()
)
monthly_urban = (
    df[df["area"] == "Urban"]
    .groupby("date")["estimated_unemployment_rate_pct"]
    .mean()
    .reset_index()
)

fig, ax = plt.subplots(figsize=(11.5, 6))

# Subtle shaded band highlighting the COVID-19 lockdown months in dataset
ax.axvspan(
    pd.Timestamp("2020-03-15"),
    pd.Timestamp("2020-06-30"),
    color=CORAL,
    alpha=0.08,
    label="COVID-19 period in dataset (Mar–Jun 2020)",
)

ax.plot(
    monthly_all["date"],
    monthly_all["estimated_unemployment_rate_pct"],
    color=NAVY,
    linewidth=2.6,
    marker="o",
    markersize=6,
    label="Overall Average",
    zorder=4,
)
ax.plot(
    monthly_urban["date"],
    monthly_urban["estimated_unemployment_rate_pct"],
    color=CORAL,
    linewidth=1.8,
    linestyle="--",
    marker="s",
    markersize=4.5,
    alpha=0.9,
    label="Urban Average",
    zorder=3,
)
ax.plot(
    monthly_rural["date"],
    monthly_rural["estimated_unemployment_rate_pct"],
    color=TEAL,
    linewidth=1.8,
    linestyle="--",
    marker="^",
    markersize=5,
    alpha=0.9,
    label="Rural Average",
    zorder=3,
)

# Annotate key points on the overall average line (placed in clear whitespace)
key_annotations = [
    (pd.Timestamp("2020-03-31"), (-4, -22), "center"),
    (pd.Timestamp("2020-04-30"), (-12, -2), "right"),
    (pd.Timestamp("2020-05-31"), (12, -1), "left"),
    (pd.Timestamp("2020-06-30"), (0, -20), "center"),
]
for dt, (dx, dy), ha in key_annotations:
    val = monthly_all.loc[
        monthly_all["date"] == dt, "estimated_unemployment_rate_pct"
    ].iloc[0]
    ax.annotate(
        f"{val:.1f}%",
        xy=(dt, val),
        xytext=(dx, dy),
        textcoords="offset points",
        ha=ha,
        va="center",
        fontsize=9.5,
        fontweight="bold",
        color=NAVY,
        bbox=dict(boxstyle="round,pad=0.15", facecolor="white", edgecolor="none", alpha=0.85),
    )

ax.set_title(
    "Average Unemployment Rate in India Over Time (May 2019 – Jun 2020)",
    pad=14,
)
ax.set_xlabel("Month", labelpad=8)
ax.set_ylabel("Unemployment Rate (%)", labelpad=8)
ax.set_ylim(0, 34)
ax.yaxis.set_major_formatter(mtick.PercentFormatter(decimals=0))
ax.set_xticks(monthly_all["date"])
ax.xaxis.set_major_formatter(mdates.DateFormatter("%b %Y"))
plt.setp(ax.get_xticklabels(), rotation=40, ha="right")
ax.legend(loc="upper left", frameon=True, facecolor="white", edgecolor="#e5e7eb")
sns.despine(ax=ax)

fig.text(
    0.01,
    -0.01,
    "Source: unemployment_cleaned.csv (740 monthly regional records; unweighted averages across available states/UTs).",
    fontsize=8.5,
    color=SLATE,
)
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "01_unemployment_over_time.png"), dpi=300, bbox_inches="tight")
plt.close(fig)

# =========================================================
# 2. Bar Chart: COVID-19 Period Comparison
# =========================================================
pre_df = df[df["date"] < pd.Timestamp("2020-03-01")]
covid_df = df[(df["date"] >= pd.Timestamp("2020-03-01")) & (df["date"] <= pd.Timestamp("2021-12-31"))]

pre_mean = pre_df["estimated_unemployment_rate_pct"].mean()
covid_mean = covid_df["estimated_unemployment_rate_pct"].mean()
pp_diff = covid_mean - pre_mean
pct_diff = (pp_diff / pre_mean) * 100

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5.5), gridspec_kw={"width_ratios": [1.15, 1]})

# Left panel: Overall 3 requested periods (Post-COVID honestly shown as No Data)
labels = [
    "Pre-COVID\n(May 2019 – Feb 2020)\nn = 536",
    "COVID Period*\n(Mar – Jun 2020 only)\nn = 204",
    "Post-COVID\n(Jan 2022+)\nn = 0",
]
values = [pre_mean, covid_mean, 0]
colors = [NAVY, CORAL, "#d1d5db"]

bars = ax1.bar(labels, values, color=colors, width=0.58, edgecolor="white", linewidth=0.8)
for i, bar in enumerate(bars):
    if i < 2:
        ax1.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 0.6,
            f"{values[i]:.2f}%",
            ha="center",
            va="bottom",
            fontsize=11,
            fontweight="bold",
            color="#1f2937",
        )
    else:
        ax1.text(
            bar.get_x() + bar.get_width() / 2,
            3.0,
            "No Data\nin Dataset",
            ha="center",
            va="bottom",
            fontsize=10,
            fontstyle="italic",
            color=SLATE,
        )

# Simple change annotation between Pre-COVID and COVID Period
ax1.annotate(
    f"+{pp_diff:.2f} pp\n(+{pct_diff:.1f}%)",
    xy=(1, covid_mean + 3.2),
    xytext=(0.5, 22.8),
    ha="center",
    fontsize=9.5,
    fontweight="bold",
    color=CORAL,
    bbox=dict(boxstyle="round,pad=0.3", facecolor="#fff5f3", edgecolor=CORAL, linewidth=0.8),
)

ax1.set_title("Overall Average by Period", pad=12)
ax1.set_ylabel("Mean Unemployment Rate (%)", labelpad=8)
ax1.set_ylim(0, 27)
ax1.yaxis.set_major_formatter(mtick.PercentFormatter(decimals=0))
ax1.tick_params(axis="x", labelsize=9.5)
sns.despine(ax=ax1)

# Right panel: Rural vs Urban inside Pre-COVID vs available COVID months
areas = ["Rural", "Urban"]
x = np.arange(len(areas))
w = 0.34
rural_urban_pre = [
    pre_df[pre_df["area"] == a]["estimated_unemployment_rate_pct"].mean() for a in areas
]
rural_urban_covid = [
    covid_df[covid_df["area"] == a]["estimated_unemployment_rate_pct"].mean() for a in areas
]

b1 = ax2.bar(x - w / 2, rural_urban_pre, width=w, color=NAVY, label="Pre-COVID (May 2019–Feb 2020)")
b2 = ax2.bar(x + w / 2, rural_urban_covid, width=w, color=CORAL, label="COVID Period* (Mar–Jun 2020)")

for bar in list(b1) + list(b2):
    ax2.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height() + 0.5,
        f"{bar.get_height():.2f}%",
        ha="center",
        va="bottom",
        fontsize=9.5,
        fontweight="bold",
        color="#1f2937",
    )

ax2.set_title("Rural vs. Urban Comparison", pad=12)
ax2.set_xticks(x)
ax2.set_xticklabels(areas, fontsize=10.5)
ax2.set_ylabel("Mean Unemployment Rate (%)", labelpad=8)
ax2.set_ylim(0, 27)
ax2.yaxis.set_major_formatter(mtick.PercentFormatter(decimals=0))
ax2.legend(loc="upper left", fontsize=8.8, frameon=True, facecolor="white", edgecolor="#e5e7eb")
sns.despine(ax=ax2)

fig.suptitle("COVID-19 Period Comparison of Unemployment Rates", fontsize=15, fontweight="bold", y=1.02)
fig.text(
    0.01,
    -0.03,
    "*Dataset ends on 2020-06-30; Jul 2020 – Dec 2021 and Jan 2022+ records are not available in unemployment_cleaned.csv.",
    fontsize=8.5,
    color=SLATE,
)
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "02_covid_period_comparison.png"), dpi=300, bbox_inches="tight")
plt.close(fig)

# =========================================================
# 3. Horizontal Bar Chart: Region-wise Unemployment Comparison
# =========================================================
region_avg = (
    df.groupby("region")["estimated_unemployment_rate_pct"]
    .mean()
    .sort_values(ascending=True)  # Ascending so highest sits at the top in barh
)
overall_mean = df["estimated_unemployment_rate_pct"].mean()

bar_colors = [CORAL if v > overall_mean else NAVY for v in region_avg.values]

fig, ax = plt.subplots(figsize=(11, 9.5))
bars = ax.barh(region_avg.index, region_avg.values, color=bar_colors, height=0.72, edgecolor="white")

# Reference line for overall dataset mean (behind text labels)
ax.axvline(overall_mean, color="#374151", linestyle="--", linewidth=1.5, zorder=2)
ax.text(
    overall_mean + 0.35,
    0.5,
    f"Overall Mean: {overall_mean:.2f}%",
    color="#374151",
    fontsize=9.5,
    fontweight="bold",
    va="bottom",
    zorder=5,
)

for bar in bars:
    width = bar.get_width()
    ax.text(
        width + 0.35,
        bar.get_y() + bar.get_height() / 2,
        f"{width:.2f}%",
        va="center",
        ha="left",
        fontsize=8.8,
        color="#1f2937",
        zorder=5,
        bbox=dict(facecolor="white", edgecolor="none", pad=0.6, alpha=0.92),
    )

legend_handles = [
    Patch(facecolor=CORAL, label=f"Above overall mean ({overall_mean:.2f}%)"),
    Patch(facecolor=NAVY, label=f"At or below overall mean ({overall_mean:.2f}%)"),
]
ax.legend(handles=legend_handles, loc="lower right", frameon=True, facecolor="white", edgecolor="#e5e7eb")

ax.set_title("Average Unemployment Rate by Region (May 2019 – Jun 2020)", pad=14)
ax.set_xlabel("Average Unemployment Rate (%)", labelpad=8)
ax.set_ylabel("Region (State / Union Territory)", labelpad=8)
ax.set_xlim(0, 33)
ax.xaxis.set_major_formatter(mtick.PercentFormatter(decimals=0))
ax.grid(axis="y", visible=False)
sns.despine(ax=ax)

plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "03_region_wise_comparison.png"), dpi=300, bbox_inches="tight")
plt.close(fig)

# =========================================================
# 4. Heatmap: Monthly Unemployment Trends by Region
# =========================================================
df_hm = df.copy()
df_hm["month_label"] = df_hm["date"].dt.strftime("%b %Y")
month_order = (
    df_hm[["date", "month_label"]]
    .drop_duplicates()
    .sort_values("date")["month_label"]
    .tolist()
)
region_order_desc = (
    df.groupby("region")["estimated_unemployment_rate_pct"]
    .mean()
    .sort_values(ascending=False)
    .index.tolist()
)

heatmap_data = (
    df_hm.pivot_table(
        index="region",
        columns="month_label",
        values="estimated_unemployment_rate_pct",
        aggfunc="mean",
    )
    .reindex(index=region_order_desc, columns=month_order)
)

fig, ax = plt.subplots(figsize=(14, 10.5))
sns.heatmap(
    heatmap_data,
    cmap="YlOrRd",
    annot=True,
    fmt=".1f",
    annot_kws={"size": 8.2},
    linewidths=0.6,
    linecolor="white",
    cbar_kws={"label": "Average Unemployment Rate (%)", "shrink": 0.8},
    ax=ax,
)
# Clearly mark missing cells with a subtle neutral background
ax.set_facecolor("#f3f4f6")
ax.set_title("Monthly Average Unemployment Rate (%) by Region (May 2019 – Jun 2020)", pad=14)
ax.set_xlabel("Month", labelpad=8)
ax.set_ylabel("Region (Sorted by Overall Average)", labelpad=8)
plt.setp(ax.get_xticklabels(), rotation=35, ha="right")
plt.setp(ax.get_yticklabels(), rotation=0)

fig.text(
    0.01,
    -0.01,
    "Note: Gray blank cells indicate no data reported for that region in that month.",
    fontsize=8.5,
    color=SLATE,
)
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "04_monthly_unemployment_heatmap.png"), dpi=300, bbox_inches="tight")
plt.close(fig)

# =========================================================
# 5. Histogram: Distribution of Unemployment Rates
# =========================================================
rates = df["estimated_unemployment_rate_pct"]
median_val = rates.median()
mean_val = rates.mean()

fig, ax = plt.subplots(figsize=(10.5, 5.8))
sns.histplot(
    rates,
    bins=30,
    kde=True,
    color=NAVY,
    alpha=0.72,
    edgecolor="white",
    linewidth=0.7,
    line_kws={"linewidth": 2},
    ax=ax,
)

ax.axvline(median_val, color=TEAL, linestyle="--", linewidth=2, label=f"Median: {median_val:.2f}%")
ax.axvline(mean_val, color=CORAL, linestyle="--", linewidth=2, label=f"Mean: {mean_val:.2f}%")

ax.set_title("Distribution of Unemployment Rates Across All Records (n = 740)", pad=14)
ax.set_xlabel("Unemployment Rate (%)", labelpad=8)
ax.set_ylabel("Number of Records (Frequency)", labelpad=8)
ax.set_xlim(0, 80)
ax.xaxis.set_major_formatter(mtick.PercentFormatter(decimals=0))
ax.legend(loc="upper right", frameon=True, facecolor="white", edgecolor="#e5e7eb")
sns.despine(ax=ax)

fig.text(
    0.01,
    -0.02,
    "Note: Long right tail (>50%) comes from 8 records recorded during the April–May 2020 lockdown period.",
    fontsize=8.5,
    color=SLATE,
)
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "05_unemployment_distribution_histogram.png"), dpi=300, bbox_inches="tight")
plt.close(fig)

# =========================================================
# 6. Box Plot: Regional Unemployment Distribution
# =========================================================
region_order_median = (
    df.groupby("region")["estimated_unemployment_rate_pct"]
    .median()
    .sort_values(ascending=False)
    .index.tolist()
)

fig, ax = plt.subplots(figsize=(11.5, 10))
sns.boxplot(
    data=df,
    x="estimated_unemployment_rate_pct",
    y="region",
    order=region_order_median,
    color=LIGHT_BLUE,
    linewidth=1.1,
    boxprops={"edgecolor": NAVY},
    medianprops={"color": CORAL, "linewidth": 2},
    whiskerprops={"color": NAVY},
    capprops={"color": NAVY},
    flierprops={
        "marker": "o",
        "markerfacecolor": CORAL,
        "markeredgecolor": "white",
        "markersize": 5,
        "alpha": 0.85,
    },
    ax=ax,
)

ax.set_title("Regional Unemployment Rate Distribution (Sorted by Median)", pad=14)
ax.set_xlabel("Unemployment Rate (%)", labelpad=8)
ax.set_ylabel("Region (State / Union Territory)", labelpad=8)
ax.set_xlim(-2, 81)
ax.xaxis.set_major_formatter(mtick.PercentFormatter(decimals=0))
ax.grid(axis="y", visible=False)
sns.despine(ax=ax)

fig.text(
    0.01,
    -0.01,
    "Box = middle 50% of values (IQR) | Orange line = median | Dots = outliers (mostly April–May 2020 lockdown spikes).",
    fontsize=8.5,
    color=SLATE,
)
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "06_regional_unemployment_boxplot.png"), dpi=300, bbox_inches="tight")
plt.close(fig)

print("All 6 charts saved successfully in:", os.path.abspath(OUTPUT_DIR))
for f in sorted(os.listdir(OUTPUT_DIR)):
    size_kb = os.path.getsize(os.path.join(OUTPUT_DIR, f)) / 1024
    print(f"  - {f} ({size_kb:.1f} KB)")
