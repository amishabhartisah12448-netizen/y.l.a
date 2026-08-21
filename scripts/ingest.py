import os
import sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import chromadb
from core.vectorstore import CHROMA_PATH, COLLECTION_NAME
from pypdf import PdfReader
from core.vectorstore import get_collection

DATA_DIR = "data"

def reset_collection():
    client = chromadb.PersistentClient(path=CHROMA_PATH)
    try:
        client.delete_collection(COLLECTION_NAME)
    except Exception:
        pass
    
def chunk_text(text, chunk_size=200, overlap=40):
    words = text.split()
    chunks = []
    start = 0
    while start < len(words):
        end = start + chunk_size
        chunk = " ".join(words[start:end])
        if chunk.strip():
            chunks.append(chunk)
        start = end - overlap
    return chunks

def read_pdf(path):
    reader = PdfReader(path)
    return [(i + 1, page.extract_text() or "") for i, page in enumerate(reader.pages)]

def read_txt(path):
    with open(path, "r", encoding="utf-8") as f:
        return [(1, f.read())]

def ingest():
    reset_collection()
    collection = get_collection()
    doc_id_counter = 0

    for category in os.listdir(DATA_DIR):
        category_path = os.path.join(DATA_DIR, category)
        if not os.path.isdir(category_path):
            continue

        for filename in os.listdir(category_path):
            file_path = os.path.join(category_path, filename)

            if filename.endswith(".pdf"):
                pages = read_pdf(file_path)
            elif filename.endswith(".txt"):
                pages = read_txt(file_path)
            else:
                continue

            print(f"Processing {filename} ({category})...")

            for page_num, page_text in pages:
                for chunk in chunk_text(page_text):
                    doc_id_counter += 1
                    collection.add(
                        ids=[f"doc_{doc_id_counter}"],
                        documents=[chunk],
                        metadatas=[{"source": filename, "category": category, "page": page_num}]
                    )

    print(f"Done. Ingested {doc_id_counter} chunks.")

if __name__ == "__main__":
    ingest()