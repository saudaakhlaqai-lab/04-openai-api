from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI()

response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {
            "role": "system",
            "content": "You are a helpful Python teacher.",
        },
        {
            "role": "user",
            "content": "Explain Python in one sentence.",
        },
    ],
)

answer = response.choices[0].message.content
print(answer)
