import os
import re
import sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import fitz  # PyMuPDF
import chromadb
from core.vectorstore import get_collection, CHROMA_PATH, COLLECTION_NAME

DATA_DIR = "data"
MIN_STRUCTURED_MATCHES = 8

SECTION_PATTERN = re.compile(r'(?:^|\n)\s*(\d{1,3}[A-Z]{0,2})\.\s+(?=[A-Z])', re.MULTILINE)

# Legacy Indian-language fonts without a proper Unicode map (common in older diglot govt PDFs)
# extract as garbled accented-Latin noise instead of real text. Strip anything outside
# standard English text, numbers, and common punctuation.
ALLOWED_CHARS = re.compile(r'[^A-Za-z0-9\s.,;:()\-\'"\u2013\u2014/&%₹]')


def clean_text(text):
    text = ALLOWED_CHARS.sub(' ', text)
    text = re.sub(r'\s+', ' ', text)
    return text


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
    """PyMuPDF instead of pypdf — preserves line breaks and reading order far more
    reliably on dense, real-world government PDFs, which article/section detection depends on."""
    doc = fitz.open(path)
    pages = [(i + 1, page.get_text()) for i, page in enumerate(doc)]
    doc.close()
    return pages


def read_txt(path):
    with open(path, "r", encoding="utf-8") as f:
        return [(1, f.read())]


def chunk_document(pages, category):
    full_text = clean_text("\n".join(text for _, text in pages))
    matches = list(SECTION_PATTERN.finditer(full_text))

    if len(matches) >= MIN_STRUCTURED_MATCHES:
        label = "Article" if category == "constitution" else "Section"
        results = []
        for i, match in enumerate(matches):
            start = match.start()
            end = matches[i + 1].start() if i + 1 < len(matches) else len(full_text)
            num = match.group(1)
            body = full_text[start:end].strip()
            if body and len(body) < 5000:  # an absurdly long "article" usually means a missed boundary
                results.append((body, {"reference": f"{label} {num}"}))
        return results, True

    results = []
    for page_num, page_text in pages:
        for chunk in chunk_text(clean_text(page_text)):
            results.append((chunk, {"page": page_num}))
    return results, False


def ingest():
    reset_collection()
    collection = get_collection()

    all_ids, all_documents, all_metadatas = [], [], []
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

            chunks, was_structured = chunk_document(pages, category)
            mode = "article/section-based" if was_structured else "fixed-size"
            print(f"Processing {filename} ({category})... {mode}, {len(chunks)} chunks")

            for chunk_body, extra_meta in chunks:
                doc_id_counter += 1
                all_ids.append(f"doc_{doc_id_counter}")
                all_documents.append(chunk_body)
                meta = {"source": filename, "category": category}
                meta.update(extra_meta)
                all_metadatas.append(meta)

    print(f"\nEmbedding and storing {len(all_ids)} chunks...")
    BATCH_SIZE = 500
    for i in range(0, len(all_ids), BATCH_SIZE):
        collection.add(
            ids=all_ids[i:i+BATCH_SIZE],
            documents=all_documents[i:i+BATCH_SIZE],
            metadatas=all_metadatas[i:i+BATCH_SIZE]
        )
    print(f"Done. Ingested {doc_id_counter} chunks.")


if __name__ == "__main__":
    ingest()