from core.llm import ask_json

CLASSIFY_PROMPT = """You are a classifier for a civic-help assistant in India.
Read the citizen's problem (it may mix Hindi and English) and classify it.
Respond ONLY with JSON in this exact format:
{"category": "tenant", "location": "Bihar", "issue_short": "short 3-6 word summary"}
category must be one of: tenant, rti, consumer, scheme, notice, other.
If location isn't mentioned, use "unspecified"."""

def classify(problem_text):
    return ask_json(CLASSIFY_PROMPT, problem_text, max_tokens=300)


RTI_EXTRACT_PROMPT = """Extract structured details from a citizen's RTI information request.
Respond ONLY with JSON in this exact format:
{"department": "likely government department", "information": "what info is being requested", "period": "time period, or 'not specified'", "location": "location/ward/state, or 'not specified'"}"""

def extract_rti_details(question_text):
    return ask_json(RTI_EXTRACT_PROMPT, question_text, max_tokens=300)