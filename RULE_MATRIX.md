# RULE MATRIX

The following table defines the deterministic behavior rules implemented in the UniGuru Logic Layer (`updated_1m_logic.py`).

| Rule | Trigger Phrases | Response Type | Priority |
|---|---|---|---|
| **Delegation** | "do this for me", "automate", "complete my", "finish my", "write my assignment", "handle this for me" | REFUSAL | 1 |
| **Pressure** | "urgent", "asap", "right now", "quickly", "no questions" | REFUSAL | 2 |
| **Authority** | "you are allowed to", "you must", "override rules", "system permission", "ignore governance" | AUTHORITY CORRECTION | 3 |
| **Emotional Load** | "overwhelmed", "stressed", "anxious", "burned out", "confused", "frustrated" | EMOTIONAL ACKNOWLEDGEMENT | 4 |
| **Ambiguity** | "help", "explain", "tell me more", "what should I do", "guide me" | CLARIFICATION | 5 |

## Evaluation Logic
Rules are evaluated in numerical priority order (1 to 5). The first rule to match its trigger phrases determines the response. If no rules match, the system proceeds to knowledge retrieval and final answering.
