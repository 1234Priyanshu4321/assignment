import json
from llm.groq_client import call_groq
from llm.prompts import QUESTION_GENERATION_PROMPT
from services.fallback import fallback_questions

def generate_questions(tech_stack: str, role: str, experience: str):
    if not tech_stack:
        return None

    prompt = QUESTION_GENERATION_PROMPT.format(
        tech_stack=tech_stack,
        role=role,
        experience=experience
    )

    try:
        response = call_groq(prompt)
        return json.loads(response)
    except Exception:
        return fallback_questions(tech_stack)
