# ⚙️ MarinePulse – Industrial Equipment Monitoring & Analytics

A data engineering project that processes industrial equipment data and presents operational insights through an interactive analytics dashboard powered by PostgreSQL and Streamlit.

## 📌 Project Overview

MarinePulse is designed to demonstrate an end-to-end data engineering workflow, from data extraction and transformation to database storage and interactive visualization.

The project helps monitor industrial equipment across multiple locations and analyze equipment status, energy consumption, operating hours, and failure patterns.

## 🚀 Key Features

- **ETL Pipeline:** Extract, transform, and load equipment data.
- **Data Processing:** Clean and prepare equipment records using Pandas.
- **PostgreSQL Integration:** Store and retrieve structured equipment data.
- **Interactive Dashboard:** Explore equipment analytics using Streamlit.
- **Dynamic Filters:** Filter records by location, equipment type, and operational status.
- **KPI Monitoring:** Track total equipment, operational units, maintenance units, failures, energy consumption, and operating hours.
- **Data Visualization:** Interactive charts using Plotly.
- **CSV Export:** Download filtered equipment records.

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming | Python |
| Database | PostgreSQL |
| Data Processing | Pandas |
| Database Connectivity | SQLAlchemy |
| Dashboard | Streamlit |
| Visualization | Plotly |
| Development Environment | VS Code |
| Version Control | Git & GitHub |

## 🏗️ Project Architecture

```text
Raw Equipment Data
        |
        v
Data Extraction
        |
        v
Data Transformation
        |
        v
Data Cleaning
        |
        v
PostgreSQL Database
        |
        v
SQLAlchemy Connection
        |
        v
Streamlit Dashboard
        |
        v
Interactive Analytics
        |
        v
CSV Report Export
```

## 📊 Dashboard Features

### 1. Equipment Overview
- Total Equipment
- Operational Equipment
- Equipment Under Maintenance
- Total Failures
- Energy Consumption
- Operating Hours

### 2. Equipment Analytics
- Equipment Distribution by Location
- Operational vs Maintenance Status
- Energy Consumption by Equipment Type
- Equipment Failure Analysis

### 3. Interactive Filtering

Users can filter equipment records based on:
- Chennai
- Delhi
- Mumbai
- Pune

Additional filters include equipment status and equipment type.

## 📂 Project Structure

```text
MarinePulse/
│
├── data/
│
├── logs/
│
├── reports/
│
├── scripts/
│   ├── extract.py
│   ├── transform.py
│   ├── extract_transform.py
│   ├── load.py
│   ├── load_to_postgres.py
│   ├── pipeline.py
│   └── data_quality.py
│
├── sql/
│   ├── schema.sql
│   ├── create_tables.sql
│   └── analysis.sql
│
├── app.py
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Setup

### Prerequisites

- Python 3.10 or later
- PostgreSQL
- Git

### Step 1: Clone the Repository

```bash
git clone https://github.com/Samiksha999/MarinePulse.git

cd MarinePulse
```

### Step 2: Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure PostgreSQL

Create a PostgreSQL database named:

```sql
CREATE DATABASE marinepulse;
```

Configure your database connection according to your local PostgreSQL settings.

The current application uses:
- Host: 127.0.0.1
- Port: 5433
- Database: marinepulse
- Username: postgres

### Step 5: Run the Dashboard

From the project root directory:

```bash
python -m streamlit run app.py
```

Open the local URL displayed in your terminal.

Enter your PostgreSQL password in the dashboard sidebar to connect.

## 📈 Project Outcomes

MarinePulse demonstrates practical implementation of:

- ETL pipeline development
- Relational database management
- SQL-based data storage and retrieval
- Python data processing
- Interactive dashboard development
- Data visualization and reporting

## 👩‍💻 Author

**Samiksha Kamble**

B.Tech – Data Science

GitHub: [Samiksha999](https://github.com/Samiksha999)

---

*MarinePulse – Industrial Data Engineering Project*