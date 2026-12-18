
import streamlit as st
from app_model.db import connect_db

# Login protection
if not st.session_state.get("logged_in", False):
    st.warning("Please log in first.")
    st.stop()

# Connect to database
conn = connect_db()

# Required columns
columns = [
    "time",
    "place",
    "mag",
    "mag_type",
    "depth_km",
    "significance",
    "tsunami"
]

# Find the correct table automatically
tables = conn.execute("""
    SELECT name FROM sqlite_master
    WHERE type = 'table'
""").fetchall()

matching_tables = []

for table in tables:

    table_name = table[0]
    safe_name = '"' + table_name.replace('"', '""') + '"'

    table_info = conn.execute(
        f"PRAGMA table_info({safe_name})"
    ).fetchall()

    table_columns = [row[1] for row in table_info]

    if all(col in table_columns for col in columns):
        matching_tables.append(table_name)

if not matching_tables:
    st.error("Earthquake data table not found.")
    conn.close()
    st.stop()

if len(matching_tables) == 1:
    table_name = matching_tables[0]
else:
    table_name = st.selectbox(
        "Select data table", matching_tables
    )

TABLE = '"' + table_name.replace('"', '""') + '"'

st.title("Manage the data")

tab1, tab2, tab3 = st.tabs([
    "Add a record",
    "Edit a value",
    "Delete a record"
])


# -----------------------------
# ADD A RECORD
# -----------------------------

with tab1:

    with st.form("add_form"):

        time = st.text_input(
            "time",
            placeholder="2026-12-15 12:00:00"
        )

        place = st.text_input("place")

        mag = st.number_input(
            "mag", value=0.0
        )

        mag_type = st.text_input("mag_type")

        depth_km = st.number_input(
            "depth_km", value=0.0
        )

        significance = st.number_input(
            "significance",
            min_value=0,
            step=1
        )

        tsunami = st.selectbox(
            "tsunami", [0, 1]
        )

        submitted = st.form_submit_button(
            "Add record"
        )

        if submitted:

            if not time.strip() or not place.strip():

                st.warning("Please complete time and place.")

            else:

                conn.execute(f"""
                    INSERT INTO {TABLE}
                    (time, place, mag, mag_type,
                     depth_km, significance, tsunami)
                    VALUES (?, ?, ?, ?, ?, ?, ?)
                """, (
                    time,
                    place,
                    mag,
                    mag_type,
                    depth_km,
                    significance,
                    tsunami
                ))

                conn.commit()

                st.success("Record added successfully!")


# -----------------------------
# GET EXISTING RECORDS
# -----------------------------

records = conn.execute(f"""
    SELECT rowid, place FROM {TABLE}
""").fetchall()

record_options = {
    row[0]: f"{row[0]} - {row[1]}"
    for row in records
}


# -----------------------------
# EDIT A VALUE
# -----------------------------

with tab2:

    if records:

        with st.form("edit_form"):

            record_id = st.selectbox(
                "Select record",
                options=list(record_options),
                format_func=lambda x: record_options[x]
            )

            column = st.selectbox(
                "Select column",
                columns
            )

            new_value = st.text_input("New value")

            updated = st.form_submit_button(
                "Update record"
            )

            if updated:

                try:

                    if column in ["mag", "depth_km"]:
                        new_value = float(new_value)

                    elif column in ["significance", "tsunami"]:
                        new_value = int(new_value)

                    if column == "tsunami" and new_value not in [0, 1]:
                        raise ValueError()

                    conn.execute(f"""
                        UPDATE {TABLE}
                        SET {column} = ?
                        WHERE rowid = ?
                    """, (new_value, record_id))

                    conn.commit()

                    st.success("Record updated successfully!")

                except ValueError:

                    st.error("Invalid value.")

    else:

        st.info("No records available.")


# -----------------------------
# DELETE A RECORD
# -----------------------------

with tab3:

    if records:

        with st.form("delete_form"):

            record_id = st.selectbox(
                "Select record to delete",
                options=list(record_options),
                format_func=lambda x: record_options[x]
            )

            confirm = st.checkbox(
                "I confirm that I want to delete this record."
            )

            deleted = st.form_submit_button(
                "Delete record"
            )

            if deleted:

                if confirm:

                    conn.execute(f"""
                        DELETE FROM {TABLE}
                        WHERE rowid = ?
                    """, (record_id,))

                    conn.commit()

                    st.success("Record deleted successfully!")

                else:

                    st.warning("Please confirm deletion.")

    else:

        st.info("No records available.")

conn.close()
