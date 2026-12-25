# Key Findings: Unemployment Analysis with Python

**Project Dataset:** `unemployment_cleaned.csv` (cleaned from `Unemployment in India.csv`)  
**Coverage:** `740` monthly regional records across **`28` Indian states and union territories**, spanning **`2019-05-31` to `2020-06-30` (`14` consecutive months)**  
**Analysis Scripts & Outputs:** `inspect_dataset.py`, `clean_dataset.py`, `eda_analysis.py`, `covid_impact_analysis.py`, `covid_region_comparison.csv`, `create_visualizations.py`, and charts inside `plots/`

---

## Important Data Limitations (Read Before Interpreting)

1. **No Post-COVID or late-COVID data:** The dataset ends on **`2020-06-30`**. Out of the full pandemic timeline, **`July 2020 – December 2021` (`18` months)** and **`January 2022 onwards` (`0` records)** are **not present**. Full post-COVID recovery **cannot** be measured from this file.
2. **Only 14 months of data:** Because only two calendar months repeat (`May` and `June`), and both repeat during the 2020 lockdown period, **true multi-year seasonal patterns cannot be confirmed**.
3. **Observational data (association ≠ proof of causation):** The dataset contains no policy-stringency, industry-mix, weather, or migration variables. While timing strongly aligns with India's COVID-19 lockdown, we **cannot** claim COVID-19 caused every observed regional change.
4. **Unweighted averages & uneven monthly counts:** Monthly record counts range from `50` to `55` (`7` missing cells out of `392` region-month pairs in the heatmap). Averages treat every available state/UT record equally regardless of population size (for example, Puducherry carries the same weight as Uttar Pradesh).
5. **Small-sample sensitivity:** Several smaller regions have fewer observations—especially during March–June 2020 (`Chandigarh: n=2`, `Goa: n=4`, `Jammu & Kashmir: n=5`, `Puducherry: n=6`, `Sikkim: n=6`)—so their averages can swing sharply from single-month readings.

---

## 1. Overall Unemployment Trends

* **What the data indicates:** Across all `740` records, unemployment was **highly uneven and right-skewed**: most monthly regional observations sat in the low-to-moderate range, while a sharp spike in **April–May 2020** pushed the overall average well above the middle value.
* **Actual numerical results:**
  * Mean (average): **`11.79%`**
  * Median (middle value): **`8.35%`**
  * Minimum: **`0.00%`** (`11` records)
  * Maximum: **`76.74%`** (`Puducherry`, Urban, `2020-04-30`)
  * Standard deviation: **`10.72%`** (sample, `ddof=1`) / `10.71%` (population, `ddof=0`)
  * Timeline pattern: Flat between **`8.87%` and `9.96%`** (`May 2019 – Feb 2020`), edging to **`10.70%`** (`Mar 2020`), spiking to **`23.64%`** (`Apr 2020`) and **`24.88%`** (`May 2020`), then dropping back to **`11.90%`** (`Jun 2020`).
* **Supporting results & graphs:**
  * `eda_analysis.py` (basic statistics & monthly trend table)
  * `plots/01_unemployment_over_time.png` (Line Chart)
  * `plots/05_unemployment_distribution_histogram.png` (Histogram showing `Mean 11.79%` to the right of `Median 8.35%`)
* **Possible economic significance:** A standard deviation (`10.72%`) nearly as large as the mean (`11.79%`) shows that India does not experience a single uniform job market. Job availability differs dramatically by region, urban/rural location, and macroeconomic shocks—making regional averages and medians far more informative than one national number alone.

---

## 2. Regions With the Highest Unemployment

* **What the data indicates:** A group of northern and eastern states/UTs consistently recorded elevated unemployment across the entire 14-month window, while a few others experienced extreme short-term spikes during April–May 2020.
* **Actual numerical results:**
  * **Top 5 by overall average (`eda_analysis.py`):**
    1. **Tripura:** **`28.35%`** mean (`27.31%` median, range `14.71%–43.64%`, `n=28`)
    2. **Haryana:** **`26.28%`** mean (`25.06%` median, range `14.54%–46.89%`, `n=28`)
    3. **Jharkhand:** **`20.58%`** mean (`17.28%` median, range `5.01%–70.17%`, `n=28`)
    4. **Bihar:** **`18.92%`** mean (`15.01%` median, range `8.87%–58.77%`, `n=28`)
    5. **Himachal Pradesh:** **`18.54%`** mean (`18.35%` median, range `1.12%–50.00%`, `n=28`)
  * **Top 5 by single highest peak (`max`):**
    1. **Puducherry:** **`76.74%`** (`2020-04-30`, Urban)
    2. **Jharkhand:** **`70.17%`** (`2020-05-31`, Urban)
    3. **Bihar:** **`58.77%`** (`2020-04-30`, Urban)
    4. **Tamil Nadu:** **`53.19%`** (`2020-04-30`, Rural)
    5. **Himachal Pradesh:** **`50.00%`** (`2020-05-31`, Urban)
  * `11` of the `28` regions had an overall average **above** the dataset mean of **`11.79%`** (ending with Punjab at `12.03%`).
