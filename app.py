import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="DefenseIQ NY",
    page_icon="⚖️",
    layout="wide"
)

st.title("⚖️ DefenseIQ NY")
st.subheader("A Data-Driven Criminal Defense Intelligence Platform")

st.write(
    "Explore New York criminal justice data through "
    "interactive statistics and visualizations."
)

@st.cache_data
def load_data():
    return pd.read_csv("DefenseIQ_NY_2025_app_small.csv")

df = load_data()

# Sidebar filters
st.sidebar.header("Data Filters")

regions = st.sidebar.multiselect(
    "Region",
    sorted(df["Region"].dropna().unique()),
    default=sorted(df["Region"].dropna().unique())
)

severity = st.sidebar.multiselect(
    "Severity",
    sorted(df["Severity"].dropna().unique()),
    default=sorted(df["Severity"].dropna().unique())
)

filtered_df = df[
    df["Region"].isin(regions) &
    df["Severity"].isin(severity)
].copy()

# Calculate record totals using the aggregated count
total_records = int(filtered_df["Record Count"].sum())

disposed = filtered_df[
    filtered_df["Docket Status"] == "Disposed"
].copy()

disposed_records = int(disposed["Record Count"].sum())

# Overview
st.header("Overview")

col1, col2, col3 = st.columns(3)

col1.metric("Total Defendant-Docket Records", f"{total_records:,}")
col2.metric("Disposed Records", f"{disposed_records:,}")
col3.metric("Regions", f"{filtered_df['Region'].nunique()}")

st.caption(
    "Each record represents a defendant-docket, not a unique criminal case."
)

st.divider()

# Case outcomes
st.header("Case Outcomes Analysis")

outcomes = (
    disposed.groupby("Disposition Type", as_index=False)["Record Count"]
    .sum()
)

fig = px.bar(
    outcomes,
    x="Disposition Type",
    y="Record Count",
    title="Disposition Distribution Among Disposed Records"
)

st.plotly_chart(fig, use_container_width=True)

# Court comparison
st.header("Court Comparison")

court_data = (
    disposed.groupby(
        ["Court Type", "Disposition Type"], as_index=False
    )["Record Count"].sum()
)

fig2 = px.bar(
    court_data,
    x="Court Type",
    y="Record Count",
    color="Disposition Type",
    barmode="stack",
    title="Disposition Patterns by Court Type"
)

st.plotly_chart(fig2, use_container_width=True)

# Regional severity
st.header("Criminal Charge Severity by Region")

severity_data = (
    filtered_df.groupby(
        ["Region", "Severity"], as_index=False
    )["Record Count"].sum()
)

fig3 = px.bar(
    severity_data,
    x="Region",
    y="Record Count",
    color="Severity",
    barmode="stack",
    title="Criminal Charge Severity by Region"
)

st.plotly_chart(fig3, use_container_width=True)

# Data explorer
st.header("Data Explorer")

st.dataframe(filtered_df, use_container_width=True)

st.caption(
    "Source: New York State Unified Court System, "
    "OCA-STAT Act 2025. Descriptive statistics only. "
    "Historical aggregate data do not predict individual case outcomes "
    "or provide legal advice."
)
