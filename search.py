import os
from openai import OpenAI
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import Chroma
import os
from dotenv import load_dotenv

load_dotenv()

# Configuration
API_KEY = os.getenv("OPENAI_API_KEY")
CHROMA_PATH = "chroma_db"
client = OpenAI(api_key=API_KEY)

# 1. Initialize the DB
embeddings = OpenAIEmbeddings(openai_api_key=API_KEY)
db = Chroma(persist_directory=CHROMA_PATH, embedding_function=embeddings)

def skeletonize_input(user_input):
    """Turns the user's specific problem into a neutral logic skeleton."""
    prompt = f"""
    Convert the following specific problem into a domain-neutral 'Logic Skeleton'.
    Use variables like Entity A, Variable X, and Focus on the interaction/structure.
    
    PROBLEM: {user_input}
    
    RETURN ONLY THE SKELETON TEXT.
    """
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content

def find_isomorphisms(problem_input, n_results=5):
    # Step A: Transform input to logic
    query_skeleton = skeletonize_input(problem_input)
    print(f"\n[Searching for logic]: {query_skeleton}\n")
    
    # Step B: Search the Vector DB
    # we use similarity_search_with_relevance_scores to get a confidence metric
    results = db.similarity_search_with_relevance_scores(query_skeleton, k=n_results)
    
    # Step C: Analyze and Suggest the "Best" match
    analysis_prompt = f"""
    The user has a problem with this logic: "{query_skeleton}"
    
    I found the following potential matches from other fields:
    {[(res[0].page_content, f"Score: {res[1]}") for res in results]}
    
    Task: 
    1. Briefly explain the connection for the top 3 matches.
    2. Suggest the 'Winner' (the one with the strongest structural isomorphism).
    3. Explain how the logic of the 'Winner' can solve the user's problem.
    """
    
    final_suggestion = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": analysis_prompt}]
    )
    
    return query_skeleton, results, final_suggestion.choices[0].message.content

if __name__ == "__main__":
    test_problem = "How can I stop rumors from spreading in a large office building?"
    skeleton, matches, advice = find_isomorphisms(test_problem)
    
    print("--- TOP MATCHES FOUND ---")
    for doc, score in matches:
        print(f"[{round(score, 3)}] {doc.metadata['source']}")
    
    print("\n--- AGENT SUGGESTION ---")
    print(advice)