* **Supporting results & graphs:**
  * `eda_analysis.py` (Sections 6 & 7)
  * `plots/03_region_wise_comparison.png` (Horizontal Bar Chart — coral bars)
  * `plots/06_regional_unemployment_boxplot.png` (Box Plot showing high sustained medians for Tripura & Haryana)
  * `plots/04_monthly_unemployment_heatmap.png` (Heatmap)
* **Possible economic significance:** Tripura and Haryana had **chronically high** unemployment even before March 2020 (`29.01%` and `22.94%` Pre-COVID averages respectively), suggesting longer-term structural job-market challenges (such as mismatch between workforce skills/expectations and local job creation). By contrast, Puducherry and Tamil Nadu had **low typical rates** (`1.59%` and `2.84%` Pre-COVID) that suffered severe acute shocks during lockdown—a completely different policy problem than chronic unemployment.

---

## 3. Regions With the Lowest Unemployment

* **What the data indicates:** Several northeastern, eastern, and western states consistently reported lower average unemployment throughout the dataset.
* **Actual numerical results:**
  * **Bottom 5 by overall average (`eda_analysis.py`):**
    1. **Meghalaya:** **`4.80%`** mean (`3.73%` median, range `0.24%–17.39%`, `n=27`)
    2. **Odisha:** **`5.66%`** mean (`3.87%` median, range `1.78%–24.48%`, `n=28`)
    3. **Assam:** **`6.43%`** mean (`5.44%` median, range `0.00%–11.17%`, `n=26`)
    4. **Uttarakhand:** **`6.58%`** mean (`5.56%` median, range `1.63%–17.36%`, `n=27`)
    5. **Gujarat:** **`6.66%`** mean (`5.42%` median, range `1.41%–25.94%`, `n=28`)
  * **Lowest overall median:** **Puducherry (`1.23%`)**, despite its `10.22%` mean!
  * **Lowest maximum peak:** **Assam (`11.17%`, `2019-10-31`, Urban)** — the only region that stayed close to or below ~11% across every recorded month.
* **Supporting results & graphs:**
  * `eda_analysis.py` (Sections 6 & 7)
  * `plots/03_region_wise_comparison.png` (Horizontal Bar Chart — navy bars)
  * `plots/06_regional_unemployment_boxplot.png` (Box Plot)
* **Possible economic significance:** A low unemployment rate does **not** automatically mean high wages or formal job security. In regions with large agricultural, informal, or self-employed sectors, people often stay counted as "employed" in part-time or low-income work rather than formally reporting themselves unemployed. Similarly, small-state survey estimates (like `0.00%` readings in Puducherry, Goa, and Sikkim) can understate true joblessness.

---

## 4. Impact of COVID-19 on Unemployment

