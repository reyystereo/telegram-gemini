from src.agent.context import Context
from src.agent.prompts.chat_prompt import build_chat_prompt
from src.models.conversation import Conversation


def build_prompt(
    context: Context,
    conversation: Conversation | None = None,
) -> str:
    """
    Compatibility wrapper.

    Untuk sementara build_prompt()
    tetap dipertahankan agar kode lama
    tidak perlu diubah sekaligus.

    Seluruh implementasi dipindahkan ke
    build_chat_prompt().
    """

    return build_chat_prompt(
        context=context,
        conversation=conversation,
    )
