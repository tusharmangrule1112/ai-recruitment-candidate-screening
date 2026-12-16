
import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

api_key = os.getenv("LLM_API_KEY")
model = os.getenv("LLM_MODEL")

if not api_key:
    print("ERROR: Groq API key is missing")
    raise SystemExit(1)

try:
    client = Groq(api_key=api_key)

    response = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "user", "content": "Reply only: Groq connected successfully"}
        ],
        temperature=0
    )

    print("SUCCESS: Groq API connected!")
    print(response.choices[0].message.content)

except Exception as e:
    print("Groq connection failed:", str(e))
