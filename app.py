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
    return pd.read_csv("DefenseIQ_NY_2025_cleaned.csv")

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
]

disposed = filtered_df[
    filtered_df["Docket Status"] == "Disposed"
]

# Key indicators
st.header("Overview")

col1, col2, col3 = st.columns(3)

col1.metric("Total Records", f"{len(filtered_df):,}")
col2.metric("Disposed Records", f"{len(disposed):,}")
col3.metric("Regions", f"{filtered_df['Region'].nunique()}")

st.divider()

# Disposition analysis
st.header("Case Outcomes Analysis")

outcomes = (
    disposed["Disposition Type"]
    .value_counts()
    .reset_index()
)

outcomes.columns = ["Disposition", "Records"]

fig = px.bar(
    outcomes,
    x="Disposition",
    y="Records",
    title="Disposition Distribution"
)

st.plotly_chart(fig, use_container_width=True)

# Court comparison
st.header("Court Comparison")

court_data = (
    disposed.groupby(["Court Type", "Disposition Type"])
    .size()
    .reset_index(name="Records")
)

fig2 = px.bar(
    court_data,
    x="Court Type",
    y="Records",
    color="Disposition Type",
    barmode="stack",
    title="Disposition Patterns by Court Type"
)

st.plotly_chart(fig2, use_container_width=True)

# Dataset preview
st.header("Data Explorer")
st.dataframe(filtered_df.head(100), use_container_width=True)

st.caption(
    "Source: New York State Unified Court System, "
    "OCA-STAT Act 2025. Descriptive statistics only."
)
