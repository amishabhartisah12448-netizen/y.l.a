from core.llm import ask

RTI_SYSTEM_PROMPT = """You are drafting a formal RTI (Right to Information) application for an Indian citizen.
Address it to the Public Information Officer, formal and respectful tone.
Base specific questions ONLY on the information given — do not invent departments, dates, or facts.
Output plain text only, no JSON, no markdown formatting."""

def draft_rti(department, information_needed, period, location):
    user_prompt = f"""Department: {department}
Information requested: {information_needed}
Time period: {period}
Location: {location}

Write the complete RTI application: salutation, subject line, 2-4 numbered specific questions, closing."""
    return ask(RTI_SYSTEM_PROMPT, user_prompt, max_tokens=500)


COMPLAINT_SYSTEM_PROMPT = """You are drafting a formal written complaint/demand letter for an Indian citizen.
Firm, polite, formal tone. Base it only on the details given.
Output plain text only, no JSON, no markdown."""

def draft_complaint(problem_text, authority, action_plan):
    steps = "\n".join(f"- {s}" for s in action_plan)
    user_prompt = f"""Citizen's problem: {problem_text}
Authority/recipient: {authority}
Relevant steps already identified:
{steps}

Write a formal complaint/demand letter the citizen can send."""
    return ask(COMPLAINT_SYSTEM_PROMPT, user_prompt, max_tokens=500)