* **What the data indicates:** Within the dataset's available COVID window (**`March – June 2020` only**, `4` of the `22` requested months through Dec 2021), average unemployment jumped sharply—driven overwhelmingly by **April and May 2020**—and was accompanied by a steep drop in both employment count and labour participation.
* **Actual numerical results:**
  * **Pre-COVID (`May 2019 – Feb 2020`, `n=536`):** mean **`9.51%`**, median `7.12%`, mean LPR **`43.89%`**, mean employed **`7,466,028`**
  * **Available COVID period (`Mar – Jun 2020`, `n=204`):** mean **`17.77%`**, median `14.52%`, mean LPR **`39.33%`**, mean employed **`6,517,203`** (`-12.71%`)
  * **Change (`Pre-COVID` → `Mar–Jun 2020`):** **`+8.26` percentage points (`+86.91%` relative increase)**
  * **Peak lockdown (`Apr – May 2020`, `n=102`):** mean **`24.26%`** (`+14.75 pp`, **`+155.10%`** vs. Pre-COVID)
    * `2020-03-31`: `10.70%` (`+1.19 pp` vs. Pre-COVID)
    * `2020-04-30`: **`23.64%`** (`+14.13 pp`), LPR fell to **`35.14%`**, mean employed fell to **`5,283,320`**
    * `2020-05-31`: **`24.88%`** (`+15.37 pp`), LPR `38.50%`, mean employed `5,879,363`
  * **`23` of `28` regions** hit their single highest unemployment rate during **April–June 2020** (`22` in April–May 2020; Chhattisgarh in June 2020).
  * **Largest regional increases (`Mar–Jun 2020` vs. Pre-COVID):**
    * By percentage points (`pp`): **Puducherry (`+37.36 pp`)**, **Tamil Nadu (`+22.57 pp`)**, **Jharkhand (`+22.07 pp`)**, **Bihar (`+17.80 pp`)**, **Karnataka (`+12.05 pp`)**.
    * By relative `%` change: **Puducherry (`+2,345.39%`)**, **Tamil Nadu (`+795.60%`)**, **Karnataka (`+372.41%`)**, **Telangana (`+231.67%`)**, **Odisha (`+230.97%`)** *(Puducherry and Tamil Nadu had very low Pre-COVID bases of `1.59%` and `2.84%`, inflating relative `%` changes).*
  * **4 regions saw a *lower* average in `Mar–Jun 2020` vs. Pre-COVID:** Jammu & Kashmir (`-4.33 pp`), Tripura (`-2.31 pp`), Himachal Pradesh (`-2.06 pp`), and Chandigarh (`-2.00 pp`, *only `n=2` COVID records*).
* **Supporting results & graphs:**
  * `covid_impact_analysis.py` & `covid_region_comparison.csv`
  * `plots/01_unemployment_over_time.png` (shaded `Mar–Jun 2020` spike)
  * `plots/02_covid_period_comparison.png` (Bar Chart)
  * `plots/04_monthly_unemployment_heatmap.png` (dark red cells in April–May 2020)
* **Possible economic significance:** The timing of the April–May 2020 surge closely mirrors nationwide lockdown restrictions that paused factories, construction, retail, transport, and daily-wage work. Importantly, the **drop in LPR (`43.89%` → `35.14%` in April)** means millions temporarily stopped *looking* for work—so headline unemployment alone may actually **understate** the true scale of lost work during lockdown. At the same time, the fact that 4 regions recorded lower averages reminds us not to attribute every regional difference solely to COVID-19 without local context.

---

## 5. Differences Between Pre-COVID and Post-COVID Periods

* **What the data indicates:** **This comparison cannot be completed for the Post-COVID period (`January 2022 onwards`)** because the dataset ends on **`2020-06-30` (`0` Post-COVID records)**.
* **Actual numerical results:**
  * **Pre-COVID (`May 2019 – Feb 2020`):** **`9.51%`** mean (`n=536`)
  * **Post-COVID (`Jan 2022 onwards`):** **`No data available` (`n=0`)**
  * **Closest available comparison — Pre-COVID vs. latest month (`June 2020`, still early pandemic):**
    * June 2020 overall mean: **`11.90%`** — down **`-12.35 pp` (`-50.93%`)** from the April–May peak (`24.26%`), yet still **`+2.39 pp` (`+25.18%`) higher** than Pre-COVID (`9.51%`).
    * June 2020 LPR: **`40.55%`** (still **`-3.34 pp`** below Pre-COVID `43.89%`).
    * June 2020 regional status (`27` regions reported; **Goa** missing): **`18` regions** remained **above** their Pre-COVID average (largest gaps: Kerala `+12.92 pp`, Chhattisgarh `+10.90 pp`, Tamil Nadu `+10.66 pp`, Haryana `+9.55 pp`), while **`9` regions** were at or below it.
* **Supporting results & graphs:**
  * `covid_impact_analysis.py` (Period Coverage & Short-Term Rebound Check)
  * `plots/02_covid_period_comparison.png` (explicit `No Data in Dataset` slot for `Post-COVID`)
  * `plots/01_unemployment_over_time.png` (sharp June 2020 drop)
* **Possible economic significance:** June 2020 shows a **partial, uneven short-term rebound**, not proof of full post-COVID recovery. While average employed count quickly rose from `5.28 million` (April) to `7.39 million` (June), most states still had higher unemployment—and lower labour participation—than before March 2020.

