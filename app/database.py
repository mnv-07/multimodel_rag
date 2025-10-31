import chromadb
from chromadb.config import Settings

client = chromadb.Client(Settings(persist_directory="./chroma_store"))
collection = client.get_or_create_collection("documents")
