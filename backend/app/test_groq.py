from app.services.groq_service import client

response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[
        {
            "role": "user",
            "content": "Say Hello Divya Shree"
        }
    ]
)

print(response.choices[0].message.content)