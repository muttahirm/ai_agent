# Import Path to build paths relative to this script.
from pathlib import Path

# Load all text documents for use by the retrieval step.
def load_documents():
    """Loads documents from the 'knowledge' directory and returns a list of their contents."""
    # Resolve the knowledge directory next to this Python file.
    data_dir = Path(__file__).resolve().parent / "knowledge"

    # Store the contents of each text document in a dictionary.
    documents = {}

    # Visit every text file in the knowledge directory.
    for file_path in data_dir.glob("*.txt"):
        # Read each file as UTF-8 text and add its contents to the document dictionary.
        with open(file_path, 'r', encoding='utf-8') as file:
            documents[file_path.name] = file.read()

    # Return all loaded document contents to the caller.
    return documents

# Retrieve the first document whose content contains the question text.
def retrieve(question):
    # Load all available documents before searching.
    documents = load_documents()

    # Normalize the question so matching is case-insensitive.
    question = question.lower()

    # Search each filename and document content pair.
    for filename, content in documents.items():
        # Return the matching document when the question appears in its text.
        if question in content.lower():
            return filename, content

    # Return empty values when no document contains the question text.
    return None, None