# import os
# from langchain.document_loaders import TextLoader
# from langchain.schema import Document
# from langchain.text_splitter import RecursiveCharacterTextSplitter
# from langchain.vectorstores import FAISS
# from langchain.embeddings import HuggingFaceEmbeddings

# # Step 1: Load plain text file
# loader = TextLoader("/Users/sayantanmandal/DM_PLAN/webIRIDM/IRIDM_Details.txt", encoding="utf-8")
# documents = loader.load()

# # Step 2: Split text into smaller chunks
# splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
# split_docs = splitter.split_documents(documents)

# # Step 3: Create embeddings and vector store
# embedding = HuggingFaceEmbeddings(model_name="sentence-transformers/all-mpnet-base-v2")
# vectorstore = FAISS.from_documents(split_docs, embedding)

# # Step 4: Save vector store to disk
# vectorstore.save_local("vectorstore_txt", index_name="faiss_index")
# print("✅ Vectorstore built and saved to 'vectorstore_txt/faiss_index.faiss'")

import os
from langchain.document_loaders import TextLoader
from langchain.schema import Document
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.vectorstores import FAISS
from langchain.embeddings import HuggingFaceEmbeddings

# Step 1: Load plain text file
file_path = "/Users/sayantanmandal/Disaster_Plan/webIRIDM/IRIDM_Details.txt"
loader = TextLoader(file_path, encoding="utf-8")
documents = loader.load()

# Step 2: Split text into smaller chunks
splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
split_docs = splitter.split_documents(documents)

# Step 3: Create embeddings and vector store
embedding = HuggingFaceEmbeddings(model_name="sentence-transformers/all-mpnet-base-v2")
vectorstore = FAISS.from_documents(split_docs, embedding)

# Step 4: Save vector store in the same folder as the input file
save_folder = os.path.dirname(file_path)
vectorstore.save_local(save_folder, index_name="faiss_index")

print(f"✅ Vectorstore built and saved to '{save_folder}/faiss_index.faiss'")