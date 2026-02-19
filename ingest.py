import os
import shutil
from openai import OpenAI
from langchain_community.document_loaders import PyPDFLoader, TextLoader
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_core.documents import Document
import os
from dotenv import load_dotenv

load_dotenv()

# --- CONFIGURATION ---
# IMPORTANT: Delete your old key and paste a NEW one here.
# DO NOT share your code with this key visible!
API_KEY = os.getenv("OPENAI_API_KEY") 
CHROMA_PATH = "chroma_db"
DATA_FOLDER = "my_research_papers"

client = OpenAI(api_key=API_KEY)

def extract_logic_skeletons(text):
    """The Reader Agent: Extracts only the core logic from a page of text."""
    # We added a more forceful instruction to the AI to use the Skeleton tag
    prompt = f"""
    Analyze the following research text and identify the core logical mechanisms or concepts.
    For each concept found, create a 'Logic Skeleton' that is domain-neutral. Analyze the following research text. 
    Your task is to extract ONLY the single most important, high-level core mechanism.
    
    DO NOT break it into sub-concepts. 
    DO NOT provide more than one 'Concept' and 'Skeleton' pair.
    
    RULES:
    1. Focus on HOW things interact (causality, feedback loops, structures).
    2. Use neutral terms like 'Entity A' or 'Variable X'.
    3. Return 'NO_CONCEPT' if the text is just introduction, names, or filler.
    
    TEXT:
    {text}
    
    RETURN FORMAT:
    Concept: [Original Name]
    Skeleton: [Neutral Description]
    Context: [Short snippet of original text]
    ---
    """
    
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "system", "content": "You are a Logic Extraction Agent specialized in structural isomorphism."},
                  {"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content

def build_agentic_index(folder_path):
    # 1. Clear old database to start fresh
    if os.path.exists(CHROMA_PATH):
        print(f"Cleaning up old database at {CHROMA_PATH}...")
        shutil.rmtree(CHROMA_PATH)

    all_index_cards = []
    
    if not os.path.exists(folder_path):
        print(f"Error: Folder '{folder_path}' not found.")
        return

    # 2. Iterate through files
    for filename in os.listdir(folder_path):
        file_path = os.path.join(folder_path, filename)
        pages = []
        
        try:
            if filename.endswith(".pdf"):
                print(f"Processing PDF: {filename}")
                loader = PyPDFLoader(file_path)
                pages = loader.load()
            elif filename.endswith(".txt"):
                print(f"Processing TXT: {filename}")
                loader = TextLoader(file_path, encoding='utf-8')
                pages = loader.load()
            else:
                continue
        except Exception as e:
            print(f"Could not read {filename}: {e}")
            continue

        # 3. Process each page (This is now outside the elif, so it catches both PDF and TXT)
        for page in pages:
            raw_output = extract_logic_skeletons(page.page_content)
            
            # Split by the separator
            ideas = raw_output.split("---")
            for idea in ideas:
                # Robust check for the word 'Skeleton'
                if "skeleton" in idea.lower() and len(idea.strip()) > 10:
                    card = Document(
                        page_content=idea.strip(),
                        metadata={"source": filename}
                    )
                    all_index_cards.append(card)
                    print(f"  [+] Logic extracted from {filename}")

    # 4. Save to Vector DB
    if all_index_cards:
        print(f"Creating database with {len(all_index_cards)} cards...")
        db = Chroma.from_documents(
            all_index_cards, 
            OpenAIEmbeddings(openai_api_key=API_KEY), 
            persist_directory=CHROMA_PATH
        )
        print(f"Success! Indexed {len(all_index_cards)} unique logic concepts.")
    else:
        print("No logic concepts were found. Check if your PDFs contain selectable text.")

if __name__ == "__main__":
    build_agentic_index(DATA_FOLDER)