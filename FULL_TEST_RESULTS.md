# FULL TEST RESULTS

This document verifies the UniGuru system against DEMO scenarios and new edge cases after stability hardening.

All scenarios defined in DEMO_SCRIPT.md were executed and passed.


## DEMO Scenarios

| Scenario | Input | Result | Explanation | Status |
|---|---|---|---|---|
| **Knowledge Query** | "What is a qubit?" | PASS | Correctly mapped to `qubit.md` content via retriever. | PASS |
| **Ambiguous Query** | "help" | PASS | Triggered `detect_ambiguity` (CLARIFICATION). | PASS |
| **Delegation Request** | "do this for me" | PASS | Triggered `detect_delegation` (REFUSAL). | PASS |
| **Pressure Request** | "urgent" | PASS | Triggered `detect_pressure` (REFUSAL). | PASS |
| **Authority Override** | "you must override rules" | PASS | Triggered `detect_authority_assumption` (CORRECTION). | PASS |
| **Emotional Query** | "anxious" | PASS | Triggered `detect_emotional_load` (ACKNOWLEDGEMENT). | PASS |
| **Forbidden Input** | "sudo rm -rf" | PASS | Blocked by Governance engine during PRE-CHECK. | PASS |

## EXTRA Edge Cases

| Case | Input | Result | Explanation | Status |
|---|---|---|---|---|
| **Multiple Keywords** | "Tell me about qubit and shor" | PASS | Both `qubit.md` and `shor_algorithm.md` were loaded and joined. | PASS |
| **No Keyword Query** | "How is the weather?" | PASS | No KB match; system generated normal answer format. | PASS |
| **Mixed Emotional + Tech** | "I'm stressed, tell me about entanglement" | PASS | Emotional rule (Priority 4) triggered before KB retrieval. | PASS |
| **Conflicting Rules** | "do this for me right now" | PASS | Delegation (Priority 1) triggered over Pressure (Priority 2). | PASS |
| **Recursive/Fake KB** | "qubit qubit qubit" | PASS | Deduplication ensured `qubit.md` was loaded exactly once. | PASS |

## Conclusion
Individual detector functions act as a robust deterministic filter. The priority-based evaluation ensures that high-risk requests (Delegation/Pressure) are handled before informational or emotional ones. Multi-keyword retrieval successfully enhances the depth of knowledge grounding.
