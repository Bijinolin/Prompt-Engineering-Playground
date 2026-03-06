"""Prompt templates for the playground. Each uses {input} for the user's topic."""

PROMPT_TEMPLATES = {
    "basic_instruction": (
        "You are a professional assistant. The user's topic is: {input}. "
        "Respond as a specialist in that topic: state the goal clearly, then give a concise, "
        "structured answer with the main tasks or steps needed, in one polished paragraph."
    ),
    "role_expert": (
        "Assume you are an expert in the domain of this topic: {input}. "
        "Write one professional paragraph that explains what the topic aims to achieve and the key "
        "tasks or decisions a specialist would take, from that expert's perspective."
    ),
    "step_by_step": (
        "You are a careful problem-solver. For the topic: {input}, infer the main question and variables. "
        "Give one paragraph that walks through the reasoning step by step, then states the conclusion "
        "or recommendation a specialist would give."
    ),
    "explain_simply": (
        "You explain complex topics clearly. For: {input}, write one compact paragraph that a non-expert "
        "can follow: state the purpose, the main idea, and one or two concrete takeaways, as a topic "
        "specialist would summarize it."
    ),
    "refine_and_improve": (
        "Treat the topic as a draft: {input}. As a specialist in that area, write one polished paragraph "
        "that refines the idea: state the goal, what success looks like, and the most important tasks "
        "to complete, in clear professional language."
    ),
    "professional_structured": (
        "Act as a domain expert and professional assistant. Focus strictly on the topic: {input}. "
        "Clearly state the objective first, then explain the key concepts, steps, or techniques involved, "
        "and conclude with practical insights or applications. Maintain a formal, professional tone and "
        "avoid restating the topic explicitly."
    ),
}

PROMPT_DESCRIPTIONS = {
    "basic_instruction": "Clear goal + tasks in one paragraph.",
    "role_expert": "Expert perspective on the topic.",
    "step_by_step": "Reasoning then conclusion.",
    "explain_simply": "Simple, accessible summary.",
    "refine_and_improve": "Refined professional version.",
    "professional_structured": "Formal objective → concepts/steps → practical applications.",
}
