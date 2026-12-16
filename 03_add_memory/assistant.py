# Import the OpenAI client and environment-variable helpers.
from openai import OpenAI
from dotenv import load_dotenv
import os

# Load configuration values from the project .env file.
load_dotenv()

# Create the client and point it to the configured Ollama-compatible endpoint.
client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

# Display a simple title banner for the assistant.
print("=" * 40)
print("      My AI Assistant")
print("=" * 40)

# Store the conversation as role/content dictionaries for Ollama.
messages = []

# Keep accepting prompts until the user enters an exit command.
while True:
    # Read and normalize the user's input.
    user_input = input("\n You : ").strip()

    # Stop the loop without sending exit or quit to the model.
    if user_input.lower() in ["exit", "quit"]:
        break

    # Add the user prompt to the conversation history.
    messages.append({"role": "user", "content": user_input})

    # Send the full conversation to the configured model.
    response = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=messages
    )

    # Extract the assistant's reply from the API response.
    ai_reply = response.choices[0].message.content

    # Show the assistant's reply in the terminal.
    print("\nAI :", ai_reply)

    # Add the reply to history so later prompts include it.
    messages.append({"role": "assistant", "content": ai_reply})

# Optional transcript formatting example: capitalize the role names.
# for message in messages:
#     print(f"{message['role'].capitalize()} : {message['content']}")

# Optional transcript formatting example: title-case the role names.
# for message in messages:
#     print(f"{message['role'].title()} : {message['content']}")

# Clear the in-memory conversation after the loop ends.
messages.clear()