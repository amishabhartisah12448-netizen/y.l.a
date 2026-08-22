from core.llm import ask_json
from core.rag import search

ACTION_PLAN_PROMPT = """You are a civic rights assistant for Indian citizens.
Answer ONLY using the SOURCES provided below. Do not invent laws, deadlines, department names, or URLs.
If the sources don't fully cover the question, say so in the warnings field rather than guessing.

Respond ONLY with JSON in this exact schema:
{
  "summary": "2-3 sentence plain-language summary of the situation",
  "rights": ["right or remedy 1", "..."],
  "documents": ["evidence/document needed 1", "..."],
  "authority": "which authority/department to approach",
  "action_plan": ["step 1", "step 2", "..."],
  "warnings": ["any caveat or missing info"],
  "sources": [{"title": "source filename", "reference": "Article 21 or page 3"}]
}"""

def get_action_plan(problem_text):
    passages = search(problem_text, k=3)
    context = "\n\n".join(
        f"[Source: {p['source']}, {p['reference']}]\n{p['text']}"
        for p in passages
    )
    user_prompt = f"CITIZEN PROBLEM:\n{problem_text}\n\nSOURCES:\n{context}"
    return ask_json(ACTION_PLAN_PROMPT, user_prompt, max_tokens=800)