import streamlit as st
from app_model.db import connect_db
from app_model.records import load_csv, get_data_as_dataframe


conn = connect_db()

st.title("Data")
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:
    st.warning("Please log in first.")
    st.stop()

df = get_data_as_dataframe(conn)
st.dataframe(df)



# ---- filter by magnitude type ----

st.sidebar.header("Filter by Magnitude Type")

selected_type = st.sidebar.multiselect(
    "Select a magnitude type",
    df["mag_type"].unique(),
    default=df["mag_type"].unique()
)

filtered_df = df[df["mag_type"].isin(selected_type)]


# ---- summary numbers ------------

c1, c2, c3 = st.columns(3)

c1.metric("Total Earthquakes", len(filtered_df))

c2.metric("Average Magnitude",
          round(filtered_df["mag"].mean(), 2))

c3.metric("Maximum Magnitude",
          filtered_df["mag"].max())


# ---- two graphs in two columns ---

left, right = st.columns(2)

with left:
    st.subheader("Earthquake Count by Type")

    earthquakes_by_type = filtered_df.groupby(
        "mag_type"
    )["mag"].count().sort_values(ascending=False)

    st.bar_chart(earthquakes_by_type, color="blue")


with right:
    st.subheader("Average Depth by Type")

    depth_by_type = filtered_df.groupby(
        "mag_type"
    )["depth_km"].mean().sort_values(ascending=False)

    st.bar_chart(depth_by_type, color="red")