---

## 6. Monthly or Seasonal Unemployment Patterns

* **What the data indicates:** **No reliable seasonal pattern can be confirmed from this dataset** because it covers only **`14` months (`May 2019 – Jun 2020`)**.
* **Actual numerical results:**
  * During the `10` Pre-COVID months (`May 2019 – Feb 2020`), monthly averages stayed inside a narrow **`1.09 pp` band (`8.87%` to `9.96%`)**, with no dramatic recurring peaks:
    * Lowest Pre-COVID month: **`May 2019` (`8.87%`)**
    * Highest Pre-COVID month: **`Feb 2020` (`9.96%`)**
  * Only two calendar months appear in both 2019 and 2020, and both are distorted by the 2020 lockdown:
    * `May 2019`: **`8.87%`** vs. `May 2020`: **`24.88%`** (`+16.01 pp`)
    * `June 2019`: **`9.30%`** vs. `June 2020`: **`11.90%`** (`+2.60 pp`)
* **Supporting results & graphs:**
  * `eda_analysis.py` (Section 8a)
  * `plots/01_unemployment_over_time.png` (flat baseline before March 2020)
  * `plots/04_monthly_unemployment_heatmap.png`
* **Possible economic significance:** In real economies, unemployment often fluctuates seasonally (for example, around agricultural harvests, monsoon months, or festival hiring). Identifying those cycles requires **multiple non-pandemic years** of monthly data so normal seasonal swings can be separated from unusual shocks.

---

## 7. Unusual Fluctuations or Outliers

* **What the data indicates:** The dataset contains both **extreme high outliers** (mostly during April–May 2020) and **unusually low `0.00%` readings** (mostly in smaller regions). None are impossible values (`0` rows `< 0%` or `> 100%`), so all were **kept** during cleaning rather than blindly deleted.
* **Actual numerical results:**
  * **8 extreme high values (`> 50%`) — all in April or May 2020:**
    * Puducherry Urban: **`76.74%`** (`Apr 2020`) and **`75.00%`** (`May 2020`)
    * Puducherry Rural: **`74.51%`** (`Apr 2020`)
    * Jharkhand Urban: **`70.17%`** (`May 2020`) and **`61.48%`** (`Apr 2020`)
    * Bihar Urban: **`58.77%`** (`Apr 2020`)
    * Jharkhand Rural: **`55.10%`** (`May 2020`)
    * Tamil Nadu Rural: **`53.19%`** (`Apr 2020`)
  * **11 zero values (`0.00%`):** Puducherry (`7` rows), plus Assam (`1`), Chhattisgarh (`1`), Goa (`1`), and Sikkim (`1`).
  * **Extreme mean-vs-median gap in Puducherry:** Mean **`10.22%`** vs. Median **`1.23%`** (swinging from `0.00%` to `76.74%`).
  * **Pre-lockdown regional peaks (`5` regions peaked before April 2020):** Goa (`25.20%`, Nov 2019), Jammu & Kashmir (`24.06%`, Oct 2019), Chandigarh (`22.05%`, Nov 2019), Sikkim (`20.45%`, Mar 2020), and Assam (`11.17%`, Oct 2019).
  * **Sharp single-month dips during lockdown:** In the heatmap, Himachal Pradesh Rural/Urban average dropped to `2.4%` in `Apr 2020` before jumping to `37.8%` in `May 2020`, and Punjab fell to `2.4%` in `Apr 2020` before jumping to `30.6%` in `May 2020` *(consistent with temporary lockdown data-collection/survey disruptions or sharp labour-force exits, though the dataset alone cannot verify the exact cause)*.
* **Supporting results & graphs:**
  * `clean_dataset.py` (validation & outlier flags)
  * `plots/05_unemployment_distribution_histogram.png` (long right tail `>50%`)
  * `plots/06_regional_unemployment_boxplot.png` (coral outlier dots far outside regional boxes)
  * `plots/04_monthly_unemployment_heatmap.png`
* **Possible economic significance:** Keeping extreme outliers matters because deleting April–May 2020 spikes would hide the most important disruption in the dataset. At the same time, reading **medians alongside means** (and checking sample sizes) prevents small-state survey swings—like Puducherry's `0.0%` and `76.7%` readings—from distorting overall conclusions.

