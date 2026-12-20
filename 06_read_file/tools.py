from datetime import datetime
import random
import secrets
import string
from pathlib import Path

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

def read_text_file(file_path):
    """Reads the content of a text file and returns it as a string."""
    try:
        #'r' mode is used to read the file
        #'w' mode is used to write to the file (overwrites existing content)
        #'a' mode is used to append to the file (adds content to the end)
        #'b' mode is used for binary files (e.g., images, PDFs)
        # 'x' mode is used to create a new file (fails if the file already exists)
        # 't' mode is used for text files (default mode)
        # 'r+' mode is used for reading and writing to the file
        # 'w+' mode is used for writing and reading to the file (overwrites existing content)
        # 'a+' mode is used for appending and reading to the file (adds content to the end)
        # 'rb' mode is used for reading binary files
        # 'wb' mode is used for writing binary files (overwrites existing content)
        # 'ab' mode is used for appending binary files (adds content to the end)
        # 'r+b' mode is used for reading and writing binary files
        # 'w+b' mode is used for writing and reading binary files (overwrites existing content)
        # 'a+b' mode is used for appending and reading binary files (adds content to the end)
        # 'rt' mode is used for reading text files (default mode)
        # 'wt' mode is used for writing text files (overwrites existing content)
        # 'at' mode is used for appending text files (adds content to the end)
        # 'r+t' mode is used for reading and writing text files
        # 'w+t' mode is used for writing and reading text files (overwrites existing content)
        # 'a+t' mode is used for appending and reading text files (adds content to the end)
        # 'x+t' mode is used for creating a new text file (fails if the file already exists)
        # 'x+b' mode is used for creating a new binary file (fails if the file already exists)
        #with - statement is used to open the file and automatically close it after the block of code is executed
        with open(file_path, 'r') as file:
            #reads the entire content of the file and returns it as a string
            content = file.read()
            return content
    except FileNotFoundError:
        return f"Error: The file '{file_path}' was not found."
    except Exception as e:
        return f"An error occurred while reading the file: {e}"