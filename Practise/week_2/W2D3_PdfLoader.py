from langchain_community.document_loaders import PyPDFLoader

# Create a PyPDFLoader instance
loader = PyPDFLoader("pass.pdf")
# Load the PDF document
documents = loader.load()
for doc in documents:
    print("Loaded PDF content:", doc.page_content)
print("Metadata of the first document:", documents[0].metadata)