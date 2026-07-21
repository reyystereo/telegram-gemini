from src.agent.prompts.history_policy import select_messages
from src.models.conversation import Conversation
from src.models.role import Role


def format_history(
    conversation: Conversation | None,
) -> str:
    """
    Mengubah Conversation menjadi
    teks yang siap dimasukkan
    ke Prompt.
    """

    messages = select_messages(conversation)

    if not messages:
        return ""

    role_names = {
        Role.USER: "User",
        Role.ASSISTANT: "Assistant",
        Role.SYSTEM: "System",
        Role.TOOL: "Tool",
    }

    lines: list[str] = []

    for message in messages:

        speaker = role_names.get(
            message.role,
            "Unknown",
        )

        lines.append(
            f"{speaker}: {message.text}"
        )

    return "\n".join(lines)
