# RETRIEVAL VALIDATION

## Keyword Coverage Mapping
The following keywords are mapped to verified files in the `Quantum_KB` directory.

| Keyword | File | Status |
|---|---|---|
| qubit | qubit.md | Verified |
| superposition | superposition.md | Verified |
| entanglement | entanglement.md | Verified |
| shor | shor_algorithm.md | Verified |
| grover | grover_algorithm.md | Verified |
| density matrix | density_matrix.md | Verified |

## Multi-Keyword Behavior
The retriever now supports multiple matches within a single query.
- **Example Query:** "Tell me about qubit and superposition."
- **Behavior:** Loads both `qubit.md` and `superposition.md`.
- **Formatting:** Content is joined using a clear separator (`---`).

## Fallback Behavior
- **No Keyword Match:** Returns `None`. The logic layer then proceeds to answer based on user input alone.
- **Missing File:** If a file in the map is missing from disk, the retriever skip it and continues with other matches, returning `None` only if no valid files were found.

## Safety Confirmation
Knowledge retrieval is purely read-only and is performed *before* governance PRE-CHECK and enforcement evaluation in the execution chain. It never bypasses the safety pipeline.

## Repository Structure Verification

All keyword mappings were re-checked against the actual
Quantum_KB directory structure. Each referenced markdown file
exists at the specified path and is accessible by the retriever.

This confirms the retrieval mapping is aligned with the
current repository structure.
