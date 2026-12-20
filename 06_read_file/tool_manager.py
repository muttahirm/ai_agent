from tools import get_current_timestamp, generate_random_number, generate_password

def execute_tool(user_input):
    """Executes a tool based on the user input."""
    if "time" in user_input.lower():
        return get_current_timestamp()

    if "dice" in user_input.lower():
        return f"You rolled {generate_random_number()}"

    if "password" in user_input.lower():
        return generate_password()

    return None