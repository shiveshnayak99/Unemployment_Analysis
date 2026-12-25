# Unemployment Analysis with Python

An end-to-end, beginner-friendly data analytics internship project exploring monthly unemployment trends across **28 Indian states and union territories** from **May 2019 to June 2020** — including data inspection, cleaning, exploratory data analysis (EDA), COVID-19 period comparison, and statistical visualization.

---
# Unemployment Analysis Dashboard

🚀 **Live Dashboard:** (https://unemployment-analysis-codealpha.streamlit.app/)

## 1. Project Overview

Unemployment is a core indicator of economic health and household well-being. This project walks through a complete, reproducible Python data-analysis workflow on Indian labour-market data:

1. **Inspect** the raw CSV file without modifying it.
2. **Clean and validate** missing values, hidden whitespace, column names, data types, and outliers.
3. **Analyze** overall, regional, and Rural vs. Urban patterns using Pandas and NumPy.
4. **Evaluate** the observable COVID-19 lockdown impact within the dataset's available timeframe (while transparently documenting missing post-COVID dates).
5. **Visualize** findings with 6 clean, high-resolution (300 DPI) Matplotlib and Seaborn charts.
6. **Document** verified insights and limitations in [`key_findings.md`](key_findings.md).

> **Data Coverage Note:** The dataset spans **`2019-05-31` to `2020-06-30` (14 consecutive months)**. Records for `July 2020 – December 2021` and `January 2022 onwards` are **not included** in the dataset, so full post-COVID recovery and multi-year seasonality cannot be measured from this project's data.

---

## 2. Project Objectives

* Identify the raw dataset's structure, column meanings, data types, missing entries, and duplicates safely.
* Produce a clean, analysis-ready dataset (`unemployment_cleaned.csv`) while preserving the original CSV untouched.
* Compute core summary statistics (mean, median, min, max, standard deviation) and regional rankings with **Pandas** and **NumPy**.
* Compare Pre-COVID and available COVID-period unemployment across regions and Rural/Urban areas using **actual dataset values only**.
* Generate clear, readable visualizations covering trends, period comparisons, regional rankings, monthly heatmaps, and distributions.
* Explain every analytical step and limitation in plain, beginner-friendly language.

---

## 3. Technologies Used

| Tool / Library | Version Used | Purpose in This Project |
| :--- | :--- | :--- |
| **Python** | `3.14.7` | Core programming language for all scripts |
| **Pandas** | `3.0.5` | Loading CSVs, cleaning, grouping, pivoting, and exporting tables |
| **NumPy** | `2.5.2` | Computing mean, median, min, max, and standard deviation |
| **Matplotlib** | `3.11.1` | Chart layout, annotations, formatting, and 300 DPI PNG export |
| **Seaborn** | `0.13.2` | Heatmaps, histograms with KDE curves, and regional box plots |

---

## 4. Dataset Description

* **Original file:** `Unemployment in India.csv` (`768` rows × `7` columns, `47,043` bytes, **kept untouched**)
* **Cleaned file:** `unemployment_cleaned.csv` (`740` rows × `7` columns, `41,120` bytes)
* **Date range:** `2019-05-31` to `2020-06-30` (`14` consecutive monthly observations)
* **Geographic coverage:** `28` Indian states and union territories, split into **Rural** (`359` rows) and **Urban** (`381` rows)

### Column Schema (Cleaned Dataset)

| Column Name | Data Type | Meaning |
| :--- | :--- | :--- |
| `region` | `str` | Indian state or union territory (`28` regions) |
| `date` | `datetime64[us]` *(saved as `YYYY-MM-DD`)* | Month-end reporting date |
| `frequency` | `str` | Reporting interval (unified to `'Monthly'`) |
| `estimated_unemployment_rate_pct` | `float64` | Percentage of people in the labour force who are actively looking for work and unemployed |
| `estimated_employed` | `int64` | Estimated number of employed people |
| `estimated_labour_participation_rate_pct` | `float64` | Percentage of the working-age population who are employed or actively seeking work |
| `area` | `str` | Geographic area: `Rural` or `Urban` |

---

## 5. Project Structure

```text
UNEMPLOYMENT_ANALYSIS/
├── Unemployment in India.csv              # Original raw dataset (never modified)
├── unemployment_cleaned.csv               # Cleaned dataset (740 rows × 7 columns)
├── covid_region_comparison.csv            # Exported 28-region Pre-COVID vs. Mar–Jun 2020 table
├── inspect_dataset.py                     # Step 1: Inspect raw CSV structure and data quality
├── clean_dataset.py                       # Step 2: Clean data and save unemployment_cleaned.csv
├── eda_analysis.py                        # Step 3: Exploratory Data Analysis (Pandas + NumPy)
├── covid_impact_analysis.py               # Step 4: COVID-19 period & regional impact analysis
├── create_visualizations.py               # Step 5: Generate all 6 charts into plots/
├── key_findings.md                        # Step 6: Detailed findings, numbers, and limitations
├── README.md                              # Project documentation (this file)
└── plots/                                 # Saved visualizations (300 DPI PNG)
    ├── 01_unemployment_over_time.png
    ├── 02_covid_period_comparison.png
    ├── 03_region_wise_comparison.png
    ├── 04_monthly_unemployment_heatmap.png
    ├── 05_unemployment_distribution_histogram.png
    └── 06_regional_unemployment_boxplot.png
```

---

## 6. Analysis Performed

### Step 1 — Dataset Inspection (`inspect_dataset.py`)
* Identified file format (`CSV`), dimensions (`768 × 7`), column headers, and data types.
* Found **5 column names with hidden leading spaces**, **`28` completely blank rows** (producing `27` duplicate rows), and `date` stored as text (`str`).

### Step 2 — Data Cleaning & Preprocessing (`clean_dataset.py`)
* Standardized all column names to clean lowercase `snake_case`.
* Removed **only** the `28` completely empty rows (`0` partially empty rows existed), leaving `740` valid records.
* Stripped extra spaces inside text values — fixing a hidden split in `frequency` (`'Monthly'`: `381` rows vs. `' Monthly'`: `359` rows → unified `'Monthly'`: `740` rows) and leading spaces in all `740` date strings.
* Verified `0` exact duplicates and `0` duplicate `(region, date, area)` entries among actual data rows.
* Converted `date` to datetime (`DD-MM-YYYY` → ISO `YYYY-MM-DD`, `0` failed parses) and `estimated_employed` from decimal float to `int64`.
* Checked numerical validity (`0` negative values, `0` rates above `100%`). Flagged and **intentionally retained** `8` extreme lockdown values (`> 50%`, all in April–May 2020) and `11` zero-percent values (`0.00%`, likely survey sampling effects in smaller regions).

### Step 3 — Exploratory Data Analysis (`eda_analysis.py`)
Computed using **NumPy** and **Pandas**:

| Metric | Value | Notes |
| :--- | --: | :--- |
| **Mean (Average)** | **`11.79%`** | Pulled upward by April–May 2020 lockdown spikes |
| **Median (Middle Value)** | **`8.35%`** | Half of all records lie below `8.35%` |
| **Maximum** | **`76.74%`** | Puducherry, Urban (`2020-04-30`) |
| **Minimum** | **`0.00%`** | `11` records across Assam, Chhattisgarh, Goa, Puducherry, Sikkim |
| **Standard Deviation** | **`10.72%`** *(sample)* / `10.71%` *(pop.)* | High spread relative to the mean |
| **Rural vs. Urban Mean** | `10.32%` vs. **`13.17%`** | Rural median `6.76%`; Urban median `9.97%` |

* **Top 5 regions by overall average:** Tripura (`28.35%`), Haryana (`26.28%`), Jharkhand (`20.58%`), Bihar (`18.92%`), Himachal Pradesh (`18.54%`).
* **Bottom 5 regions by overall average:** Meghalaya (`4.80%`), Odisha (`5.66%`), Assam (`6.43%`), Uttarakhand (`6.58%`), Gujarat (`6.66%`).

---

## 7. COVID-19 Impact Analysis

Performed in `covid_impact_analysis.py` (with full regional results exported to `covid_region_comparison.csv`).

| Period | Actual Dates in Dataset | Months | Records | Mean (%) | Median (%) | Mean LPR (%) | Mean Employed |
| :--- | :--- | :-: | :-: | --: | --: | --: | --: |
| **Pre-COVID** (`< Mar 2020`) | `2019-05-31` to `2020-02-29` | 10 | 536 | **`9.51%`** | `7.12%` | `43.89%` | `7,466,028` |
| **COVID Period** (`Mar 2020 – Dec 2021`)* | `2020-03-31` to `2020-06-30` | 4* | 204 | **`17.77%`** | `14.52%` | `39.33%` | `6,517,203` |
| **Post-COVID** (`Jan 2022+`) | *No data in dataset* | 0 | 0 | **`N/A`** | `N/A` | `N/A` | `N/A` |

*\*Partial coverage: `July 2020 – December 2021` records are not in the dataset.*

* **Overall change (`Pre-COVID` → `Mar–Jun 2020`):** **`+8.26 percentage points`** (**`+86.91%`** relative increase).
* **Peak lockdown (`Apr–May 2020`):** Averaged **`24.26%`** (`+14.75 pp`, **`+155.10%`** vs. Pre-COVID), peaking at **`24.88%`** in May 2020. In April 2020, Labour Participation Rate dropped to **`35.14%`** (`-8.75 pp`) and mean employed fell **`-29.24%`** (`7,466,028` → `5,283,320`).
* **Short-term June 2020 rebound (not full post-COVID recovery):** Dropped to **`11.90%`** (`-12.35 pp` from Apr–May), still **`+2.39 pp` (`+25.18%`) above Pre-COVID**, with **`18` of `27`** reported regions still above baseline (Goa missing in June 2020).
* **Largest regional increases (`pp`):** Puducherry (`+37.36 pp`, *low base & `n=6`*), Tamil Nadu (`+22.57 pp`), Jharkhand (`+22.07 pp`), Bihar (`+17.80 pp`), Karnataka (`+12.05 pp`).
* **4 regions decreased:** Jammu & Kashmir (`-4.33 pp`), Tripura (`-2.31 pp`), Himachal Pradesh (`-2.06 pp`), Chandigarh (`-2.00 pp`, *only `n=2` COVID records*).
* **Causation caution:** Because this is an observational dataset without control variables (policy stringency, weather, migration, sector mix), the April–May 2020 spike shows strong timing association with lockdown rather than proof that COVID-19 caused every regional shift.

---

## 8. Visualizations

All 6 charts were generated by `create_visualizations.py` and saved at **300 DPI** inside `plots/`.

| # | Visualization | What It Shows |
| :-: | :--- | :--- |
| 1 | [`01_unemployment_over_time.png`](plots/01_unemployment_over_time.png) | Monthly average line chart (Overall, Rural, Urban) with `Mar–Jun 2020` shaded |
| 2 | [`02_covid_period_comparison.png`](plots/02_covid_period_comparison.png) | Two-panel bar chart comparing Pre-COVID, `Mar–Jun 2020`, `Post-COVID (No Data)`, and Rural vs. Urban |
| 3 | [`03_region_wise_comparison.png`](plots/03_region_wise_comparison.png) | Horizontal bar chart ranking all 28 regions against the `11.79%` overall mean |
| 4 | [`04_monthly_unemployment_heatmap.png`](plots/04_monthly_unemployment_heatmap.png) | 28 regions × 14 months heatmap (`7` blank cells = unreported region-months) |
| 5 | [`05_unemployment_distribution_histogram.png`](plots/05_unemployment_distribution_histogram.png) | Histogram with KDE curve showing right-skewness (`Median 8.35%` vs. `Mean 11.79%`) |
| 6 | [`06_regional_unemployment_boxplot.png`](plots/06_regional_unemployment_boxplot.png) | Regional box plots sorted by median, highlighting spread and lockdown outliers |

### Preview Charts

![Average Unemployment Rate Over Time](plots/01_unemployment_over_time.png)

![COVID-19 Period Comparison](plots/02_covid_period_comparison.png)

![Region-wise Unemployment Comparison](plots/03_region_wise_comparison.png)

![Monthly Unemployment Heatmap](plots/04_monthly_unemployment_heatmap.png)

![Distribution of Unemployment Rates](plots/05_unemployment_distribution_histogram.png)

![Regional Unemployment Distribution](plots/06_regional_unemployment_boxplot.png)

---

## 9. Key Findings

See [`key_findings.md`](key_findings.md) for the complete write-up with numbers, chart references, economic significance, and limitations. Summary highlights:

1. **Right-skewed & uneven labour market:** Overall mean (`11.79%`) is much higher than the median (`8.35%`), with a wide spread (`10.72%` std. dev.) driven by regional gaps and lockdown spikes.
2. **Chronic vs. shock-driven unemployment:** **Tripura (`28.35%`)** and **Haryana (`26.28%`)** stayed elevated throughout the entire 14-month window, whereas **Puducherry** had the lowest overall median (`1.23%`) yet the highest single-month spike (`76.74%`).
3. **Broad pandemic-era spike:** **`23` of `28` regions** hit their single highest unemployment rate during April–June 2020 (`22` in April–May 2020).
4. **Labour-force exits matter:** Declining Labour Participation Rate in April 2020 (`43.89%` → `35.14%`) shows workers temporarily stopped searching—meaning unemployment rate alone can understate job loss.
5. **Urban vs. Rural contrast:** Urban areas averaged higher overall (`13.17%` vs. `10.32%`) and peaked higher in May 2020 (`28.40%`), while Rural areas saw a sharper *relative* increase during `Mar–Jun 2020` (`+99.90%` vs. `+77.79%`).
6. **Seasonality & post-COVID limits:** With only 14 months (ending `June 2020`), neither multi-year seasonal cycles nor post-COVID (`2022+`) recovery can be confirmed from this dataset.

---

## 10. Instructions to Run the Project

### Prerequisites
* **Python 3.10+** (this project was run on **Python 3.14.7**)
* Required libraries: `pandas`, `numpy`, `matplotlib`, `seaborn`

### Step 1 — Install Required Libraries
Open a terminal inside the `UNEMPLOYMENT_ANALYSIS` folder and run:

```bash
pip install pandas numpy matplotlib seaborn
```

### Step 2 — Run the Scripts in Order
Each script reads from the CSV file(s) produced by the earlier step:

```bash
# 1. Inspect the original raw dataset (read-only)
python inspect_dataset.py

# 2. Clean the dataset and generate unemployment_cleaned.csv
python clean_dataset.py

# 3. Run Exploratory Data Analysis (Pandas + NumPy)
python eda_analysis.py

# 4. Run COVID-19 impact analysis and export covid_region_comparison.csv
python covid_impact_analysis.py

# 5. Generate all 6 charts inside the plots/ folder
python create_visualizations.py
```

> **Windows Tip:** If `python` triggers a Microsoft Store alias error on your machine, use `py` or the full path to your installed Python executable (for example, `C:\Users\<YourUser>\AppData\Local\Python\bin\python.exe`).

---

## Notes & Limitations

* **Missing post-2020 data:** Add newer monthly records (`July 2020` onwards) to evaluate late-COVID and post-COVID recovery as well as multi-year seasonality.
* **Unweighted averages:** Regional and monthly averages give equal weight to every available state/UT record regardless of population size.
* **Small-sample caution:** Smaller regions (such as Chandigarh, Goa, Puducherry, and Sikkim) have fewer observations in some months, making averages more sensitive to individual readings.
