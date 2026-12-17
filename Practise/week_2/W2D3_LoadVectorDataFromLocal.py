from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings

vector_store = FAISS.load_local("vector_store", 
                HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2"), 
                allow_dangerous_deserialization=True)

query = "What is a dog?"
results = vector_store.similarity_search(query, k=2)

print("Query:", query)
print("Results:")
for result in results:
    print("-", result.page_content)
