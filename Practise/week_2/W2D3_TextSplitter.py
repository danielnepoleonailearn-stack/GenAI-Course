from langchain_text_splitters import RecursiveCharacterTextSplitter

text = "Hello world!"
# Create a RecursiveCharacterTextSplitter instance
text_splitter = RecursiveCharacterTextSplitter(chunk_size=3,
                                                chunk_overlap=1)

# Split the text into chunks
chunks = text_splitter.split_text(text)
print("Text chunks:", chunks)

chunks1 = text_splitter.split_document()