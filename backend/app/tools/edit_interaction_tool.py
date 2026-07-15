import json

from app.services.groq_service import client
from app.prompts.edit_prompt import SYSTEM_PROMPT


def edit_interaction(user_input):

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

    return json.loads(response.choices[0].message.content)