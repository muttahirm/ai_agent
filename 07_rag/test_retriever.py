#Previous test case
# # Import the function that loads text files from the knowledge directory.
# from retriever import load_documents

# # Call the loader and store the result as a dictionary of filename-to-content pairs.
# documents = load_documents()

# # Iterate over every filename/content pair and include a numeric position.
# for index, (name, text) in enumerate(documents.items(), start=1):
#     # Print the document number and filename as the header.
#     print(f"{index}. {name}")

#     # Separate the header from the document text.
#     print("-" * 40)

#     # Display the loaded file content.
#     print(text)

#     # Add a separator after each document.
#     print("-" * 40)

#Current test case

# Import the function that searches loaded documents for matching text.
from retriever import retrieve

# Search for the question and unpack the matching filename and content.
filename, content = retrieve("machine learning")

# Print the name of the matching document.
print(filename)
# Add a blank line between the filename and document content.
print()
# Print the matching document content.
print(content)
