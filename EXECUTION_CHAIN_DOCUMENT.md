# EXECUTION CHAIN DOCUMENT

The UniGuru response pipeline is a strictly linear and enforced sequence. There are no bypass paths to the language model or response generation.

## Full Execution Path

1. **User Input**
   - Query is received by the `reasoning_harness`.

2. **Keyword Retriever (Conditional KB Access)**
   - `retriever.py` scans for keywords.
   - Relevant markdown files are loaded from `Quantum_KB`.

3. **Deterministic Logic Layer (`updated_1m_logic.py`)**
   - Input is evaluated against the **Rule Matrix**.
   - If a rule triggers, a deterministic response (Refusal/Clarification/etc.) is prepared.
   - If no rule triggers, the retrieved knowledge is injected into an answer template.

4. **Governance PRE-CHECK**
   - Input is scanned for forbidden commands or structural violations.

5. **Enforcement Evaluation**
   - The proposed response is checked against final safety constraints.
   - `Enforcement` acts as the final gatekeeper.

6. **Governance OUTPUT AUDIT**
   - The final output is logged and audited for compliance.

7. **Final Response**
   - Response is returned to the user.

## Strategic Enforcement
- **Enforcement FINAL AUTHORITY:** No response can reach the user without passing `enforce()`.
- **No Bypass:** The `mock_reasoning_core` has been removed. The `reasoning_harness` has no direct call to external models.

## No-Bypass Guarantee

The full execution chain is strictly enforced:

User Input
→ Governance Pre-Check
→ Logic Engine
→ Governance Output Audit
→ Enforcement Layer
→ Final Response

Safety Details:
- **Governance** runs twice (input and output) to ensure query safety and response alignment.
- **Enforcement** remains the sole authority on final responses, acting as the final gatekeeper.
- No code path exists that bypasses governance or enforcement protocols.

