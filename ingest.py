import json
import chromadb
import ollama

with open("recipes.json", "r", encoding="utf-8") as f:
    recipes = json.load(f)

client = chromadb.PersistentClient(path="./chroma_db")

collection = client.get_or_create_collection(
    name="algerian_recipes"
)

chunk_count = 0
for recipe in recipes:

    dish = recipe.get("dish")
    region = recipe.get("region")
    difficulty = recipe.get("difficulty")

    steps = recipe.get("steps", [])

    for step in steps:

        chunk_text = step["instruction"]

        response = ollama.embed(
            model="nomic-embed-text",
            input=chunk_text
        )

        embedding = response["embeddings"][0]

        metadata = {
        "dish": str(dish) if dish else "",
        "region": str(region) if region else "",
        "difficulty": str(difficulty) if difficulty else "",
        "step": int(step["step"]),
        "title": str(step["title"])
}

        chunk_id = f"{dish}_{step['step']}"

        collection.add(
            documents=[chunk_text],
            embeddings=[embedding],
            metadatas=[metadata],
            ids=[chunk_id]
        )

        chunk_count += 1

print(f"Stored {chunk_count} chunks successfully!")