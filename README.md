<div align="center">

# Earthquake Dashboard

**Explore, visualise and manage earthquake records using Python, Streamlit and SQLite.**

[![Python](https://img.shields.io/badge/Python-3.11%2B-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Built%20with-Streamlit-ff4b4b.svg)](https://streamlit.io/)

CST1510 — Software Development Project | Coursework 2

<img src="docs/screenshot-dashboard.png" alt="Earthquake dashboard showing record counts, magnitude statistics and bar charts" width="800">

</div>

---
## Video Demonstration

[Watch my Earthquake Dashboard demonstration]([sha256:c8e2018c6c6cedcd4e8043ccf5882d707609cb806257e2b8d13d2072e1f92f36](https://github.com/mponeoth/CST1510_CW2/releases/download/v1.0/Muhammet_Kuruoglu_CST1510_CW2_Video.mp4.mov))


## About

Earthquake Dashboard is a local web application for students and users who want to explore recent earthquake activity without writing SQL queries. It uses data from the [USGS Earthquake API](https://earthquake.usgs.gov/fdsnws/event/1/query), requesting up to 500 events with a minimum magnitude of 2.5. It enables authenticated users to view, analyse and manage a downloaded data snapshot; it is not an earthquake prediction or emergency warning service.

## Features

- **Registration and login** — bcrypt-hashed passwords, with login and logout managed using Streamlit session state.
- **SQLite database** — create, read, update and delete earthquake records through parameterised SQL values.
- **Data page** — view records and filter summary metrics and charts by magnitude type.
- **Dashboard** — compare counts and numerical measures by a selected grouping field.
- **Manage page** — add, edit and delete records, with deletion confirmation.
- **Ask AI** — ask questions about locally calculated earthquake statistics through the Groq API, with an explicit data-sharing consent checkbox.
- **External data** — download and clean USGS data with a Python script, then import the CSV into SQLite.

## Tech Stack

| Area | Tools |
| --- | --- |
| Language | Python (3.11+ recommended) |
| Web app | Streamlit |
| Database | SQLite, sqlite3 |
| Authentication | bcrypt, Streamlit session state |
| Data | pandas, requests |
| AI | Groq Python SDK (GroqCloud API) |
| File paths | pathlib (Python standard library) |

## Getting Started

**Prerequisites:** Python 3.11 or later (recommended), Git, and an internet connection to fetch fresh earthquake data.

### 1. Clone and install

```bash
git clone https://github.com/mponeoth/CST1510_CW2.git
cd CST1510_CW2
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

On Windows PowerShell, activate the environment with `.venv\Scripts\Activate.ps1` instead.

### 2. Prepare the data

If the repository already contains the CSV snapshot you want to use, skip the fetch command. Otherwise, download the data:

```bash
python fetch_data.py
```

The database connection helper requires the SQLite file to exist. The following command creates it if necessary, without replacing an existing database:

```bash
python -c "from pathlib import Path; import sqlite3; p=Path('DATA/app.db'); p.parent.mkdir(exist_ok=True); sqlite3.connect(p).close()"
python load_data.py
```

If prompted, type `yes` to confirm the import. **Loading the CSV replaces the earthquake table.** Back up your existing database before refreshing the data, especially if you have edited records.

### 3. Start the application

```bash
python -m streamlit run main.py
```

Open the local URL shown in the terminal. The users table is created when the application starts.

### Configuration

The USGS data retrieval code does not use an API key. Ask AI requires a Groq API key. Create a private `.streamlit/secrets.toml` file with the following settings:

```toml
GROQ_API_KEY = "your-groq-api-key"
GROQ_MODEL = "openai/gpt-oss-20b"
```

Use a model available to your Groq account. Obtain your key from [GroqCloud](https://console.groq.com/keys). Add `.streamlit/secrets.toml` to `.gitignore`; never commit the real key. API availability and usage limits depend on the account.

## Usage

1. **Register** a new account, then **log in**.
2. Open **Data** to view earthquake records and filter statistics and charts by magnitude type.
3. Open **Dashboard** to choose a grouping field and numerical measure.
4. Open **Manage** to add a record, edit a value or delete a record after confirming.
5. Open **Ask AI**, review the data-sharing consent, and ask a question about the earthquake statistics.
6. Return to **Home** and select **Log out** when finished.

### Application Screenshots

**Login** — registration and authentication.

<img src="docs/screenshot-login.png" alt="User login page with username and password form" width="800">

**Data** — earthquake records, magnitude type selection and summary metrics.

<img src="docs/screenshot-data.png" alt="Data page with earthquake records and magnitude filters" width="800">

**Manage** — forms for adding, editing and deleting records.

<img src="docs/screenshot-manage.png" alt="Manage page showing the add, edit and delete tabs" width="800">

**Ask AI** — a successful Groq response to the maximum-magnitude question (6.8), matching the dashboard and Data page.

<img src="docs/screenshot-chat.png" alt="Ask AI page showing the answer 6.8 for the maximum earthquake magnitude" width="800">

## Project Structure

```text
CST1510_CW2/
├── main.py                 # Streamlit entry point (login / home)
├── pages/
│   ├── 1_Data.py            # Explore earthquake records and filters
│   ├── 2_Dashboard.py       # Summary statistics and visualisations
│   ├── 3_Manage.py          # Add, edit and delete records
│   └── 4_Ask_AI.py          # Ask questions about earthquake statistics
├── app_model/
│   ├── db.py                # Database connection
│   ├── schema.py            # Users table definition
│   ├── users.py             # User registration and login
│   ├── records.py           # CSV loading and database reads
│   └── ai.py                # Calculate statistics and call Groq
├── DATA/
│   ├── raw.csv              # Downloaded earthquake dataset
│   └── app.db               # Local SQLite database (not committed)
├── docs/
│   ├── screenshot-dashboard.png
│   ├── screenshot-login.png
│   ├── screenshot-data.png
│   ├── screenshot-manage.png
│   └── screenshot-chat.png
├── fetch_data.py           # Downloads and cleans USGS data
├── load_data.py            # Loads CSV into SQLite
├── .streamlit/
│   └── secrets.toml        # Local API key (not committed)
├── requirements.txt        # Python dependencies
├── .gitignore              # Excludes local and sensitive files
└── README.md               # Project documentation
```

## Database

| Table | Purpose |
| --- | --- |
| `users` | User ID, unique username and password hash |
| `COVVID29` | Earthquake data, as named in the shared records module |

The earthquake dataset contains `time`, `place`, `mag`, `mag_type`, `depth_km`, `significance` and `tsunami`. The Manage page uses SQLite row IDs to select individual records and applies CRUD operations.

## Security

- Passwords are salted and hashed with **bcrypt**; the database stores hashes rather than plaintext passwords.
- SQL queries use **parameterised values**. Manage restricts column names and safely quotes discovered table identifiers.
- Protected pages check `st.session_state` and stop execution with a login warning when the user is logged out.
- Keep `DATA/app.db`, local virtual environments, cache files and confidential configuration files out of Git. If already tracked, untracking and history review may be necessary.
- Further improvements are needed for duplicate registration, unknown-user login handling, role-based permissions and rate limiting.

## Manual Testing Checklist

These are expected behaviours, not claimed test results. Test using a temporary database or a backup, and record actual results before submission.

| Test | Expected behaviour |
| --- | --- |
| Register a valid new account | Registration succeeds |
| Log in with correct credentials | Welcome message appears; pages become accessible |
| Login with incorrect password | Error is displayed |
| Login with unknown username | Error should be displayed; current users.py needs a None check before unpacking |
| Duplicate username | Registration should fail gracefully; current users.py needs IntegrityError handling |
| Log out and open protected page | Login warning and no protected content |
| Filter by magnitude type | Counts and charts reflect selected types; current Data table is unfiltered |
| Add a test record | New record appears in the database |
| Edit test magnitude | New numeric value is stored |
| Enter invalid tsunami value | Validation rejects values other than 0 and 1 |
| Delete without confirmation | Record stays in the database |
| Confirm deletion | Test record is removed |
| Ask AI after granting consent | Groq returns an answer based on the computed statistics (maximum 6.8 verified in the captured example) |

## Future Improvements

- Add automated tests for registration, login, CSV loading and CRUD operations.
- Improve validation and replace snapshot imports with safe incremental updates.
- Consider a separate session module and expand AI-assisted data analysis beyond the current summary statistics.

The current application runs locally. The Ask AI screenshot records a successful response: the maximum magnitude is 6.8, matching the value shown on the Data page. Other workflows still require functional testing. No online deployment is claimed.

## Author

**Muhammet Kuruoglu** · [GitHub](https://github.com/mponeoth)

BSc Artificial Intelligence and Data Science — Middlesex University.

Built for **CST1510**, Coursework 2, academic year 2026/27.

## Acknowledgements

- **Data:** [United States Geological Survey (USGS) Earthquake API](https://earthquake.usgs.gov/fdsnws/event/1/query).
- **Libraries:** [Requests](https://docs.python-requests.org/), [Streamlit](https://docs.streamlit.io/), [bcrypt](https://pypi.org/project/bcrypt/), [pandas](https://pandas.pydata.org/), [Groq SDK](https://console.groq.com/docs/quickstart).
- **Generative AI:** ChatGPT assisted with debugging, code suggestions and drafting documentation. The author should review and test the work before submission.
