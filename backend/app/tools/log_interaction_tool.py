from app.services.groq_service import client
from app.prompts.interaction_prompt import SYSTEM_PROMPT


def log_interaction(user_input: str):

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },
            {
                "role": "user",
                "content": user_input
            }
        ],
        temperature=0
    )

    return response.choices[0].message.content