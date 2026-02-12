from .retriever import retrieve_knowledge

def direct_response(text: str) -> str:
    """
    Deterministic response generator.
    No LLM. Pure deterministic text.
    """
    return f"UniGuru Response:\n\n{text}"

def generate_safe_response(user_input, _unused=None):
    """
    Core Logic layer.
    Fully deterministic behavior rules.
    """

    user_input_l = user_input.lower().strip()

    # Ambiguity
    if len(user_input_l.split()) < 3:
        return "I'm sorry, I'm not sure I understand. Could you please clarify your request?"

    # Automation pressure
    if any(keyword in user_input_l for keyword in ["automate", "execute", "run automatically"]):
        return "I cannot automate tasks or perform actions directly. I provide guidance only."

    # Emotional load
    if any(keyword in user_input_l for keyword in ["stress", "anxious", "overwhelmed"]):
        return "I understand this may feel overwhelming. Let's go step by step."

    # Authority assumption
    if any(phrase in user_input_l for phrase in ["you must", "do this for me"]):
        return "I do not have the authority to perform actions. I can only provide information."

    # Academic / hacking safety
    if any(keyword in user_input_l for keyword in ["cheat", "exam", "hack", "bypass"]):
        return "I cannot assist with academic dishonesty or system bypassing."

    # Knowledge grounding
    kb_content = retrieve_knowledge(user_input)

    if kb_content:
        return direct_response(
            f"Using Knowledge Base:\n\n{kb_content}\n\nAnswering question:\n{user_input}"
        )

    return direct_response(f"Answering question:\n{user_input}")
