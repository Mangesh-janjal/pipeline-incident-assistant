import os
from dotenv import load_dotenv
load_dotenv()
from dotenv import load_dotenv
from google import genai
from google.genai import types
import psycopg

load_dotenv()
client = genai.Client()

question = input("Describe your problem: ")

result = client.models.embed_content(
    model="gemini-embedding-2",
    contents=f"task: search result | query: {question}",
    config=types.EmbedContentConfig(output_dimensionality=768),
)
vector = str(result.embeddings[0].values)

with psycopg.connect(os.environ["DB_CONN"]) as conn:
    rows = conn.execute("""
        SELECT id, error, fix, 1 - (embedding <=> %s::vector) AS similarity
        FROM incidents
        ORDER BY embedding <=> %s::vector
        LIMIT 3
    """, (vector, vector)).fetchall()

for id, error, fix, similarity in rows:
    print(f"\n{id}  (similarity: {similarity:.2f})")
    print(f"Error: {error}")
    print(f"Fix: {fix}")
