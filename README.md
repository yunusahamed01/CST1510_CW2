<div align="center">

# Quake Watch

**A Streamlit data exploration app with three dashboards and an AI assistant for earthquake, movie, and student study performance data.**

[![Python](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/built%20with-Streamlit-ff4b4b.svg)](https://streamlit.io/)

<!-- Add your demo video link when available -->
[Demo Video](https://drive.google.com/file/d/1nlzLPPZguVpFjwn4R9FpRTmdXGIatvOE/view?usp=sharing)

<!-- Add a screenshot at this location if you have one -->
<img src="docs/screenshot-dashboard.png" alt="Quake Watch dashboard screenshot" width="800">

</div>

---

## About

Quake Watch is a small web application developed for CST1510. It allows logged-in users to explore three datasets: earthquake records, movie information, and student study performance. Users can view data, explore charts and statistics, and ask an AI assistant questions about the selected dataset.

The earthquake data comes from the **United States Geological Survey (USGS)**. The movie and student study performance CSV files are sample datasets created for this project.

## Features

- **User registration and login** – users can create an account and sign in. Passwords are protected using bcrypt hashing.
- **Three dashboards** – explore Earthquake, Movies, and Student Study Performance data.
- **Data page** – view each dataset in its own tab, search records, and sort the displayed data.
- **Dashboard charts and metrics** – view summaries and charts that are relevant to the selected dataset.
- **Manage earthquake data** – add, edit, and delete earthquake records stored in the SQLite database.
- **AI chat page** – select a dataset and ask questions about its information using the Groq API.
- **Earthquake data collection** – download earthquake data from the USGS API and load it into the database.

## The Three Datasets

| Dataset | Main information | Storage |
|---|---|---|
| Earthquake | Location, magnitude, depth, significance and tsunami information | SQLite database |
| Movies | Title, genre, release year, rating, votes, duration, language, budget and box office | CSV file |
| Student Study Performance | Study hours, attendance, sleep hours, previous marks and exam score | CSV file |

**Dataset note:** The Movies and Student Study Performance files contain sample data created for this project. They should not be treated as official real-world datasets.

## Tech Stack

| Area | Tools |
|---|---|
| Programming language | Python |
| Web application | Streamlit |
| Data handling | pandas |
| Database | SQLite |
| Authentication | bcrypt |
| AI integration | Groq API using the OpenAI Python library |
| External earthquake data | USGS Earthquake API |
| Configuration | Streamlit secrets |

## Getting Started

### Prerequisites

- Python 3.11 or later
- Git
- A Groq API key for the AI chat feature

### Installation

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_LINK
cd CST1510_CW2
```

Create and activate a virtual environment (optional but recommended):

```bash
python -m venv .venv
```

On Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Install the required packages:

```bash
pip install -r requirements.txt
```

Download and load the earthquake data:

```bash
python fetch_data.py
python load_data.py
```

Run the application from the project root folder:

```bash
python -m streamlit run main.py
```

The Movies and Student Study Performance CSV files should be kept inside the `DATA` folder.

## Configuration

The AI chat feature requires an API key.

1. Open the `.streamlit` folder.
2. Copy `secrets.toml.example` and name the copy `secrets.toml`.
3. Add your API key to `secrets.toml`:

```toml
AI_API_KEY = "your-groq-api-key"
```

4. Save the file and restart the application.

**Security:** Do not upload `.streamlit/secrets.toml` or share your API key. The real secrets file should remain excluded by `.gitignore`. The example file can be included in the repository with a placeholder value.

## Usage

1. Open the application and register a new account.
2. Log in using your account details.
3. Open the **Data** page to view the Earthquake, Movies, and Student Study Performance datasets.
4. Open the **Dashboard** page and choose one of the three dashboards.
5. Use the **Manage** page to add, edit, or delete earthquake records. The Movies and Student CSV files are available for viewing and analysis, not for editing through this page.
6. Open **Ask AI**, select a dataset, and enter a question about it.

<!-- Add screenshots if available -->
<img src="docs/screenshot-login.jpg" alt="Login page" width="400">
<img src="docs/screenshot-ai.jpg" alt="Ask AI page" width="400">

## Project Structure

```text
CST1510_CW2/
├── main.py
├── pages/
│   ├── 1_Data.py
│   ├── 2_Dashboard.py
│   ├── 3_Manage.py
│   └── 4_Ask_AI.py
├── app_model/
│   ├── __init__.py
│   ├── db.py
│   ├── schema.py
│   ├── users.py
│   ├── records.py
│   ├── session.py
│   └── ai.py
├── DATA/
│   ├── raw.csv
│   ├── app.db
│   ├── Movies_Sample.csv
│   └── Student_Study_Performance.csv
├── fetch_data.py
├── load_data.py
├── requirements.txt
├── README.md
├── .gitignore
└── .streamlit/
    ├── secrets.toml
    └── secrets.toml.example
```

**Important:** Do not commit your private `secrets.toml` file or local database if your project `.gitignore` excludes it. The `app.db` file can be created by running the data-loading steps.

## Security

- Passwords are hashed using **bcrypt** instead of being stored as plain text.
- Database operations use parameterised SQL queries.
- The API key is stored in Streamlit secrets or an environment variable.
- The real `secrets.toml` file should not be uploaded to GitHub.
- Protected pages use the login session to restrict access to logged-out users.

## Data Sources

- **Earthquake data:** [USGS Earthquake Catalog API](https://earthquake.usgs.gov/fdsnws/event/1/)
- **Movies:** Sample CSV dataset created for this coursework project.
- **Student Study Performance:** Sample CSV dataset created for this coursework project.

## Author

**Your Name: Yunus Ahamed Shaik** · **Student ID: M01115217** · [GitHub](https://github.com/yunusahamed01/CST1510/tree/main)  . Video link:https://drive.google.com/file/d/1nlzLPPZguVpFjwn4R9FpRTmdXGIatvOE/view?usp=sharing

Built for **CST1510**, Middlesex University.

## Acknowledgements

- **Earthquake data:** [United States Geological Survey (USGS)](https://www.usgs.gov/)
- **Web application:** [Streamlit](https://docs.streamlit.io/)
- **Data handling:** [pandas](https://pandas.pydata.org/)
- **Authentication:** [bcrypt](https://pypi.org/project/bcrypt/)
- **AI service:** [Groq](https://groq.com/)
- **AI library:** [OpenAI Python library](https://github.com/openai/openai-python)
