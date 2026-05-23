import chromadb
import ollama


client = chromadb.PersistentClient(path="./chroma_db")


collection = client.get_or_create_collection(name="recipes")


text = """
Mhajeb dough should be stretched until semi-translucent before cooking.
"""


response = ollama.embed(
model="nomic-embed-text",
input=text
)

embedding = response["embeddings"][0]


collection.add(
documents=[text],
embeddings=[embedding],
ids=["mhajeb_1"]
)

print("Stored successfully!")
