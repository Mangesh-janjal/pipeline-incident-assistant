import os
from dotenv import load_dotenv
load_dotenv()
from dotenv import load_dotenv
from google import genai
from google.genai import types
import psycopg

load_dotenv()
client = genai.Client()
config = types.EmbedContentConfig(output_dimensionality=768)

with psycopg.connect(os.environ["DB_CONN"]) as conn:
    conn.execute("ALTER TABLE incidents ADD COLUMN IF NOT EXISTS embedding vector(768)")

    rows = conn.execute("SELECT id, pipeline, error, cause, fix FROM incidents ORDER BY id").fetchall()

    for id, pipeline, error, cause, fix in rows:
        text = f"title: {pipeline} | text: {error} {cause} {fix}"
        result = client.models.embed_content(model="gemini-embedding-2", contents=text, config=config)
        vector = str(result.embeddings[0].values)
        conn.execute("UPDATE incidents SET embedding = %s::vector WHERE id = %s", (vector, id))
        print(f"Embedded {id}")

    total = conn.execute("SELECT COUNT(embedding) FROM incidents").fetchone()[0]
    print(f"Incidents with embeddings: {total}")