---

## 8. Important Economic and Social Observations

1. **Urban areas carried higher unemployment; Rural areas saw a sharper *relative* jump:**
   * **Actual numbers:** Overall, **Urban** averaged **`13.17%`** (median `9.97%`, std `11.17%`, max `76.74%`) vs. **Rural** **`10.32%`** (median `6.76%`, std `10.04%`, max `74.51%`).
   * **During `Mar–Jun 2020` vs. Pre-COVID:** Rural jumped **`8.09%` → `16.18%`** (`+8.09 pp`, **`+99.90%`**), while Urban jumped **`10.84%` → `19.28%`** (`+8.43 pp`, **`+77.79%`**). Urban peaked higher (`28.40%` in May 2020) than Rural (`21.75%` in April 2020).
   * **June 2020 convergence:** By June 2020, Urban (`11.98%`) and Rural (`11.83%`) were almost equal—meaning Rural stayed **`+3.73 pp`** above its Pre-COVID baseline vs. **`+1.14 pp`** for Urban.
   * **Graphs:** `plots/01_unemployment_over_time.png`, `plots/02_covid_period_comparison.png`.
   * **Significance:** Urban jobs in services, retail, and manufacturing rely heavily on open workplaces and customer footfall, explaining the steeper Urban peak (`28.40%`). However, Rural areas experienced nearly a doubling relative to their lower baseline—consistent with pressure on rural livelihoods and informal work (though migration itself is not measured in this dataset).

2. **Employment loss and workforce withdrawal moved together:**
   * Average `estimated_employed` dropped by **`-29.24%`** from Pre-COVID (`7,466,028`) to April 2020 (`5,283,320`), while LPR dropped by **`-8.75 pp`** (`43.89%` → `35.14%`).
   * By June 2020, average employment nearly returned to Pre-COVID (`7,387,009`), yet LPR (`40.55%`) remained **`-3.34 pp`** below Pre-COVID.
   * **Significance:** Policy makers need to track **both** the unemployment rate *and* labour participation/employment counts. A falling unemployment rate can look misleadingly positive if discouraged workers leave the job market instead of actually finding jobs.

3. **Two distinct policy challenges appear across India's states:**
   * **Chronic high-unemployment states** (e.g., Tripura `28.35%`, Haryana `26.28%`, Jharkhand `20.58%`, Bihar `18.92%`, Himachal Pradesh `18.54%`) need long-term job creation, industrial diversification, and skill development.
   * **Shock-vulnerable states** (e.g., Tamil Nadu, Karnataka, Telangana, Odisha, Puducherry) normally had low unemployment (`1.59%–4.66%` Pre-COVID) yet saw sharp `+100%` to `+2,000%+` jumps during lockdown—highlighting the value of short-term income protection and emergency safety nets during sudden economic shocks.

---

## Quick Reference Summary Table

| Topic | Key Verified Statistic | Main Supporting Chart / File |
| :--- | :--- | :--- |
| Overall distribution | Mean `11.79%`, Median `8.35%`, Std `10.72%`, Range `0.00%–76.74%` | `05_unemployment_distribution_histogram.png` |
| Highest average region | **Tripura (`28.35%`)**, followed by Haryana (`26.28%`) | `03_region_wise_comparison.png` |
| Lowest average region | **Meghalaya (`4.80%`)**, followed by Odisha (`5.66%`) | `03_region_wise_comparison.png` |
| Pre-COVID (`May 2019–Feb 2020`) | Mean **`9.51%`**, LPR `43.89%` (`n=536`) | `02_covid_period_comparison.png` |
| COVID window (`Mar–Jun 2020` only) | Mean **`17.77%`** (`+8.26 pp`, `+86.91%`), peak **`24.88%`** (`May 2020`) | `01_unemployment_over_time.png` |
| Post-COVID (`Jan 2022+`) | **No data in dataset** (`n=0`) | `02_covid_period_comparison.png` |
| June 2020 rebound check | `11.90%` (`+2.39 pp` vs. Pre-COVID; `18/27` regions still above) | `covid_impact_analysis.py` |
| Seasonal pattern check | **Unconfirmable** (`14` months total; only `May`/`Jun` repeat in lockdown) | `04_monthly_unemployment_heatmap.png` |
| Major outliers | `8` values `>50%` (Apr–May 2020); `11` values at `0.00%` | `06_regional_unemployment_boxplot.png` |
