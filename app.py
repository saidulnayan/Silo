import os
from flask import Flask, render_template, request, jsonify
from openai import OpenAI
from search import find_isomorphisms # We import the logic from your search.py
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
# IMPORTANT: Put your real key here!
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/synthesize', methods=['POST'])
def synthesize():
    data = request.json
    user_problem = data.get("problem")
    
    if not user_problem:
        return jsonify({"error": "No problem provided"}), 400

    try:
        # Trigger the Phase 3 logic
        skeleton, matches, advice = find_isomorphisms(user_problem)
        
        # Prepare the matches for the frontend
        results_list = []
        for doc, score in matches:
            results_list.append({
                "source": doc.metadata.get("source", "Unknown"),
                "content": doc.page_content,
                "score": round(float(score), 3)
            })

        return jsonify({
            "skeleton": skeleton,
            "matches": results_list,
            "suggestion": advice
        })
        
    except Exception as e:
        print(f"Error: {e}")
        return jsonify({"error": str(e)}), 500
    
if __name__ == '__main__':
    app.run(debug=True)