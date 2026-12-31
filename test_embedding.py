from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client()

result = client.models.embed_content(
    model="gemini-embedding-2",
    contents="Column customer_id not found in source file.",
    config=types.EmbedContentConfig(output_dimensionality=768),
)

vector = result.embeddings[0].values
print("Numbers in embedding:", len(vector))
print("First 5:", vector[:5])