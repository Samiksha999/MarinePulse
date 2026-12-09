
import streamlit as st
import pandas as pd
import plotly.express as px
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL

# ----------------------------------
# PAGE CONFIGURATION
# ----------------------------------

st.set_page_config(
    page_title="MarinePulse | Equipment Analytics",
    page_icon="⚙️",
    layout="wide"
)

# ----------------------------------
# PAGE HEADER
# ----------------------------------

st.title("⚙️ MarinePulse")
st.subheader("Industrial Equipment Monitoring & Analytics")
st.caption("Live analytics powered by PostgreSQL")

# ----------------------------------
# DATABASE CONNECTION
# ----------------------------------

password = st.sidebar.text_input(
    "PostgreSQL Password",
    type="password"
)


@st.cache_resource
def get_engine(db_password):
    database_url = URL.create(
        drivername="postgresql+psycopg2",
        username="postgres",
        password=db_password,
        host="127.0.0.1",
        port=5433,
        database="marinepulse"
    )
    return create_engine(database_url)


@st.cache_data(ttl=60)
def load_data(db_password):
    engine = get_engine(db_password)

    with engine.connect() as connection:
        df = pd.read_sql(
            text("SELECT * FROM equipment"),
            connection
        )

    return df


if not password:
    st.info("Enter your PostgreSQL password in the sidebar to connect.")
    st.stop()

try:
    df = load_data(password)

except Exception as error:
    st.error(f"Database connection failed: {error}")
    st.stop()


if df.empty:
    st.warning("No equipment records found.")
    st.stop()

# ----------------------------------
# SIDEBAR FILTERS
# ----------------------------------

st.sidebar.success("PostgreSQL Connected")
st.sidebar.header("Dashboard Filters")

locations = st.sidebar.multiselect(
    "Select Location",
    sorted(df["location"].dropna().unique()),
    default=sorted(df["location"].dropna().unique())
)

statuses = st.sidebar.multiselect(
    "Select Status",
    sorted(df["status"].dropna().unique()),
    default=sorted(df["status"].dropna().unique())
)

types = st.sidebar.multiselect(
    "Select Equipment Type",
    sorted(df["equipment_type"].dropna().unique()),
    default=sorted(df["equipment_type"].dropna().unique())
)

filtered = df[
    df["location"].isin(locations)
    & df["status"].isin(statuses)
    & df["equipment_type"].isin(types)
].copy()

st.sidebar.caption(
    f"{len(filtered)} equipment records selected"
)

# ----------------------------------
# KPI METRICS
# ----------------------------------

st.divider()
st.header("Equipment Overview")

total = len(filtered)

operational = (
    filtered["status"] == "Operational"
).sum()

maintenance = (
    filtered["status"] == "Maintenance"
).sum()

failures = filtered["failure_count"].sum()
energy = filtered["energy_consumption_kwh"].sum()
hours = filtered["operating_hours"].sum()

c1, c2, c3 = st.columns(3)

c1.metric("Total Equipment", f"{total:,}", border=True)
c2.metric("Operational", f"{operational:,}", border=True)
c3.metric("Under Maintenance", f"{maintenance:,}", border=True)

c4, c5, c6 = st.columns(3)

c4.metric("Total Failures", f"{failures:,}", border=True)
c5.metric("Energy Consumption", f"{energy:,.0f} kWh", border=True)
c6.metric("Operating Hours", f"{hours:,.0f}", border=True)

# ----------------------------------
# EQUIPMENT ANALYTICS
# ----------------------------------

st.divider()
st.header("Equipment Analytics")

left, right = st.columns(2)

with left:
    st.subheader("Equipment by Location")

    location_data = (
        filtered.groupby("location")
        .size()
        .reset_index(name="Equipment Count")
    )

    fig = px.bar(
        location_data,
        x="location",
        y="Equipment Count",
        color="location",
        title="Equipment Distribution",
        template="plotly_white"
    )

    st.plotly_chart(fig, width="stretch")

with right:
    st.subheader("Equipment Status")

    status_data = (
        filtered.groupby("status")
        .size()
        .reset_index(name="Count")
    )

    fig = px.pie(
        status_data,
        names="status",
        values="Count",
        hole=0.5,
        title="Operational vs Maintenance",
        template="plotly_white"
    )

    st.plotly_chart(fig, width="stretch")

# ----------------------------------
# ENERGY ANALYSIS
# ----------------------------------

st.divider()
st.subheader("Energy Consumption by Equipment Type")

energy_data = (
    filtered.groupby("equipment_type")[
        "energy_consumption_kwh"
    ]
    .sum()
    .reset_index()
)

fig = px.bar(
    energy_data,
    x="equipment_type",
    y="energy_consumption_kwh",
    color="equipment_type",
    title="Energy Consumption Analysis",
    labels={
        "equipment_type": "Equipment Type",
        "energy_consumption_kwh": "Energy (kWh)"
    },
    template="plotly_white"
)

st.plotly_chart(fig, width="stretch")

# ----------------------------------
# FAILURE ANALYSIS
# ----------------------------------

st.divider()
st.subheader("Equipment Failure Analysis")

failure_data = filtered.sort_values(
    "failure_count",
    ascending=False
)

fig = px.bar(
    failure_data,
    x="equipment_name",
    y="failure_count",
    color="status",
    title="Failures by Equipment",
    labels={
        "equipment_name": "Equipment",
        "failure_count": "Failure Count"
    },
    template="plotly_white"
)

st.plotly_chart(fig, width="stretch")

# ----------------------------------
# EQUIPMENT DATA TABLE
# ----------------------------------

st.divider()
st.header("Equipment Records")

st.dataframe(
    filtered,
    width="stretch",
    hide_index=True
)

# ----------------------------------
# DOWNLOAD REPORT
# ----------------------------------

csv = filtered.to_csv(
    index=False
).encode("utf-8")

st.download_button(
    label="Download Equipment Report (CSV)",
    data=csv,
    file_name="marinepulse_equipment_report.csv",
    mime="text/csv"
)

# ----------------------------------
# FOOTER
# ----------------------------------

st.divider()

st.caption(
    "MarinePulse | Industrial Data Engineering Project"
)
