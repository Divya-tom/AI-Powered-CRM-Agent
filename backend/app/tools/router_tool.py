from app.services.groq_service import client
from app.prompts.router_prompt import SYSTEM_PROMPT


def classify_intent(user_input):

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        temperature=0,
        messages=[
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },
            {
                "role": "user",
                "content": user_input
            }
        ]
    )

    return response.choices[0].message.content.strip().upper()