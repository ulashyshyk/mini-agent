from openai import OpenAI
import os

AI_MODEL="gemini-3.5-flash-lite"
client = OpenAI(
    api_key=os.environ["GEMINI_API_KEY"],
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)
res = client.chat.completions.create(
    model=AI_MODEL, 
    messages=[
        {"role": "user", "content": "Run the tests"}    
    ]
)

print(res.choices[0].message.content)

