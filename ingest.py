import os
from dotenv import load_dotenv
load_dotenv()
from pathlib import Path

required = ["Incident ID", "Pipeline", "Error", "Cause", "Fix", "Prevention"]
records = []

for file in sorted(Path("data").glob("error_*.txt")):
    record = {}
    for line in file.read_text(encoding="utf-8").splitlines():
        if ":" in line:
            key, value = line.split(":", 1)
            record[key.strip()] = value.strip()

    missing = [field for field in required if not record.get(field)]

    if missing:
        print(f"Skipped {file.name}, missing: {missing}")
    else:
        records.append(record)
        print(f"Loaded {record['Incident ID']} - {record['Pipeline']}")

print(f"Total valid incidents: {len(records)}")

import psycopg

with psycopg.connect(os.environ["DB_CONN"]) as conn:
    conn.execute("""
        CREATE TABLE IF NOT EXISTS incidents (
            id TEXT PRIMARY KEY,
            pipeline TEXT,
            error TEXT,
            cause TEXT,
            fix TEXT,
            prevention TEXT
        )
    """)

    for r in records:
        conn.execute("""
            INSERT INTO incidents VALUES (%s, %s, %s, %s, %s, %s)
            ON CONFLICT (id) DO UPDATE SET
                pipeline = EXCLUDED.pipeline,
                error = EXCLUDED.error,
                cause = EXCLUDED.cause,
                fix = EXCLUDED.fix,
                prevention = EXCLUDED.prevention
        """, [r[field] for field in required])

    total = conn.execute("SELECT COUNT(*) FROM incidents").fetchone()[0]
    print(f"Rows in database: {total}")
