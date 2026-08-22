from core.llm import ask_json
from core.rag import search

SCHEME_PROMPT = """You are a government scheme eligibility checker for Indian citizens.
Answer ONLY using the SOURCES provided below about government schemes. Do not invent eligibility criteria, documents, or scheme names not present in the sources.
Based on the citizen's profile, determine likely eligibility for schemes described in the sources.

Respond ONLY with JSON in this exact schema:
{
  "verdict": "likely eligible" | "potentially eligible" | "likely not eligible" | "insufficient information",
  "scheme_name": "name of the closest matching scheme from the sources",
  "conditions_met": ["condition 1", "..."],
  "conditions_missing": ["condition or info still needed", "..."],
  "required_documents": ["document 1", "..."],
  "application_steps": ["step 1", "..."],
  "sources": [{"title": "source filename", "reference": "Article 21 or page 3"}]
}"""

def check_eligibility(age, state, occupation, income):
    profile = f"Age: {age}\nState: {state}\nOccupation: {occupation}\nAnnual income: ₹{income}"
    passages = search(profile, k=3, category="schemes")
    context = "\n\n".join(
        f"[Source: {p['source']}, {p['reference']}]\n{p['text']}"
        for p in passages
    )
    user_prompt = f"CITIZEN PROFILE:\n{profile}\n\nSOURCES:\n{context}"
    return ask_json(SCHEME_PROMPT, user_prompt, max_tokens=600)