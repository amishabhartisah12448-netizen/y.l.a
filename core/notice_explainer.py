from pypdf import PdfReader
from core.llm import ask_json

NOTICE_PROMPT = """You are explaining a government notice or official document to an Indian citizen in simple language.
Base your explanation ONLY on the notice text provided. Do not invent dates, departments, or requirements not present in the text.

Respond ONLY with JSON in this exact schema:
{
  "explanation": "plain-language explanation of what this notice means, 3-5 sentences",
  "important_dates": ["date and what it's for", "..."],
  "required_actions": ["action 1", "..."],
  "documents_required": ["document 1", "..."],
  "warnings": ["any important clause or caveat, or 'none noted' if nothing found"]
}"""

def extract_pdf_text(uploaded_file, max_pages=10):
    reader = PdfReader(uploaded_file)
    pages_text = []
    for i, page in enumerate(reader.pages[:max_pages]):
        text = page.extract_text() or ""
        pages_text.append((i + 1, text))
    return pages_text

def explain_notice(uploaded_file):
    pages = extract_pdf_text(uploaded_file)
    full_text = "\n\n".join(f"[Page {p}]\n{t}" for p, t in pages if t.strip())

    if not full_text.strip():
        raise ValueError("Could not extract any text from this PDF. It may be a scanned image without a text layer.")

    if len(full_text) > 8000:  # keep prompt size reasonable for long notices
        full_text = full_text[:8000]

    return ask_json(NOTICE_PROMPT, f"NOTICE TEXT:\n{full_text}", max_tokens=700)