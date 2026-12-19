from datetime import datetime
import random
import secrets
import string

def get_current_timestamp():
    """Returns the current timestamp as a string in the format YYYY-MM-DD HH:MM:SS."""
    # return datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    return datetime.now().strftime("%d-%m-%Y %I:%M:%S %p")

def generate_random_number():
    """Generates a random number."""
    return random.randint(1, 6)

def generate_password(length=12):
    # complex password generator
    # """Generates a random password of specified length."""
    # if length < 4:
    #     raise ValueError("Password length should be at least 4 characters.")

    # # Ensure the password has at least one lowercase, one uppercase, one digit, and one special character
    # password = [
    #     secrets.choice(string.ascii_lowercase),
    #     secrets.choice(string.ascii_uppercase),
    #     secrets.choice(string.digits),
    #     secrets.choice(string.punctuation)
    # ]

    # # Fill the rest of the password length with random choices from all character sets
    # if length > 4:
    #     characters = string.ascii_letters + string.digits + string.punctuation
    #     password += [secrets.choice(characters) for _ in range(length - 4)]

    # # Shuffle the password list to ensure randomness and convert it to a string
    # random.shuffle(password)
    # return ''.join(password)

    #simple password generator
    """Generates a secure random password"""
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ""
    for _ in range(length):
        password += secrets.choice(characters)
    return password