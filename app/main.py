from fastapi import FastAPI, UploadFile, File
from typing import List
from app.ingestion import process_file
from app.retrieval import query_docs
from fastapi.responses import HTMLResponse

app = FastAPI(title="Multimodal RAG")


@app.get("/", response_class=HTMLResponse)
async def root():
    return """
    <html>
        <head>
            <title>FastAPI RAG Server</title>
        </head>
        <body style="background-color:#111;color:#00FF99;font-family:Arial;text-align:center;padding-top:100px;">
            <h1>🚀 I AM RUNNING</h1>
            <p>FastAPI Multimodal RAG Server is Alive and Listening on Port 8081</p>
        </body>
    </html>
    """


@app.post("/upload")
async def upload(files: List[UploadFile] = File(...)):
    results = []
    for file in files:
        res = await process_file(file)
        results.append({"filename": file.filename, "detail": res})
    return {"status": "ok", "files": results}

@app.post("/query")
async def query(q: str):
    return query_docs(q)
