Silo - Isomorphic Synthesis Agent (ISA) project workflow (Full process description in steps):

Phase 1: Problem Abstraction (The "De-jargonizer")
The goal here is to strip away the "language" of a specific field so the AI can see the pure logic underneath.

	Step 1: Contextual Input: The user provides a problem via text or files (PDF, CSV, etc.) and selects their professional domain (e.g., Biologist).

	Step 2: Structural Mapping: A specialized LLM prompt converts this input into a Logic Skeleton. It replaces specific terms like "interest rates" or "enzymes" with neutral variables like "Variable X" or "Inhibitor A."

Phase 2: Agentic Knowledge Ingestion (Building the Library)
Instead of just searching raw text, the system must "understand" the research papers in its database beforehand.

	Step 3: Agentic Reading: A "Reader Agent" goes through your folder of research papers page by page. It ignores filler content and identifies only the core scientific mechanisms.

	Step 4: Skeleton Indexing: These identified mechanisms are also converted into Logic Skeletons.

	Step 5: Vector Storage: The skeletons are stored in a Vector Database (ChromaDB). This ensures that when we search later, we are comparing "logic to logic" rather than "word to word."

Phase 3: Isomorphic Search & Retrieval (The "Aha!" Moment)
This is where the connection between two different worlds is actually made.

	Step 6: Semantic Similarity Search: The system takes the user’s input skeleton and looks for the closest mathematical matches in the database.

	Step 7: Cross-Domain Pinpointing: Because everything is in a neutral format, the system can find a Biology paper that solves a Math problem simply because their "skeletons" are identical in the vector space.

Phase 4: Expert Evaluation (The Quality Control)
A discovery is only useful if it’s scientifically sound. This phase prevents the AI from making "hallucinated" or "lazy" analogies.

	Step 8: Domain Expert Grading: An "Expert Agent" acts as a critic. It reviews the retrieved match and gives it a score (0–100%) based on how well the logic actually fits the original domain.

	Step 9: Iterative Loop (Maker-Hater): If the score is below 65%, the system automatically triggers a rewrite or asks the user for more data. It keeps "fighting" with itself until the analogy is airtight.

Phase 5: Synthesis & Reporting (The Final Product)
The last step turns the abstract connection back into a practical, actionable research plan.

	Step 10: The Analogy Bridge: The AI writes a report explaining exactly how to apply the "Solution from Field B" to the "Problem in Field A."

	Step 11: Exporting Results: The final output is generated as a structured Markdown or PDF file, including the logic skeleton, the matching research citations, and the expert's validation score. 

	Cosine Similarity CalculationWhen you search for a problem, the app converts your query into a vector and measures the angle between your query vector (A) and the database vector (B). The score is calculated using this formula: Similarity = cos(\theta) = (A.B)/ (|A| |B|). If 1 then the Angle is 0 deg: The vectors are pointing in the exact same direction. The logic is identical. 0.7 to 0.9: The vectors are very close. This indicates a Strong Isomorphism (Structural Match) 0: The vectors are orthogonal (90 deg). The concepts have zero logical relation.