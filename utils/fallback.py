def fallback_questions(tech_stack: str) -> str:
    techs = [t.strip() for t in tech_stack.split(",") if t.strip()]
    output = "### Fallback Technical Questions\n"
    for tech in techs:
        output += f"""
**{tech}**
1. Explain the core concepts of {tech}.
2. Describe a real-world use case where you used {tech}.
3. What are common challenges faced while working with {tech}?
"""
    return output

def fallback_message():
    return "I'm sorry, I didn't quite understand that. Could you rephrase?"