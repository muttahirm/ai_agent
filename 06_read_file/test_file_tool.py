from pathlib import Path
from tools import read_text_file

notes_path = Path(__file__).resolve().parent / "data" / "shopping_list.txt"
text = read_text_file(notes_path)

print(text)