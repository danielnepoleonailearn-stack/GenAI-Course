from langchain_community.document_loaders import TextLoader

# Create a TextLoader instance
loader = TextLoader("sample_text_file.txt")
documents = loader.load()

context = documents[0].page_content

print("Loaded text content:", context)
print("Number of documents loaded:", len(documents))
