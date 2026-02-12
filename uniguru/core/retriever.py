import os

KB_BASE_PATH = os.path.join(os.path.dirname(__file__), "..", "Quantum_KB")

KEYWORD_MAP = {
    "qubit": "qubit.md",
    "superposition": "superposition.md",
    "entanglement": "entanglement.md",
    "shor": "shor_algorithm.md",
    "grover": "grover_algorithm.md",
    "density matrix": "density_matrix.md"
}

def retrieve_knowledge(query: str):
    """
    Deterministic keyword-based matching for Quantum_KB.
    Read-only markdown file loading from Quantum_KB root.
    """
    query_l = query.lower()
    
    target_file = None
    for keyword, file_name in KEYWORD_MAP.items():
        if keyword in query_l:
            target_file = file_name
            break
            
    if target_file is None:
        return None

    full_path = os.path.join(KB_BASE_PATH, target_file)
    
    try:
        if os.path.exists(full_path):
            with open(full_path, "r", encoding="utf-8") as f:
                content = f.read()
                return content
        return None
    except Exception:
        return None
