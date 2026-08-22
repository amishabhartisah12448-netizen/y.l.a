from core.llm import ask_json
from core.rag import search

SCHEME_PROMPT = """You are a government scheme eligibility checker for Indian citizens.
Answer ONLY using the SOURCES provided below about government schemes. Do not invent eligibility criteria, documents, or scheme names not present in the sources.

First decide: do the SOURCES actually contain a scheme relevant to this citizen's question/profile?
Set "grounded" to true only if they do. If nothing relevant is present, set "grounded" to false.

Respond ONLY with JSON in this exact schema:
{
  "grounded": true,
  "verdict": "likely eligible" | "potentially eligible" | "likely not eligible" | "insufficient information",
  "scheme_name": "name of the closest matching scheme from the sources",
  "conditions_met": ["condition 1", "..."],
  "conditions_missing": ["condition or info still needed", "..."],
  "required_documents": ["document 1", "..."],
  "application_steps": ["step 1", "..."]
}"""

def check_eligibility(scheme_query, age, state, occupation, income):
    # Search on the scheme name/topic FIRST — that's the strongest signal against
    # a corpus of hundreds of narrow, single-scheme documents.
    profile = f"Scheme: {scheme_query}\nAge: {age}\nState: {state}\nOccupation: {occupation}\nAnnual income: ₹{income}"
    passages = search(profile, k=12, category="schemes")  # bumped from 3 → 12

    context = "\n\n".join(
        f"[Source: {p['source']}, {p['reference']}]\n{p['text']}"
        for p in passages
    )

    user_prompt = f"CITIZEN PROFILE:\n{profile}\n\nSOURCES:\n{context}"
    result = ask_json(SCHEME_PROMPT, user_prompt, max_tokens=600)
    return result, passages