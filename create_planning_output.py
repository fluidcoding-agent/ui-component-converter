import asyncio

from input_text.dsds_input_text import INPUT as DSDS_INPUT
from openrouter.openrouter_client import Message, OpenRouterClient
from prompt.planning_prompt import PLANNING_PROMPTS

OPENROUTER_API = ""


async def create_modal_page() -> None:
    """Establish modal page creation plan using AI Planning Agent."""
    # API key setup
    api_key = OPENROUTER_API

    async with OpenRouterClient(api_key) as client:
        system_prompt = PLANNING_PROMPTS

        messages = [Message(role="user", content=DSDS_INPUT)]

        print("=" * 80)  # noqa: T201

        async for chunk in client.create_message_stream(
            model="anthropic/claude-sonnet-4",
            system_prompt=system_prompt,
            messages=messages,
            max_tokens=16_384,
            temperature=0.0,
        ):
            if "choices" in chunk and len(chunk["choices"]) > 0:
                delta = chunk["choices"][0].get("delta", {})
                if "content" in delta:
                    print(delta["content"], end="", flush=True)  # noqa: T201

        print("\n" + "=" * 80)  # noqa: T201


if __name__ == "__main__":
    asyncio.run(create_modal_page())
