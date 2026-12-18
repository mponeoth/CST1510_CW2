import streamlit as st

from groq import AuthenticationError, RateLimitError
from app_model.db import connect_db
from app_model.records import get_data_as_dataframe
from app_model.ai import ask_ai


st.title("Ask AI")

if not st.session_state.get("logged_in", False):
    st.warning("Please log in first.")
    st.stop()

conn = connect_db()
df = get_data_as_dataframe(conn)
conn.close()

st.write("Ask questions about earthquake data.")

if df.empty:
    st.warning("No earthquake data available.")
    st.stop()

try:
    api_key = st.secrets["GROQ_API_KEY"]
    model = st.secrets["GROQ_MODEL"]
except (KeyError, FileNotFoundError):
    st.error("Please configure your Groq API key.")
    st.stop()

consent = st.checkbox(
    "Allow earthquake statistics and my question "
    "to be sent to Groq."
)

question = st.chat_input(
    "Ask a question about earthquake data",
    key="groq_chat",
    disabled=not consent
)

if question:

    with st.chat_message("user"):
        st.write(question)

    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):

            try:
                answer = ask_ai(
                    question, df, api_key, model
                )
                st.write(answer)

            except AuthenticationError:
                st.error("Invalid Groq API key.")

            except RateLimitError:
                st.error("Groq API usage limit reached.")

            except Exception as error:
                st.error(type(error).__name__)