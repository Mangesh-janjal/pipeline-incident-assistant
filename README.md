\# Pipeline Incident Assistant



A RAG application that finds similar data pipeline incidents and suggests a fix.



\## How it works

1\. Python validates incident files and loads them into PostgreSQL.

2\. Gemini creates an embedding for each incident.

3\. pgvector retrieves the 3 closest incidents.

4\. Gemini answers using those incidents and cites the incident ID.



\## Tech stack

Python, PostgreSQL, pgvector, Docker, Gemini API



\## Results

\- 95% top-1 retrieval accuracy (19 of 20 questions)

\- 15 synthetic incidents



\## Setup (Windows PowerShell)

1\. Start the database (choose your own password):

&#x20;  `docker run -d --name incident-db -e POSTGRES\_PASSWORD=YOUR\_PASSWORD -e POSTGRES\_DB=incidents -p 127.0.0.1:5433:5432 pgvector/pgvector:pg17`

2\. Enable pgvector:

&#x20;  `docker exec incident-db psql -U postgres -d incidents -c "CREATE EXTENSION vector;"`

3\. Create a `.env` file with two lines:

&#x20;  `GEMINI\_API\_KEY=your\_key`

&#x20;  `DB\_CONN=host=127.0.0.1 port=5433 dbname=incidents user=postgres password=YOUR\_PASSWORD`

4\. Install: `py -m venv .venv` then `.\\.venv\\Scripts\\python.exe -m pip install -r requirements.txt`

5\. Run `ingest.py`, `embed.py` and `ask.py` using `.\\.venv\\Scripts\\python.exe`



\## Limitations

Small synthetic dataset and test set. No automation yet.



\## Next steps

Airflow automation and a larger test set.

