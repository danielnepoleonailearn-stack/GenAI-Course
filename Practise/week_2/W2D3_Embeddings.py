from langchain_huggingface import HuggingFaceEmbeddings

# Create a HuggingFaceEmbeddings instance
embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

vector = embeddings.embed_query("Hello world!")
print("Embedding vector:", vector[:5])  # Print the first 5 dimensions of the embedding vector