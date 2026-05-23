import chromadb
import ollama

client = chromadb.PersistentClient(path="./chroma_db")

collection = client.get_collection(
    name="algerian_recipes"
)

query = "How do I know if mhajeb dough is thin enough?"

response = ollama.embed(
    model="nomic-embed-text",
    input=query
)

query_embedding = response["embeddings"][0]

results = collection.query(
    query_embeddings=[query_embedding],
    n_results=3
)

# Print results
for doc, metadata in zip(
    results["documents"][0],
    results["metadatas"][0]
):

    print("\n-------------------")
    print("DOCUMENT:")
    print(doc)

    print("\nMETADATA:")
    print(metadata)