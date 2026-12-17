from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
text = ["Dog is a domesticated carnivore of the family Canidae."
        , "Dogs are also used in various roles such as police work, search and rescue, therapy, and as service animals.",
        "Cat is a small, furry animal",
        "Pizza is a tasty food"]

##text_splitter = RecursiveCharacterTextSplitter(
  ##  chunk_size=100, chunk_overlap=20)
##chunks = text_splitter.split_text(text)

embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

vector_store = FAISS.from_texts(text, embeddings)
vector_store.save_local("vector_store")

