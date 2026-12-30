from openai import OpenAI
from dotenv import load_dotenv

import os

load_dotenv()

client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

def choose_tool(user_request):
    planner_prompt=f"""
    You are an AI planner

    Available tools:
    1. get_current_time
        Use when the user asks for the current date or time
    2. roll_dice
        User when the user ask to roll a dice
    3. generate_password
        Use when the user wants a secure password
    If no tool is required, return:
        none

    Return only the tool name

    User request:
    {user_request}
    """

    response = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=[
            {
                "role": "system",
                "content": "You are an AI planner"
            },
            {
                "role": "user",
                "content": planner_prompt
            }
        ]
    )

    tool = response.choices[0].message.content.lower().strip()

    print(f"tool in planner : {tool}")

    available_tools = {"get_current_time", "roll_dice", "generate_password", "none"}

    if tool in available_tools:
        return tool

    return "none"