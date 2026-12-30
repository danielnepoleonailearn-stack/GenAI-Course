
from pathlib import Path

from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS


# File paths
INPUT_FILE = "data/tn_agri_schemes_cleaned.md"
VECTORSTORE_DIR = "vectorstore/faiss_index"


def load_documents():
    """Load the cleaned agricultural schemes document."""

    print("Loading Markdown document...")

    loader = TextLoader(
        INPUT_FILE,
        encoding="utf-8"
    )

    documents = loader.load()

    print(f"Documents loaded: {len(documents)}")

    return documents


def split_documents(documents):
    """Split documents into smaller chunks."""

    print("\nSplitting document into chunks...")

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=800,
        chunk_overlap=150,
        separators=["\n### ", "\n## ", "\n", ". ", " ", ""]
    )

    chunks = splitter.split_documents(documents)

    print(f"Total chunks created: {len(chunks)}")

    for index, chunk in enumerate(chunks[:3]):
        print(f"\nChunk {index + 1}:")
        print(chunk.page_content[:300])

    return chunks


def create_vectorstore(chunks):
    """Generate embeddings and save the FAISS index."""

    print("\nLoading HuggingFace embedding model...")

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    print("\nCreating FAISS vector database...")

    vectorstore = FAISS.from_documents(
        documents=chunks,
        embedding=embeddings
    )

    Path(VECTORSTORE_DIR).mkdir(
        parents=True,
        exist_ok=True
    )

    vectorstore.save_local(VECTORSTORE_DIR)

    print("\nFAISS vector database created successfully!")
    print(f"Saved location: {VECTORSTORE_DIR}")

    return vectorstore


def main():

    documents = load_documents()

    chunks = split_documents(documents)

    create_vectorstore(chunks)

    print("\nVector RAG preparation completed!")


if __name__ == "__main__":
    main()
