from src.agent.context import Context
from src.agent.prompts.prompt_builder import build_prompt


def test_prompt_contains_user_message():

    context = Context(
        user_id="123",
        platform="telegram",
        message="Halo Mentor",
    )

    prompt = build_prompt(context)

    assert "Halo Mentor" in prompt
