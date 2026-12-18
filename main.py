# import streamlit as st

# st.title("Welcome122")
# st.header("This is my first Streamlit app")
# st.write("I am learning how to use Streamlit to create interactive web applications with Python.")

# st.markdown("**Bold**, *italic*, and `code` all work here.")


# name = st.text_input("Enter your name:")
# st.write(f"Hello, {name}!")

# count = st.slider("Threshold", 0, 100, 50)
# st.write(f"Threshold is {count}")

# choice = st.selectbox("Type", ["router", "switch", "access point"])
# st.write(f"You picked: {choice}")

# if st.button("Scan now"):
#     st.write("Scanning...")

# if "count" not in st.session_state:
#     st.session_state.count = 0

# if st.button("Add one"):
#     st.session_state.count += 1

# st.write("Total clicks:", st.session_state.count)


#import streamlit as st
#import pandas as pd

# df = pd.DataFrame({
#     "name": ["Router-A", "Switch-1", "AP-Lobby"],
#     "open_issues": [12, 3, 0],
#     "status": ["WARNING", "OK", "OK"],
# })

# st.dataframe(df)

# st.table(df)

# st.metric("Devices online", len(df), delta=-1)

# st.success("All systems normal")
# st.warning("1 device needs attention")
# st.error("Firewall unreachable")


# df = pd.DataFrame({
#     "name": ["Router-A", "Switch-1", "AP-Lobby", "Router-B"],
#     "type": ["router", "switch", "access point", "router"],
#     "open_issues": [12, 3, 0, 45],
# })

# options = ["all"] + sorted(df["type"].unique())
# chosen_type = st.selectbox("Type", options)

# if chosen_type != "all":
#     filtered = df[df["type"] == chosen_type]
# else:
#     filtered = df

# st.dataframe(filtered)

# threshold = st.slider("Minimum open issues", 0, 50, 0)
# above_threshold = df[df["open_issues"] >= threshold]
# st.write(f"{len(above_threshold)} device(s) with {threshold}+ open issues")

# st.dataframe(above_threshold)

# show_only_flagged = st.checkbox("Show only devices with issues")
# if show_only_flagged:
#     st.dataframe(df[df["open_issues"] > 0])
# else:
#     st.dataframe(df)


# import streamlit as st
# import pandas as pd

# df = pd.DataFrame({
#     "day": pd.date_range("2026-01-01", periods=10),
#     "city": ["Leeds", "York"] * 5,
#     "sales": [12, 9, 15, 11, 18, 14, 20, 13, 22, 17],
# })

# st.title("Sales")
# st.dataframe(df,hide_index=True)
 
# cities = sorted(df["city"].unique())
# choosen = st.multiselect("Cities", cities, default=cities)
# minimum = st.number_input("Minimum sales", min_value=0, value=0, step=1)


# filtered = df[df["city"].isin(choosen) & (df["sales"] >= minimum)]
# st.metric("Rows shown", len(filtered))

# if filtered.empty:
#     st.warning("No rows match these filters.")
# else:
#     st.line_chart(filtered.set_index("day")["sales"], x_label="day", y_label="sales", color=["red"])
#     st.dataframe(filtered, hide_index=True)



import streamlit as st

from app_model.schema import create_users_table
from app_model.db import connect_db
from app_model.users import register, login_user


st.set_page_config(
    page_title="User Registration and Login",
    page_icon="🔑"
)

conn = connect_db()
create_users_table(conn)


# Initialise session state
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "username" not in st.session_state:
    st.session_state.username = ""


# Check login status
if st.session_state.logged_in:

    st.title("Earthquake Dashboard")

    st.success(
        f"Welcome, {st.session_state.username}!"
    )

    if st.button("Log out"):
        st.session_state.logged_in = False
        st.session_state.username = ""
        st.rerun()

    st.stop()


tab1, tab2 = st.tabs(["Register", "Login"])


# -------- User Registration --------

with tab1:

    st.title("User Registration")

    with st.form("register_form"):

        new_username = st.text_input(
            "Choose a username"
        )

        new_password = st.text_input(
            "Choose a password",
            type="password"
        )

        submitted = st.form_submit_button("Register")

    if submitted:

        if not new_username.strip() or not new_password:
            st.warning("Please complete all fields.")

        else:
            ok, message = register(
                conn,
                new_username.strip(),
                new_password
            )

            if ok:
                st.success(message)

            else:
                st.error(message)


# -------- User Login --------

with tab2:

    st.title("User Login")

    with st.form("login_form"):

        username = st.text_input("Username")

        password = st.text_input(
            "Password",
            type="password"
        )

        login_submitted = st.form_submit_button("Log in")

    if login_submitted:

        if not username.strip() or not password:
            st.warning("Please enter username and password.")

        else:
            ok, message = login_user(
                conn,
                username.strip(),
                password
            )

            if ok:
                st.session_state.logged_in = True
                st.session_state.username = username.strip()

                st.rerun()

            else:
                st.error(message)
