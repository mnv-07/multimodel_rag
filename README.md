# Multimodal RAG System

### Retrieval-Augmented Generation with Text, Image, and PDF Ingestion

This project implements a **Multimodal Retrieval-Augmented Generation (RAG)** backend using **FastAPI**, **ChromaDB**, and **SentenceTransformer embeddings**.  
It allows users to upload **text**, **images**, and **PDF** files, automatically extract content, embed it into a vector database, and query it semantically.

---

## Features

✅ Upload multiple file types (TXT, PDF, JPG/PNG)  
✅ Automatic text extraction using OCR and PDF parsing  
✅ Semantic embedding using **SentenceTransformer (all-MiniLM-L6-v2)**  
✅ Vector storage and retrieval using **ChromaDB**  
✅ REST API built with **FastAPI**  
✅ JSON output with similarity scores  
✅ Modular design (ingestion, retrieval, and storage separated)

---


