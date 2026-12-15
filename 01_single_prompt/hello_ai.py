# Imports the OpenAI class from the openai module, which is used to interact with the OpenAI API.
from openai import OpenAI
# Imports the load_dotenv function from the dotenv module, which is used to load environment variables from a .env file.
from dotenv import load_dotenv
#imports the os module, which provides a way to interact with the operating system, including accessing environment variables.
import os

# Loads environment variables from the .env file into the program's environment.
load_dotenv()
# Creates an instance of the OpenAI class, initializing it with the base URL and API key retrieved from the environment variables. This instance will be used to make requests to the OpenAI API.
client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

# Sends a request to the OpenAI API to create a chat completion using the specified model and a user message asking about Artificial Intelligence. The response is stored in the variable 'response'.
response = client.chat.completions.create(
    model=os.getenv("MODEL"),
    messages=[{"role": "user", "content": "Explain python to a 12-year-old?"}],
)

print(response.choices[0].message.content)