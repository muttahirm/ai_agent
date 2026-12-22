from openai import OpenAI
from dotenv import load_dotenv
import os
from pathlib import Path
from retriever import load_documents
from test_embedding import create_embedding
from similarity import cosine_similarity


load_dotenv()

documents = load_documents()

document_embeddings = {}

for filename, content in documents.items():
    document_embeddings[filename] = create_embedding(content)

client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

while True:
    user_input = input("\n You : ").strip()

    if user_input.lower() in ["exit", "quit"]:
        break

    question_embedding = create_embedding(user_input)

    best_score = -1

    best_document = None

    for filename, embedding in document_embeddings.items():
        score = cosine_similarity(
            question_embedding,
            embedding
        )

        if score > best_score:
            best_score = score
            best_document = filename

    context = documents[best_document]

    prompt = f"""
    Answer the question using only
    the following information.

    Context:

    {context}

    Question:

    {user_input}
    """

    response = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    ai_reply = response.choices[0].message.content

    print("\nAI :", ai_reply)
