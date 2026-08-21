import json
import streamlit as st
from groq import Groq

MODEL = "openai/gpt-oss-120b"

def get_client():
    return Groq(api_key=st.secrets["GROQ_API_KEY"])

def ask(system_prompt, user_prompt, json_mode=False, max_tokens=1024):
    client = get_client()
    kwargs = {"reasoning_effort": "low"}  # keeps thinking tokens minimal so max_tokens covers the real answer
    if json_mode:
        kwargs["response_format"] = {"type": "json_object"}
        kwargs["reasoning_format"] = "hidden"  # required by Groq when combining reasoning models with JSON mode
    response = client.chat.completions.create(
        model=MODEL,
        max_tokens=max_tokens,
        temperature=0.2,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ],
        **kwargs
    )
    return response.choices[0].message.content

def ask_json(system_prompt, user_prompt, max_tokens=800):
    raw = ask(system_prompt, user_prompt, json_mode=True, max_tokens=max_tokens)
    try:
        return json.loads(raw)
    except json.JSONDecodeError:
        raise ValueError(f"Model did not return valid JSON. Raw output:\n{raw}")