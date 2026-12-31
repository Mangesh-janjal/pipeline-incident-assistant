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

context = ""
for id, error, fix, similarity in rows:
    context += f"{id}: Error: {error} Fix: {fix}\n"

prompt = f"""You help data engineers fix pipeline problems.
Use only the incidents below. Mention the incident ID you used.
If none of them match the problem, say "No matching incident found."

Incidents:
{context}
Problem: {question}
"""

answer = client.models.generate_content(model="gemini-3.5-flash-lite", contents=prompt)
print("\n--- AI Answer ---")
print(answer.text)
