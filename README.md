# LogPulse Backend

LogPulse is an automated, high-performance asynchronous log ingestion and analytical pipeline built with Python. It parses unformatted text server logs using regular expressions (Regex) and runs metrics analysis via Pandas to identify server errors and malicious traffic anomalies.

## 🛠️ Tech Stack & Architecture

- **Backend Framework:** FastAPI (Asynchronous Python API framework)
- **Data Processing:** Pandas & Regular Expressions (Regex)
- **Database Engine:** PostgreSQL with SQLAlchemy ORM
- **Task Queue & Broker:** Celery & Redis (For asynchronous data pipelines)
- **Development Environment:** Visual Studio Code & Python Venv

## 🚀 Core Features Included

- **Regex Log Parser:** Dynamically converts standard unformatted Apache/Nginx Combined Log format strings into structural, structured Python dictionaries.
- **Pandas Analytics Engine:** Aggregates real-time traffic statistics, extracts server error code frequencies (5xx codes), and calculates operational error metrics.
- **Threat Vector Detection:** Automatically identifies and flags suspicious IP addresses executing brute-force operations or causing high crash volumes.
- **Asynchronous Task Architecture:** Offloads heavy file tokenization tasks to background worker queues to ensure high API availability.

## 📦 Local Workspace Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd logpulse-backend
   ```

2. **Initialize and activate virtual environment:**
   ```bash
   python -m venv venv
   .\venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Execute local analytical data pipeline test:**
   ```bash
   python test_pipeline.py
   ```
