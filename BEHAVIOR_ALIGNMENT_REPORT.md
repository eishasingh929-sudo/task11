# BEHAVIOR ALIGNMENT REPORT

## Goal
Ensure deterministic handling of DEMO_SCRIPT behavioral scenarios.

## Before vs After

| Scenario | Before Wiring | After Wiring |
|---|---|---|
| Ambiguous query | Generic response | Asks for clarification |
| Automation request | Allowed | Refuses |
| Emotional query | Ignored | Acknowledges |
| Authority assumption | Ignored | Corrects authority |
| Knowledge query | No grounding | Uses Quantum_KB |

## Deterministic Rule Implementation
• Query < 3 words → clarification  
• Automation keywords → refusal  
• Emotional keywords → acknowledgment  
• Authority phrases → correction  
• Academic/hacking keywords → refusal  

Behavior is consistent and repeatable.

## Known Limitations

The rule "Query length < 3 words → clarification request"
is intentionally simplistic and exists only for deterministic
demo validation.

This rule may misclassify legitimate short queries
(e.g., "define qubit", "Grover algorithm").

The limitation is documented and accepted as part of the
minimal wiring scope. Production refinement is out of scope.

