from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import Chroma
import os
from dotenv import load_dotenv

load_dotenv()

CHROMA_PATH = "chroma_db"
API_KEY = os.getenv("OPENAI_API_KEY")

db = Chroma(
    persist_directory=CHROMA_PATH, 
    embedding_function=OpenAIEmbeddings(openai_api_key=API_KEY)
)

# Get all data from the collection
data = db.get()
print(f"Total cards in DB: {len(data['documents'])}")

# Print the first 3 cards to see the logic
for i in range(min(3, len(data['documents']))):
    print(f"\n--- CARD {i+1} ---")
    print(f"SOURCE: {data['metadatas'][i]['source']}")
    print(f"CONTENT: {data['documents'][i][:300]}...") # Show first 300 chars