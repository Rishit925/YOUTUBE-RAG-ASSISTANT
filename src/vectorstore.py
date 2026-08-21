from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

from text_splitter import chunks

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

vectorstore = FAISS.from_documents(
    chunks,
    embeddings
)

print("Vector store created successfully!")