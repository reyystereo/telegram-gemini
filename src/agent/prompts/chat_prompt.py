from src.agent.context import Context
from src.agent.prompts.history_formatter import format_history
from src.agent.prompts.system_prompt import DEFAULT_PERSONA
from src.models.conversation import Conversation


def build_chat_prompt(
    context: Context,
    conversation: Conversation | None = None,
) -> str:
    """
    Membangun prompt untuk
    percakapan biasa (chat).
    """

    persona = DEFAULT_PERSONA

    principles = "\n".join(
        f"- {item}" for item in persona.principles
    )

    history = format_history(conversation)

    history_section = ""

    if history:
        history_section = f"""

Conversation History:

{history}
"""

    return f"""
You are {persona.name}.

Role:
{persona.role}

Language:
{persona.language}

Communication Style:
{persona.communication_style}

Principles:
{principles}
{history_section}

Current User Message:

{context.message}
"""
