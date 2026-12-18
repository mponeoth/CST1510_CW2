
import streamlit as st
import pandas as pd

from app_model.db import connect_db
from app_model.records import get_data_as_dataframe
from app_model.earthquake import EarthquakeRecord

st.set_page_config(
    page_title="Dashboard",
    layout="wide"
)

st.title("Dashboard")

# Login protection
if not st.session_state.get("logged_in", False):
    st.warning("Please log in first.")
    st.stop()

# Connect to database
conn = connect_db()
df = get_data_as_dataframe(conn)
conn.close()

if df.empty:
    st.warning("No data available.")
    st.stop()

# Prepare magnitude column
df["mag"] = pd.to_numeric(df["mag"], errors="coerce")

# Sidebar
st.sidebar.write(
    "Logged in as",
    st.session_state.get("username", "User")
)

# Group by selection
group_by = st.sidebar.selectbox(
    "Group by:",
    df.select_dtypes(exclude="number").columns,
    index=0
)

# Measure selection
numeric_columns = df.select_dtypes(
    include="number"
).columns.tolist()

measure = st.sidebar.selectbox(
    "Measure:",
    numeric_columns,
    index=numeric_columns.index("mag")
)

# Location filter
places = sorted(df[group_by].dropna().unique())

selected_places = st.sidebar.multiselect(
    f"Show these {group_by}:",
    options=places,
    default=[]
)

# Filter dataframe
if selected_places:
    df = df[df[group_by].isin(selected_places)]


# Create earthquake objects using OOP
earthquake_objects = []

for _, row in df.dropna(
    subset=["place", "mag", "depth_km"]
).iterrows():

    earthquake = EarthquakeRecord(
        row["place"],
        row["mag"],
        row["depth_km"]
    )

    earthquake_objects.append(earthquake)

# Count earthquakes with magnitude 5.0 or above
strong_count = sum(
    earthquake.is_strong()
    for earthquake in earthquake_objects
)


# Dashboard metrics
col1, col2, col3, col4, col5 = st.columns(5)

col1.metric(
    "Records",
    len(df)
)

col2.metric(
    f"Average {measure}",
    round(df[measure].mean(), 2)
)

col3.metric(
    f"Highest {measure}",
    round(df[measure].max(), 2)
)

col4.metric(
    f"Lowest {measure}",
    round(df[measure].min(), 2)
)

col5.metric(
    "Earthquakes M5.0+",
    strong_count
)
# Grouped data
records = df.groupby(group_by).size()

average = df.groupby(group_by)[measure].mean()

# Two charts side by side
chart1, chart2 = st.columns(2)

with chart1:

    st.subheader(f"Records per {group_by}")

    st.bar_chart(records)

with chart2:

    st.subheader(f"Average {measure} per {group_by}")

    st.bar_chart(average)



