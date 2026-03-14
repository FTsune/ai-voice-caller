from app.agents.sms_agent import sms_agent
from app.models.sms import DeliveryContext


async def generate_sms_text(context: DeliveryContext) -> str:
    result = await sms_agent.run(
        f"Generate an SMS notification for this delivery: {context.model_dump()}"
    )
    return result.output.message
