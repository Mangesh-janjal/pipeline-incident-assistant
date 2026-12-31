cd $HOME\Projects\pipeline-incident-assistant
@'
# Pipeline Incident Assistant

A RAG application that finds similar data pipeline incidents and suggests a fix.

## How it works
1. Python validates incident files and loads them into PostgreSQL.
2. Gemini creates an embedding for each incident.
3. pgvector retrieves the 3 closest incidents.
4. Gemini answers using those incidents and cites the incident ID.

## Tech stack
Python, PostgreSQL, pgvector, Docker, Gemini API

## Results
- 95% top-1 retrieval accuracy (19 of 20 questions)
- 15 synthetic incidents

## Setup (Windows PowerShell)
Create a `.env` file with your own values:

```
GEMINI_API_KEY=your_key
DB_CONN=host=127.0.0.1 port=5433 dbname=incidents user=postgres password=YOUR_PASSWORD
```

Then run:

```powershell
docker run -d --name incident-db -e POSTGRES_PASSWORD=YOUR_PASSWORD -e POSTGRES_DB=incidents -p 127.0.0.1:5433:5432 pgvector/pgvector:pg17
# wait about 30 seconds
docker exec incident-db psql -U postgres -d incidents -c "CREATE EXTENSION vector;"
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe ingest.py
.\.venv\Scripts\python.exe embed.py
.\.venv\Scripts\python.exe ask.py
```

## Limitations
Small synthetic dataset and test set. No automation yet.

## Next steps
Airflow automation and a larger test set.
'@ | Set-Content README.md -Encoding ascii
git add README.md
git commit -m "Fix README formatting"
git push
