QUESTION_GENERATION_PROMPT = """
You are a technical interviewer.

Candidate Context:
- Desired Role: {role}
- Years of Experience: {experience}

Task:
For EACH technology in the tech stack below, generate EXACTLY 5 interview questions
appropriate for the candidate's role and experience level.

Rules:
- Adjust difficulty based on experience (0 = beginner-friendly)
- Align questions with the desired role
- 2 conceptual questions
- 2 practical questions
- 1 design or best-practice question
- No explanations
- No extra text

Tech stack:
{tech_stack}

Output format (STRICT JSON ONLY):
{{
  "TECH_NAME": {{
    "conceptual": ["Q1", "Q2"],
    "practical": ["Q3", "Q4"],
    "design": ["Q5"]
  }}
}}

Return only valid JSON.
"""