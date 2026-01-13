import os
from groq import Groq

import os
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def call_groq(prompt: str, model: str = "llama-3.1-8b-instant") -> str:
    response = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": "You are a professional technical hiring assistant."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.3
    )
    return response.choices[0].message.content