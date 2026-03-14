from pydantic import BaseModel
from pydantic_ai import Agent

from app.api.integrations.pancake import extract_recipient, get_order
from app.config.config import env

from .prompts.voice_prompt import VOICE_SYSTEM_PROMPT


class VoiceOutput(BaseModel):
    reply: str


voice_agent = Agent(
    model=env.OPENAI_MODEL, system_prompt=VOICE_SYSTEM_PROMPT, output_type=VoiceOutput
)


@voice_agent.tool_plain
async def get_package_status(order_id: str) -> str:
    """Look up the current status of an order."""

    raw = await get_order(env.PANCAKE_SHOP_ID, order_id)
    r = extract_recipient(raw)
    return (
        f"Order #{r['order_id']} for {r['name']} — "
        f"status: {r['status']}, address: {r['address']}"
    )
