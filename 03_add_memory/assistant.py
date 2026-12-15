from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

print("=" * 40)
print("      My AI Assistant")
print("=" * 40)

messages = []

while True:
    user_input = input("\n You : ").strip()

    if user_input.lower() in ["exit", "quit"]:
        break

    messages.append({"role": "user", "content": user_input})

    response = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=messages
    )

    ai_reply = response.choices[0].message.content

    print("\nAI :", ai_reply)

    messages.append({"role": "assistant", "content": ai_reply})

# for message in messages:
#     print(f"{message['role'].capitalize()} : {message['content']}")
# for message in messages:
#     print(f"{message['role'].title()} : {message['content']}")

messages.clear()