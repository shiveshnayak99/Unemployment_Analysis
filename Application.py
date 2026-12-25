from pathlib import Path
import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

# =========================================================
# 1. Page Configuration & Consistent Colour Palette
# =========================================================
st.set_page_config(
    page_title="Unemployment Analysis with Python",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Palette matches the existing Matplotlib/Seaborn charts in plots/
NAVY = "#1F4E79"
CORAL = "#C84B31"
TEAL = "#2A9D8F"
SLATE = "#64748B"
LIGHT_BG = "#F8FAFC"
BORDER = "#E2E8F0"
CALLOUT_BG = "#FDF3F0"
INFO_BG = "#EFF6FF"

# Subtle, modern CSS for KPI cards, banners, and clean spacing
st.markdown(
    f"""
    <style>
        .block-container {{
            padding-top: 1.5rem;
            padding-bottom: 2.5rem;
        }}
        .hero-banner {{
            background: linear-gradient(135deg, {NAVY} 0%, #276296 100%);
            padding: 1.5rem 1.8rem;
            border-radius: 12px;
            color: #FFFFFF;
            margin-bottom: 1.25rem;
            border-left: 6px solid {CORAL};
        }}
        .hero-banner h1 {{
            margin: 0 0 0.35rem 0;
            font-size: 1.9rem;
            font-weight: 700;
            color: #FFFFFF;
        }}
        .hero-banner p {{
            margin: 0;
            font-size: 0.98rem;
            color: #E2E8F0;
            line-height: 1.5;
        }}
        .kpi-card {{
            background-color: {LIGHT_BG};
            border: 1px solid {BORDER};
            border-top: 4px solid {NAVY};
            border-radius: 10px;
            padding: 1rem 1.15rem;
            height: 100%;
        }}
        .kpi-card.coral {{
            border-top-color: {CORAL};
        }}
        .kpi-card.teal {{
            border-top-color: {TEAL};
        }}
        .kpi-label {{
            font-size: 0.80rem;
            font-weight: 600;
            text-transform: uppercase;
            letter-spacing: 0.04em;
            color: {SLATE};
            margin-bottom: 0.35rem;
        }}
        .kpi-value {{
            font-size: 1.75rem;
            font-weight: 700;
            color: {NAVY};
            line-height: 1.15;
            margin-bottom: 0.25rem;
        }}
        .kpi-card.coral .kpi-value {{
            color: {CORAL};
        }}
        .kpi-card.teal .kpi-value {{
            color: {TEAL};
        }}
        .kpi-sub {{
            font-size: 0.82rem;
            color: {SLATE};
        }}
        .callout-box {{
            background-color: {CALLOUT_BG};
            border-left: 4px solid {CORAL};
            border-radius: 6px;
            padding: 0.85rem 1.1rem;
            margin: 0.75rem 0 1rem 0;
            font-size: 0.92rem;
            color: #1F2937;
            line-height: 1.5;
        }}
        .info-box {{
            background-color: {INFO_BG};
            border-left: 4px solid {NAVY};
            border-radius: 6px;
            padding: 0.85rem 1.1rem;
            margin: 0.75rem 0 1rem 0;
            font-size: 0.92rem;
            color: #1F2937;
            line-height: 1.5;
        }}
        .finding-card {{
            background-color: #FFFFFF;
            border: 1px solid {BORDER};
            border-left: 4px solid {NAVY};
            border-radius: 8px;
            padding: 0.95rem 1.15rem;
            margin-bottom: 0.75rem;
        }}
        .finding-card h4 {{
            margin: 0 0 0.3rem 0;
            color: {NAVY};
            font-size: 1.02rem;
        }}
        .finding-card p {{
            margin: 0;
            font-size: 0.93rem;
            color: #334155;
            line-height: 1.5;
        }}
        .footer-note {{
            margin-top: 2rem;
            padding-top: 0.85rem;
            border-top: 1px solid {BORDER};
            font-size: 0.82rem;
            color: {SLATE};
            text-align: center;
        }}
    </style>
    """,
    unsafe_allow_html=True,
)


# =========================================================
# 2. Data Loading (Cached so Dashboard Stays Fast)
# =========================================================
BASE_DIR = Path(__file__).resolve().parent
CLEAN_DATA_PATH = BASE_DIR / "unemployment_cleaned.csv"
PLOTS_DIR = BASE_DIR / "plots"


@st.cache_data
def load_dataset(path: Path) -> pd.DataFrame:
    """Load the cleaned unemployment CSV and parse dates safely."""
    df = pd.read_csv(path, parse_dates=["date"])
    df["month_label"] = df["date"].dt.strftime("%b %Y")
    return df


if not CLEAN_DATA_PATH.exists():
    st.error(
        f"Dataset not found at `{CLEAN_DATA_PATH}`. "
        "Please run `python clean_dataset.py` first to create `unemployment_cleaned.csv`."
    )
    st.stop()

df_all = load_dataset(CLEAN_DATA_PATH)
all_regions = sorted(df_all["region"].unique().tolist())
all_dates = sorted(df_all["date"].unique())
date_labels = [d.strftime("%b %Y") for d in all_dates]
label_to_date = dict(zip(date_labels, all_dates))


# Helper function to render clean KPI cards
def render_kpi(label: str, value: str, subtitle: str = "", accent: str = ""):
    cls = f"kpi-card {accent}".strip()
    st.markdown(
        f"""
        <div class="{cls}">
            <div class="kpi-label">{label}</div>
            <div class="kpi-value">{value}</div>
            <div class="kpi-sub">{subtitle}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def style_plotly_layout(fig: go.Figure, height: int = 430) -> go.Figure:
    """Apply consistent, clean styling to every Plotly figure."""
    fig.update_layout(
        height=height,
        template="plotly_white",
        font=dict(family="Segoe UI, Calibri, Arial, sans-serif", size=12, color="#1F2937"),
        title=dict(font=dict(size=16, color=NAVY), x=0, xanchor="left"),
        margin=dict(l=40, r=25, t=60, b=45),
        hoverlabel=dict(bgcolor="white", font_size=12, bordercolor=BORDER),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1,
            bgcolor="rgba(255,255,255,0.85)",
        ),
    )
    return fig


# =========================================================
# 3. Sidebar Navigation & Interactive Filters
# =========================================================
with st.sidebar:
    st.markdown(f"## 📊 Unemployment Dashboard")
    st.caption("India Monthly Analysis • May 2019 – Jun 2020")
    st.markdown("---")

    page = st.radio(
        "Navigate to Section",
        [
            "Overview & KPIs",
            "Unemployment Trends",
            "COVID-19 Impact Analysis",
            "Regional Analysis",
            "Key Findings",
        ],
        index=0,
    )

    st.markdown("---")
    st.markdown("### Filters")

    selected_area = st.radio(
        "Area (Geographic Type)",
        ["All", "Rural", "Urban"],
        horizontal=True,
    )

    start_lbl, end_lbl = st.select_slider(
        "Date Range",
        options=date_labels,
        value=(date_labels[0], date_labels[-1]),
    )
    start_date = label_to_date[start_lbl]
    end_date = label_to_date[end_lbl]

    selected_regions = st.multiselect(
        "Regions (States / UTs)",
        options=all_regions,
        default=all_regions,
        help="Remove or select specific states/UTs to filter the dashboard.",
    )

    st.markdown("---")
    st.caption(
        "Note: COVID-19 period comparison uses the full May 2019 – Jun 2020 date range "
        "while respecting your Area and Region filters."
    )

# Build filtered DataFrame for general views
if not selected_regions:
    st.warning("Please select at least one region from the sidebar to display the dashboard.")
    st.stop()

mask_area_region = df_all["region"].isin(selected_regions)
if selected_area != "All":
    mask_area_region &= df_all["area"] == selected_area

df_ar = df_all[mask_area_region].copy()  # Filtered by Area + Region (all dates)
df_filtered = df_ar[(df_ar["date"] >= start_date) & (df_ar["date"] <= end_date)].copy()

if df_filtered.empty:
    st.warning("No records match your current filter selection. Please widen the date range or region list.")
    st.stop()

with st.sidebar:
    st.info(
        f"Showing **{len(df_filtered):,}** of **{len(df_all):,}** records\n\n"
        f"**{df_filtered['region'].nunique()}** region(s) • **{start_lbl} – {end_lbl}**"
    )


# =========================================================
# 4. Page Content
# =========================================================

# ---------------------------------------------------------
# PAGE 1: OVERVIEW & KPIs
# ---------------------------------------------------------
if page == "Overview & KPIs":
    st.markdown(
        """
        <div class="hero-banner">
            <h1>Unemployment Analysis with Python</h1>
            <p>
                Interactive analytics dashboard exploring monthly unemployment rates, regional disparities,
                and early COVID-19 lockdown impacts across Indian states and union territories
                (May 2019 – June 2020).
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Calculate KPIs dynamically with NumPy from filtered data
    rates = df_filtered["estimated_unemployment_rate_pct"].to_numpy()
    avg_rate = float(np.mean(rates))
    med_rate = float(np.median(rates))
    max_rate = float(np.max(rates))
    min_rate = float(np.min(rates))
    n_reg_sel = int(df_filtered["region"].nunique())

    max_row = df_filtered.loc[df_filtered["estimated_unemployment_rate_pct"].idxmax()]
    min_count = int((rates == min_rate).sum())

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        render_kpi("Average Unemployment", f"{avg_rate:.2f}%", f"Median: {med_rate:.2f}%")
    with c2:
        render_kpi(
            "Maximum Unemployment",
            f"{max_rate:.2f}%",
            f"{max_row['region']} ({max_row['area']}, {max_row['date'].strftime('%b %Y')})",
            accent="coral",
        )
    with c3:
        render_kpi(
            "Minimum Unemployment",
            f"{min_rate:.2f}%",
            f"{min_count} matching record(s)",
            accent="teal",
        )
    with c4:
        render_kpi(
            "Regions Included",
            f"{n_reg_sel}",
            f"{len(df_filtered):,} total observations ({df_filtered['date'].nunique()} months)",
        )

    st.markdown(
        """
        <div class="callout-box">
            <strong>Data Coverage Notice:</strong> The cleaned dataset (<code>unemployment_cleaned.csv</code>)
            contains <strong>740 observations</strong> across <strong>28 states and union territories</strong>,
            spanning <strong>2019-05-31 to 2020-06-30 (14 consecutive months)</strong>.
            Data for <strong>July 2020 – December 2021</strong> and <strong>January 2022 onwards</strong>
            are not present in this dataset, so full post-COVID recovery and multi-year seasonality
            cannot be measured here.
        </div>
        """,
        unsafe_allow_html=True,
    )

    col_left, col_right = st.columns([1.45, 1])
    with col_left:
        st.subheader("Quick Timeline Preview")
        m_prev = (
            df_filtered.groupby("date", as_index=False)["estimated_unemployment_rate_pct"]
            .mean()
            .sort_values("date")
        )
        fig_prev = px.line(
            m_prev,
            x="date",
            y="estimated_unemployment_rate_pct",
            markers=True,
            title="Average Unemployment Rate Over Time (%)",
            labels={"date": "Month", "estimated_unemployment_rate_pct": "Mean Unemployment Rate (%)"},
            color_discrete_sequence=[NAVY],
        )
        fig_prev.update_traces(line=dict(width=3), marker=dict(size=7))
        fig_prev.update_xaxes(tickformat="%b %Y")
        fig_prev.update_yaxes(ticksuffix="%", rangemode="tozero")
        style_plotly_layout(fig_prev, height=340)
        st.plotly_chart(fig_prev, width="stretch")

    with col_right:
        st.subheader("Dataset Information")
        info_df = pd.DataFrame(
            {
                "Property": [
                    "Source File",
                    "Cleaned Rows × Columns",
                    "Date Range (Full)",
                    "Reporting Frequency",
                    "Geographic Split (Full)",
                    "Missing Values",
                    "Duplicate Records",
                ],
                "Value": [
                    "unemployment_cleaned.csv",
                    f"{len(df_all):,} × {len(df_all.columns) - 1}",
                    "2019-05-31 to 2020-06-30",
                    "Monthly (unified)",
                    "Rural (359) | Urban (381)",
                    "0 (28 blank rows removed)",
                    "0 (among real records)",
                ],
            }
        )
        st.dataframe(info_df, hide_index=True, width="stretch")
        st.caption(
            "Averages shown across this dashboard are unweighted means of available monthly regional records."
        )

    with st.expander("Explore Filtered Dataset & Download CSV"):
        display_cols = [
            "region",
            "date",
            "area",
            "frequency",
            "estimated_unemployment_rate_pct",
            "estimated_employed",
            "estimated_labour_participation_rate_pct",
        ]
        st.dataframe(
            df_filtered[display_cols].sort_values(["date", "region", "area"]),
            hide_index=True,
            width="stretch",
        )
        csv_bytes = df_filtered[display_cols].to_csv(index=False).encode("utf-8")
        st.download_button(
            label="Download Filtered Data as CSV",
            data=csv_bytes,
            file_name="unemployment_filtered.csv",
            mime="text/csv",
        )


# ---------------------------------------------------------
# PAGE 2: UNEMPLOYMENT TRENDS
# ---------------------------------------------------------
elif page == "Unemployment Trends":
    st.title("Unemployment Trends")
    st.caption(
        "Interactive monthly timeline, heatmap, and distribution based on your sidebar filters."
    )

    # 1. Interactive Line Chart (Overall + Rural/Urban when Area == All)
    fig_line = go.Figure()
    overall_m = (
        df_filtered.groupby("date", as_index=False)["estimated_unemployment_rate_pct"]
        .mean()
        .sort_values("date")
    )
    fig_line.add_trace(
        go.Scatter(
            x=overall_m["date"],
            y=overall_m["estimated_unemployment_rate_pct"].round(2),
            mode="lines+markers",
            name="Overall Average" if selected_area == "All" else f"{selected_area} Average",
            line=dict(color=NAVY, width=3),
            marker=dict(size=7),
            hovertemplate="%{x|%b %Y}: <b>%{y:.2f}%</b><extra></extra>",
        )
    )

    if selected_area == "All":
        for area_name, color in [("Urban", CORAL), ("Rural", TEAL)]:
            sub_m = (
                df_filtered[df_filtered["area"] == area_name]
                .groupby("date", as_index=False)["estimated_unemployment_rate_pct"]
                .mean()
                .sort_values("date")
            )
            if not sub_m.empty:
                fig_line.add_trace(
                    go.Scatter(
                        x=sub_m["date"],
                        y=sub_m["estimated_unemployment_rate_pct"].round(2),
                        mode="lines+markers",
                        name=f"{area_name} Average",
                        line=dict(color=color, width=2, dash="dash"),
                        marker=dict(size=5),
                        hovertemplate=f"{area_name} (%{{x|%b %Y}}): <b>%{{y:.2f}}%</b><extra></extra>",
                    )
                )

    # Shade COVID window if inside selected date range
    if end_date >= pd.Timestamp("2020-03-01") and start_date <= pd.Timestamp("2020-06-30"):
        x0 = max(start_date, pd.Timestamp("2020-03-15"))
        x1 = min(end_date, pd.Timestamp("2020-06-30"))
        fig_line.add_vrect(
            x0=x0,
            x1=x1,
            fillcolor=CORAL,
            opacity=0.08,
            line_width=0,
            annotation_text="COVID window (Mar–Jun 2020)",
            annotation_position="top left",
            annotation_font=dict(size=11, color=CORAL),
        )

    fig_line.update_layout(
        title="Monthly Average Unemployment Rate (%)",
        xaxis_title="Month",
        yaxis_title="Unemployment Rate (%)",
    )
    fig_line.update_xaxes(tickformat="%b %Y")
    fig_line.update_yaxes(ticksuffix="%", rangemode="tozero")
    style_plotly_layout(fig_line, height=440)
    st.plotly_chart(fig_line, width="stretch")

    # 2. Distribution Histogram + Monthly Summary Table side by side
    col1, col2 = st.columns([1.05, 1])
    with col1:
        rates_f = df_filtered["estimated_unemployment_rate_pct"]
        f_mean = float(rates_f.mean())
        f_med = float(rates_f.median())
        fig_hist = px.histogram(
            df_filtered,
            x="estimated_unemployment_rate_pct",
            nbins=28,
            title="Distribution of Unemployment Rates",
            labels={"estimated_unemployment_rate_pct": "Unemployment Rate (%)", "count": "Records"},
            color_discrete_sequence=[NAVY],
            opacity=0.80,
        )
        fig_hist.add_vline(
            x=f_med, line_dash="dash", line_color=TEAL, line_width=2,
            annotation_text=f"Median: {f_med:.2f}%", annotation_position="top left",
            annotation_font=dict(color=TEAL),
        )
        fig_hist.add_vline(
            x=f_mean, line_dash="dash", line_color=CORAL, line_width=2,
            annotation_text=f"Mean: {f_mean:.2f}%", annotation_position="top right",
            annotation_font=dict(color=CORAL),
        )
        fig_hist.update_layout(yaxis_title="Number of Records")
        fig_hist.update_xaxes(ticksuffix="%")
        style_plotly_layout(fig_hist, height=390)
        st.plotly_chart(fig_hist, width="stretch")

    with col2:
        st.markdown("#### Monthly Summary Table")
        monthly_tbl = (
            df_filtered.groupby("date", as_index=False)
            .agg(
                Records=("estimated_unemployment_rate_pct", "count"),
                Mean_Pct=("estimated_unemployment_rate_pct", "mean"),
                Median_Pct=("estimated_unemployment_rate_pct", "median"),
                Max_Pct=("estimated_unemployment_rate_pct", "max"),
                Mean_LPR_Pct=("estimated_labour_participation_rate_pct", "mean"),
            )
            .sort_values("date")
        )
        monthly_tbl["Month"] = monthly_tbl["date"].dt.strftime("%b %Y")
        monthly_tbl = monthly_tbl[
            ["Month", "Records", "Mean_Pct", "Median_Pct", "Max_Pct", "Mean_LPR_Pct"]
        ].rename(
            columns={
                "Mean_Pct": "Mean (%)",
                "Median_Pct": "Median (%)",
                "Max_Pct": "Max (%)",
                "Mean_LPR_Pct": "Mean LPR (%)",
            }
        )
        for col in ["Mean (%)", "Median (%)", "Max (%)", "Mean LPR (%)"]:
            monthly_tbl[col] = monthly_tbl[col].round(2)
        st.dataframe(monthly_tbl, hide_index=True, width="stretch", height=330)

    # 3. Interactive Region × Month Heatmap
    st.subheader("Monthly Unemployment Heatmap by Region")
    hm_dates = sorted(df_filtered["date"].unique())
    hm_labels = [d.strftime("%b %Y") for d in hm_dates]
    reg_order = (
        df_filtered.groupby("region")["estimated_unemployment_rate_pct"]
        .mean()
        .sort_values(ascending=False)
        .index.tolist()
    )
    hm_piv = (
        df_filtered.pivot_table(
            index="region",
            columns="month_label",
            values="estimated_unemployment_rate_pct",
            aggfunc="mean",
        )
        .reindex(index=reg_order, columns=hm_labels)
        .round(1)
    )
    fig_hm = px.imshow(
        hm_piv,
        color_continuous_scale="YlOrRd",
        aspect="auto",
        text_auto=".1f",
        labels=dict(x="Month", y="Region", color="Rate (%)"),
        title="Monthly Average Unemployment Rate (%) — Blank Cells = No Data Reported",
    )
    hm_height = max(360, 26 * len(reg_order) + 120)
    style_plotly_layout(fig_hm, height=hm_height)
    fig_hm.update_layout(margin=dict(l=120, r=25, t=60, b=60))
    st.plotly_chart(fig_hm, width="stretch")

    st.markdown(
        """
        <div class="info-box">
            <strong>Seasonality Note:</strong> With only 14 consecutive months in the dataset
            (and the only repeated calendar months—May and June—falling during the 2020 lockdown),
            true multi-year seasonal unemployment cycles cannot be confirmed from this data alone.
        </div>
        """,
        unsafe_allow_html=True,
    )


# ---------------------------------------------------------
# PAGE 3: COVID-19 IMPACT ANALYSIS
# ---------------------------------------------------------
elif page == "COVID-19 Impact Analysis":
    st.title("COVID-19 Impact Analysis")
    st.caption(
        f"Area filter: **{selected_area}** • Regions selected: **{len(selected_regions)}** "
        "(Uses full May 2019 – June 2020 dates for accurate period comparison.)"
    )

    st.markdown(
        """
        <div class="callout-box">
            <strong>Important Period-Coverage Disclosure:</strong><br>
            • <strong>Pre-COVID (Before Mar 2020):</strong> Complete in dataset — <em>May 2019 – Feb 2020 (10 months)</em>.<br>
            • <strong>During-COVID (Mar 2020 – Dec 2021):</strong> <em>Partial only</em> — <strong>March – June 2020 (4 of 22 months)</strong>.<br>
            • <strong>Post-COVID (Jan 2022 onwards):</strong> <strong>0 records — not available in dataset.</strong>
        </div>
        """,
        unsafe_allow_html=True,
    )

    pre_df = df_ar[df_ar["date"] < pd.Timestamp("2020-03-01")]
    cov_df = df_ar[(df_ar["date"] >= pd.Timestamp("2020-03-01")) & (df_ar["date"] <= pd.Timestamp("2021-12-31"))]
    jun_df = df_ar[df_ar["date"] == pd.Timestamp("2020-06-30")]

    pre_mean = float(pre_df["estimated_unemployment_rate_pct"].mean()) if not pre_df.empty else np.nan
    cov_mean = float(cov_df["estimated_unemployment_rate_pct"].mean()) if not cov_df.empty else np.nan
    pre_lpr = float(pre_df["estimated_labour_participation_rate_pct"].mean()) if not pre_df.empty else np.nan
    cov_lpr = float(cov_df["estimated_labour_participation_rate_pct"].mean()) if not cov_df.empty else np.nan

    pp_diff = cov_mean - pre_mean if np.isfinite(pre_mean) and np.isfinite(cov_mean) else np.nan
    pct_diff = (pp_diff / pre_mean) * 100 if np.isfinite(pp_diff) and pre_mean != 0 else np.nan

    # KPI Row for the 3 requested periods
    k1, k2, k3, k4 = st.columns(4)
    with k1:
        render_kpi(
            "Pre-COVID Mean",
            f"{pre_mean:.2f}%" if np.isfinite(pre_mean) else "N/A",
            f"May 2019 – Feb 2020 (n={len(pre_df)})",
        )
    with k2:
        render_kpi(
            "During-COVID Mean*",
            f"{cov_mean:.2f}%" if np.isfinite(cov_mean) else "N/A",
            f"Mar – Jun 2020 only (n={len(cov_df)})",
            accent="coral",
        )
    with k3:
        render_kpi(
            "Change (Pre → COVID*)",
            f"{pp_diff:+.2f} pp" if np.isfinite(pp_diff) else "N/A",
            f"Relative change: {pct_diff:+.2f}%" if np.isfinite(pct_diff) else "Insufficient baseline",
            accent="coral",
        )
    with k4:
        render_kpi(
            "Post-COVID (Jan 2022+)",
            "No Data",
            "0 records after June 2020",
            accent="teal",
        )

    st.markdown("")
    col_l, col_r = st.columns([1.1, 1])

    with col_l:
        period_labels = [
            "Pre-COVID\n(May 2019–Feb 2020)",
            "During-COVID*\n(Mar–Jun 2020)",
            "Post-COVID\n(Jan 2022+)",
        ]
        period_vals = [
            round(pre_mean, 2) if np.isfinite(pre_mean) else 0,
            round(cov_mean, 2) if np.isfinite(cov_mean) else 0,
            0,
        ]
        period_text = [
            f"{pre_mean:.2f}%" if np.isfinite(pre_mean) else "N/A",
            f"{cov_mean:.2f}%" if np.isfinite(cov_mean) else "N/A",
            "No Data",
        ]
        fig_p = go.Figure(
            data=[
                go.Bar(
                    x=period_labels,
                    y=period_vals,
                    marker_color=[NAVY, CORAL, "#CBD5E1"],
                    text=period_text,
                    textposition="outside",
                    hovertemplate="%{x}: <b>%{text}</b><extra></extra>",
                )
            ]
        )
        max_y = max(period_vals + [10]) * 1.25
        fig_p.update_layout(
            title="Overall Average by Requested Period",
            yaxis_title="Mean Unemployment Rate (%)",
        )
        fig_p.update_yaxes(range=[0, max_y], ticksuffix="%")
        style_plotly_layout(fig_p, height=400)
        st.plotly_chart(fig_p, width="stretch")

    with col_r:
        if selected_area == "All":
            area_rows = []
            for a in ["Rural", "Urban"]:
                ap = pre_df[pre_df["area"] == a]["estimated_unemployment_rate_pct"].mean()
                ac = cov_df[cov_df["area"] == a]["estimated_unemployment_rate_pct"].mean()
                area_rows.append({"Area": a, "Period": "Pre-COVID", "Mean (%)": round(ap, 2)})
                area_rows.append({"Area": a, "Period": "COVID* (Mar–Jun 2020)", "Mean (%)": round(ac, 2)})
            area_cmp_df = pd.DataFrame(area_rows)
            fig_ru = px.bar(
                area_cmp_df,
                x="Area",
                y="Mean (%)",
                color="Period",
                barmode="group",
                text_auto=".2f",
                title="Rural vs. Urban: Pre-COVID vs. Mar–Jun 2020",
                color_discrete_map={"Pre-COVID": NAVY, "COVID* (Mar–Jun 2020)": CORAL},
            )
            fig_ru.update_traces(textposition="outside")
            fig_ru.update_yaxes(range=[0, max(area_cmp_df["Mean (%)"].fillna(0).max(), 10) * 1.25], ticksuffix="%")
            style_plotly_layout(fig_ru, height=400)
            st.plotly_chart(fig_ru, width="stretch")
        else:
            cm_bar = (
                cov_df.groupby("date", as_index=False)["estimated_unemployment_rate_pct"]
                .mean()
                .sort_values("date")
            )
            cm_bar["Month"] = cm_bar["date"].dt.strftime("%b %Y")
            fig_cm = px.bar(
                cm_bar,
                x="Month",
                y="estimated_unemployment_rate_pct",
                text_auto=".2f",
                title=f"{selected_area}: Inside Mar–Jun 2020",
                labels={"estimated_unemployment_rate_pct": "Mean Unemployment Rate (%)"},
                color_discrete_sequence=[CORAL],
            )
            if np.isfinite(pre_mean):
                fig_cm.add_hline(
                    y=pre_mean, line_dash="dash", line_color=NAVY,
                    annotation_text=f"Pre-COVID: {pre_mean:.2f}%",
                )
            fig_cm.update_traces(textposition="outside")
            fig_cm.update_yaxes(range=[0, max(cm_bar["estimated_unemployment_rate_pct"].max(), pre_mean if np.isfinite(pre_mean) else 10) * 1.25], ticksuffix="%")
            style_plotly_layout(fig_cm, height=400)
            st.plotly_chart(fig_cm, width="stretch")

    # Inside Mar–Jun 2020 breakdown table
    st.subheader("Month-by-Month Breakdown Inside the Available COVID Period (Mar–Jun 2020)")
    cm_tbl = (
        cov_df.groupby("date", as_index=False)
        .agg(
            Records=("estimated_unemployment_rate_pct", "count"),
            Mean_Pct=("estimated_unemployment_rate_pct", "mean"),
            Median_Pct=("estimated_unemployment_rate_pct", "median"),
            Mean_LPR=("estimated_labour_participation_rate_pct", "mean"),
            Mean_Employed=("estimated_employed", "mean"),
        )
        .sort_values("date")
    )
    cm_tbl["Month"] = cm_tbl["date"].dt.strftime("%b %Y")
    if np.isfinite(pre_mean) and pre_mean != 0:
        cm_tbl["vs Pre-COVID (pp)"] = (cm_tbl["Mean_Pct"] - pre_mean).round(2)
        cm_tbl["vs Pre-COVID (%)"] = (((cm_tbl["Mean_Pct"] - pre_mean) / pre_mean) * 100).round(2)
    cm_tbl["Mean (%)"] = cm_tbl["Mean_Pct"].round(2)
    cm_tbl["Median (%)"] = cm_tbl["Median_Pct"].round(2)
    cm_tbl["Mean LPR (%)"] = cm_tbl["Mean_LPR"].round(2)
    cm_tbl["Mean Employed"] = cm_tbl["Mean_Employed"].round(0).astype(int).map("{:,}".format)
    cols_show = ["Month", "Records", "Mean (%)", "Median (%)"]
    if "vs Pre-COVID (pp)" in cm_tbl.columns:
        cols_show += ["vs Pre-COVID (pp)", "vs Pre-COVID (%)"]
    cols_show += ["Mean LPR (%)", "Mean Employed"]
    st.dataframe(cm_tbl[cols_show], hide_index=True, width="stretch")

    if np.isfinite(pre_lpr) and np.isfinite(cov_lpr):
        st.caption(
            f"Labour Participation Rate moved from **{pre_lpr:.2f}%** (Pre-COVID) to **{cov_lpr:.2f}%** "
            f"(Mar–Jun 2020, **{cov_lpr - pre_lpr:+.2f} pp**). Falling participation indicates workers temporarily "
            "stopped searching, so headline unemployment alone can understate total work disruption."
        )

    # Region-wise Pre vs COVID table
    st.subheader("Regional COVID-19 Change Table (Sorted by Largest Increase in pp)")
    rp = pre_df.groupby("region")["estimated_unemployment_rate_pct"].agg(Pre_n="count", Pre_Mean="mean")
    rc = cov_df.groupby("region")["estimated_unemployment_rate_pct"].agg(COVID_n="count", COVID_Mean="mean")
    rj = jun_df.groupby("region")["estimated_unemployment_rate_pct"].mean().rename("June_2020")
    rcmp = rp.join(rc, how="outer").join(rj, how="outer")
    rcmp["Change_pp"] = rcmp["COVID_Mean"] - rcmp["Pre_Mean"]
    rcmp["Rel_Change_Pct"] = (rcmp["Change_pp"] / rcmp["Pre_Mean"]) * 100
    rcmp["June_vs_Pre_pp"] = rcmp["June_2020"] - rcmp["Pre_Mean"]
    rcmp = rcmp.sort_values("Change_pp", ascending=False).round(2).reset_index()
    rcmp["Post-COVID (2022+)"] = "No Data"
    rcmp = rcmp.rename(
        columns={
            "region": "Region",
            "Pre_n": "Pre n",
            "Pre_Mean": "Pre-COVID (%)",
            "COVID_n": "COVID n",
            "COVID_Mean": "Mar–Jun 2020 (%)",
            "Change_pp": "Change (pp)",
            "Rel_Change_Pct": "Rel. Change (%)",
            "June_2020": "Jun 2020 (%)",
            "June_vs_Pre_pp": "Jun − Pre (pp)",
        }
    )
    st.dataframe(rcmp, hide_index=True, width="stretch", height=400)

    st.markdown(
        """
        <div class="callout-box">
            <strong>Caution on Cause &amp; Effect:</strong> The April–May 2020 spike coincides strongly with
            India's nationwide lockdown, suggesting a clear timing association. However, because this observational
            dataset lacks control variables (policy stringency, sector mix, weather, migration) and four regions
            showed lower averages in Mar–Jun 2020 than Pre-COVID, we cannot claim COVID-19 caused every observed
            regional shift.
        </div>
        """,
        unsafe_allow_html=True,
    )


# ---------------------------------------------------------
# PAGE 4: REGIONAL ANALYSIS
# ---------------------------------------------------------
elif page == "Regional Analysis":
    st.title("Regional Analysis")
    st.caption("Compare average unemployment, peak spikes, medians, and spread across selected regions.")

    reg_stats = (
        df_filtered.groupby("region", as_index=False)["estimated_unemployment_rate_pct"]
        .agg(
            Mean="mean",
            Median="median",
            Min="min",
            Max="max",
            Std_Dev="std",
            Records="count",
        )
        .sort_values("Mean", ascending=False)
    )
    overall_mean = float(df_filtered["estimated_unemployment_rate_pct"].mean())
    hi_reg = reg_stats.iloc[0]
    lo_reg = reg_stats.iloc[-1]
    peak_idx = df_filtered["estimated_unemployment_rate_pct"].idxmax()
    peak_r = df_filtered.loc[peak_idx]
    lo_med_reg = reg_stats.sort_values("Median", ascending=True).iloc[0]

    r1, r2, r3, r4 = st.columns(4)
    with r1:
        render_kpi("Highest Average Region", hi_reg["region"], f"Mean: {hi_reg['Mean']:.2f}%", accent="coral")
    with r2:
        render_kpi("Lowest Average Region", lo_reg["region"], f"Mean: {lo_reg['Mean']:.2f}%", accent="teal")
    with r3:
        render_kpi(
            "Highest Single Peak",
            f"{peak_r['estimated_unemployment_rate_pct']:.2f}%",
            f"{peak_r['region']} ({peak_r['area']}, {peak_r['date'].strftime('%b %Y')})",
            accent="coral",
        )
    with r4:
        render_kpi("Lowest Median Region", lo_med_reg["region"], f"Median: {lo_med_reg['Median']:.2f}%", accent="teal")

    st.markdown("")
    # Horizontal bar chart sorted highest -> lowest
    bar_df = reg_stats.sort_values("Mean", ascending=True).copy()
    bar_df["Group"] = np.where(
        bar_df["Mean"] > overall_mean,
        f"Above Mean ({overall_mean:.2f}%)",
        f"At/Below Mean ({overall_mean:.2f}%)",
    )
    fig_bar = px.bar(
        bar_df,
        x="Mean",
        y="region",
        orientation="h",
        color="Group",
        text=bar_df["Mean"].map(lambda v: f"{v:.2f}%"),
        color_discrete_map={
            f"Above Mean ({overall_mean:.2f}%)": CORAL,
            f"At/Below Mean ({overall_mean:.2f}%)": NAVY,
        },
        labels={"Mean": "Average Unemployment Rate (%)", "region": "Region"},
        title="Average Unemployment Rate by Region",
    )
    fig_bar.add_vline(x=overall_mean, line_dash="dash", line_color="#374151", line_width=1.5)
    fig_bar.update_traces(textposition="outside")
    fig_bar.update_xaxes(ticksuffix="%", range=[0, max(bar_df["Mean"].max() * 1.18, 10)])
    bar_h = max(380, 26 * len(bar_df) + 120)
    style_plotly_layout(fig_bar, height=bar_h)
    fig_bar.update_layout(margin=dict(l=130, r=35, t=65, b=45))
    st.plotly_chart(fig_bar, width="stretch")

    # Box plot sorted by median descending
    st.subheader("Regional Unemployment Distribution (Box Plot)")
    med_order = reg_stats.sort_values("Median", ascending=False)["region"].tolist()
    fig_box = px.box(
        df_filtered,
        x="estimated_unemployment_rate_pct",
        y="region",
        orientation="h",
        category_orders={"region": med_order},
        points="outliers",
        color_discrete_sequence=[NAVY],
        labels={"estimated_unemployment_rate_pct": "Unemployment Rate (%)", "region": "Region"},
        title="Spread, Medians, and Outliers by Region (Sorted by Median)",
    )
    fig_box.update_traces(fillcolor="#CFE2F3", marker=dict(color=CORAL, size=5))
    fig_box.update_xaxes(ticksuffix="%")
    style_plotly_layout(fig_box, height=max(400, 26 * len(med_order) + 120))
    fig_box.update_layout(margin=dict(l=130, r=25, t=60, b=45))
    st.plotly_chart(fig_box, width="stretch")

    st.subheader("Regional Summary Table")
    tbl_show = reg_stats.rename(
        columns={
            "region": "Region",
            "Mean": "Mean (%)",
            "Median": "Median (%)",
            "Min": "Min (%)",
            "Max": "Max (%)",
            "Std_Dev": "Std. Dev. (%)",
        }
    )
    for col in ["Mean (%)", "Median (%)", "Min (%)", "Max (%)", "Std. Dev. (%)"]:
        tbl_show[col] = tbl_show[col].round(2)
    st.dataframe(tbl_show, hide_index=True, width="stretch", height=400)


# ---------------------------------------------------------
# PAGE 5: KEY FINDINGS
# ---------------------------------------------------------
elif page == "Key Findings":
    st.title("Key Findings")
    st.caption("Verified insights drawn directly from unemployment_cleaned.csv and your completed project scripts.")

    findings = [
        (
            "1. Overall Distribution Is Uneven & Right-Skewed",
            "Across all 740 cleaned records, unemployment averaged <b>11.79%</b> while the median was "
            "<b>8.35%</b> (standard deviation: <b>10.72%</b>, range: <b>0.00%–76.74%</b>). Eight extreme "
            "lockdown readings above 50% pull the mean upward, making medians essential alongside averages.",
        ),
        (
            "2. Chronically High vs. Shock-Driven Regions",
            "<b>Tripura (28.35%)</b>, <b>Haryana (26.28%)</b>, <b>Jharkhand (20.58%)</b>, <b>Bihar (18.92%)</b>, "
            "and <b>Himachal Pradesh (18.54%)</b> had the highest 14-month averages. <b>Meghalaya (4.80%)</b>, "
            "<b>Odisha (5.66%)</b>, <b>Assam (6.43%)</b>, <b>Uttarakhand (6.58%)</b>, and <b>Gujarat (6.66%)</b> "
            "had the lowest. By contrast, <b>Puducherry</b> had the lowest median (<b>1.23%</b>) yet the single "
            "highest peak (<b>76.74%</b>, Urban, Apr 2020).",
        ),
        (
            "3. Acute April–May 2020 Spike (Partial COVID Window)",
            "Mean unemployment rose from <b>9.51%</b> Pre-COVID (May 2019–Feb 2020) to <b>17.77%</b> across the "
            "four available COVID months (Mar–Jun 2020; <b>+8.26 pp</b>, <b>+86.91%</b> relative), peaking at "
            "<b>24.88%</b> in May 2020. Overall, <b>23 of 28 regions</b> recorded their highest rate during April–June 2020.",
        ),
        (
            "4. Falling Labour Participation Masked Deeper Disruption",
            "In April 2020, mean Labour Participation Rate dropped from <b>43.89%</b> (Pre-COVID) to <b>35.14%</b> "
            "(<b>-8.75 pp</b>), while average employed headcount fell <b>-29.24%</b> (7,466,028 → 5,283,320). "
            "Workers temporarily leaving the job market can keep headline unemployment lower than true job loss.",
        ),
        (
            "5. Pre-COVID vs. Post-COVID & Short-Term June 2020 Rebound",
            "Full post-COVID recovery (<b>Jan 2022+</b>) <b>cannot be measured</b> because the dataset ends on "
            "<b>2020-06-30</b>. In June 2020, average unemployment fell sharply from 24.26% (Apr–May) to "
            "<b>11.90%</b>—still <b>+2.39 pp (+25.18%)</b> above Pre-COVID—with <b>18 of 27</b> reported regions "
            "still above their Pre-COVID baseline (Goa missing in June 2020).",
        ),
        (
            "6. Urban vs. Rural Contrast",
            "Overall, <b>Urban</b> averaged <b>13.17%</b> (peak monthly avg. <b>28.40%</b> in May 2020) vs. "
            "<b>Rural</b> at <b>10.32%</b> (peak <b>21.75%</b> in April 2020). Relative to Pre-COVID, Rural saw "
            "a steeper jump (<b>+99.90%</b> vs. Urban <b>+77.79%</b>), and both converged near <b>11.9%</b> in June 2020.",
        ),
        (
            "7. Seasonality & Outlier Limitations",
            "True multi-year seasonal cycles <b>cannot be confirmed</b> from 14 months of data (only May and June "
            "repeat, both during the 2020 lockdown). Additionally, 11 zero-percent readings and sharp single-month "
            "dips (2.4% in Himachal Pradesh and Punjab in April 2020) highlight reporting and small-sample sensitivities.",
        ),
    ]
    for title, body in findings:
        st.markdown(
            f"""
            <div class="finding-card">
                <h4>{title}</h4>
                <p>{body}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    # Showcase existing Matplotlib/Seaborn charts saved in plots/
    if PLOTS_DIR.exists():
        plot_files = sorted(PLOTS_DIR.glob("*.png"))
        if plot_files:
            with st.expander("View Saved Matplotlib & Seaborn Project Plots (plots/)"):
                cols = st.columns(2)
                for i, p_file in enumerate(plot_files):
                    with cols[i % 2]:
                        st.image(str(p_file), caption=p_file.name, width="stretch")


# =========================================================
# 5. Footer
# =========================================================
st.markdown(
    """
    <div class="footer-note">
        Unemployment Analysis with Python • Built with Streamlit, Pandas, Plotly &amp; NumPy •
        Source: <code>unemployment_cleaned.csv</code> (May 2019 – June 2020, n = 740)
    </div>
    """,
    unsafe_allow_html=True,
)
