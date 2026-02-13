import os

KB_BASE_PATH = os.path.normpath(
    os.path.join(os.path.dirname(__file__), "..", "Quantum_KB")
)

KEYWORD_MAP = {
    "qubit": "qubit.md",
    "superposition": "superposition.md",
    "entanglement": "entanglement.md",
    "shor": "shor_algorithm.md",
    "grover": "grover_algorithm.md",
    "density matrix": "density_matrix.md"
}


# ---------------------------
# KB VALIDATION (HARDENING)
# ---------------------------

def validate_kb_files():
    """
    Ensures all files referenced in KEYWORD_MAP exist.
    Raises error if mismatch is found.
    """

    missing_files = []

    for file_name in KEYWORD_MAP.values():
        full_path = os.path.normpath(os.path.join(KB_BASE_PATH, file_name))
        if not os.path.exists(full_path):
            missing_files.append(file_name)

    if missing_files:
        raise FileNotFoundError(
            f"Missing KB files referenced in KEYWORD_MAP: {missing_files}"
        )


# Validate KB integrity at module load
validate_kb_files()


# ---------------------------
# RETRIEVAL LOGIC
# ---------------------------

def retrieve_knowledge(query: str):
    """
    Deterministic keyword-based matching for Quantum_KB.
    Supports multi-keyword retrieval and deduplication.
    No embeddings.
    No ranking.
    No external services.
    """

    query_l = query.lower()

    matched_files = []

    for keyword, file_name in KEYWORD_MAP.items():
        if keyword in query_l:
            matched_files.append(file_name)

    if not matched_files:
        return None

    # Deduplicate deterministically
    unique_files = sorted(set(matched_files))

    contents = []

    for target_file in unique_files:
        full_path = os.path.normpath(os.path.join(KB_BASE_PATH, target_file))

        with open(full_path, "r", encoding="utf-8") as f:
            contents.append(f.read())

    if not contents:
        return None

    return "\n\n---\n\n".join(contents)
