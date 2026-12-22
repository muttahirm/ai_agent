from openai import OpenAI
from dotenv import load_dotenv
import os
from similarity import cosine_similarity

load_dotenv()

client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY"),
)

# text1="Python is a versatile programming language used for web development, data analysis, artificial intelligence, and more."

# response1 = client.embeddings.create(
#     model=os.getenv("EMBEDDING_MODEL"),
#     input=text1
# )

# result1 = response1.data[0].embedding

# text2="Python is a high-level programming language known for its simplicity and readability, making it popular among developers."

# response2 = client.embeddings.create(
#     model=os.getenv("EMBEDDING_MODEL"),
#     input=text2
# )

# result2 = response2.data[0].embedding

# print("Embedding vector for text1:", result1)
# print("Embedding vector for text2:", result2)
# print("Embedding vector type:", type(result1))
# print("Embedding vector length:", len(result1))
# print("Embedding vector type:", type(result2))
# print("Embedding vector length:", len(result2))

# score = cosine_similarity(result1, result2)
# print("Score:", score)

def create_embedding(content):
    embedding1 = client.embeddings.create(
        model=os.getenv("EMBEDDING_MODEL"),
        input=content
        ).data[0].embedding
    return embedding1