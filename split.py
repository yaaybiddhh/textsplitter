from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

# 1. Provide the Path
file_path = "C:\\Users\\yaayb\\Downloads\\bidhyapdf.pdf"
loader = PyPDFLoader(file_path)

# 2. Load the data
docs = loader.load()

# 3. Use your Splitter logic
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200,
    add_start_index=True,
)

all_splits = text_splitter.split_documents(docs)
print(all_splits[:2])

print(f"Successfully split {file_path} into {len(all_splits)} chunks.")