import os
from dotenv import load_dotenv
load_dotenv()
from pathlib import Path
from dotenv import load_dotenv
from google import genai
from google.genai import types
import psycopg

load_dotenv()
client = genai.Client()
config = types.EmbedContentConfig(output_dimensionality=768)

tests = [line.split("|", 1) for line in Path("questions.txt").read_text(encoding="utf-8-sig").splitlines() if "|" in line]
tests = [(i.strip(), q.strip()) for i, q in tests if q.strip()]
top1 = top3 = 0

with psycopg.connect(os.environ["DB_CONN"]) as conn:
    for expected, question in tests:
        result = client.models.embed_content(model="gemini-embedding-2", contents=f"task: search result | query: {question}", config=config)
        vector = str(result.embeddings[0].values)
        found = [row[0] for row in conn.execute("SELECT id FROM incidents ORDER BY embedding <=> %s::vector LIMIT 3", (vector,))]
        top1 += found[0] == expected
        top3 += expected in found
        print(expected, "->", found)

print(f"Questions: {len(tests)}")
print(f"Top-1 accuracy: {top1 / len(tests):.0%}")
print(f"Top-3 accuracy: {top3 / len(tests):.0%}")
