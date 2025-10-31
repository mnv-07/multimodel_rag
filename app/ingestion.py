import io, datetime
from PIL import Image
import pdfplumber
import pytesseract
from sentence_transformers import SentenceTransformer
from app.database import collection

model = SentenceTransformer("all-MiniLM-L6-v2")

async def process_file(uploaded_file):
    filename = uploaded_file.filename
    ext = filename.split(".")[-1].lower()
    content = ""

    data = await uploaded_file.read()

    if ext in ["txt"]:
        content = data.decode("utf-8", errors="ignore")
    elif ext in ["jpg","jpeg","png"]:
        img = Image.open(io.BytesIO(data))
        content = pytesseract.image_to_string(img)
    elif ext == "pdf":
        with pdfplumber.open(io.BytesIO(data)) as pdf:
            for page in pdf.pages:
                txt = page.extract_text()
                if txt:
                    content += txt + "\n"
    else:
        return {"error": "unsupported file type"}

    # basic chunking (break large text into 1000-char pieces)
    chunks = [content[i:i+1000] for i in range(0, len(content), 1000)] or [content]
    embeddings = [model.encode(c).tolist() for c in chunks]

    metadatas = []
    for i, c in enumerate(chunks):
        metadatas.append({
            "filename": filename,
            "chunk": i,
            "text_preview": c[:200],
            "type": ext,
            "timestamp": str(datetime.datetime.now())
        })

    ids = [f"{uploaded_file.filename}_chunk_{i}" for i in range(len(chunks))]
    collection.add(documents=chunks, embeddings=embeddings, metadatas=metadatas, ids=ids)
    return {"filename": filename, "chunks": len(chunks)}
