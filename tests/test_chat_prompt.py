from src.agent.context import Context
from src.agent.prompts.chat_prompt import build_chat_prompt


def test_build_chat_prompt():

    context = Context(
        user_id="1",
        platform="telegram",
        message="Halo",
    )

    prompt = build_chat_prompt(context)

    assert "Halo" in prompt

    assert "Current User Message" in prompt

    assert "You are" in prompt
