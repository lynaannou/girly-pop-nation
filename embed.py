import ollama

response = ollama.embed(
model='nomic-embed-text',
input='Mhajeb dough should be stretched until translucent'
)

print(response["embeddings"][0][:10])
