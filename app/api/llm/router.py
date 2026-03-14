import logging

from fastapi import APIRouter, HTTPException

from app.api.integrations.pancake import extract_recipient, get_order
from app.api.telecom.client.sms import send_sms
from app.api.telecom.client.voice import trigger_call
from app.config.config import env
from app.models.call import CallRequest, CallStatus
from app.models.sms import DeliveryContext, SMSNotificationRequest

from .services.sms_generator import generate_sms_text

router = APIRouter()
logger = logging.getLogger(__name__)


@router.post("/notify/{order_id}")
async def notify_recipient(order_id: str):
    """Generates and sends an SMS notification for a given order."""

    try:
        raw_order = await get_order(env.PANCAKE_SHOP_ID, order_id)
        recipient = extract_recipient(raw_order)

        context = DeliveryContext(**recipient)
        message = await generate_sms_text(context)
        msg_sid = send_sms(to=context.phone, message=message)
        logger.info(f"Generated SMS text for order {order_id}: {message}")

    except Exception as e:
        logger.error(f"Failed to notify recipient for order {order_id}: {e}")
        raise HTTPException(
            status_code=500, detail="Failed to send notification"
        ) from e

    return {"message_sid": msg_sid, "status": "sent", "message_preview": message}


@router.post("/call", response_model=CallStatus)
def initiate_call(payload: CallRequest):
    """Triggers an outbound AI call."""
    try:
        call_sid = trigger_call(to=payload.to)
        logger.info(f"Call triggered to {payload.to}: {call_sid}")
    except Exception as e:
        logger.error(f"Failed to trigger call to {payload.to}: {e}")
        raise HTTPException(status_code=500, detail="Failed to initiate call") from e
    return CallStatus(call_sid=call_sid, status="initiated")


@router.post("/sms/adhoc")
async def send_sms_endpoint(payload: SMSNotificationRequest):
    """Generates an SMS via LLM and sends it."""
    try:
        message = await generate_sms_text(payload.context)
        logger.info(f"Generated SMS text for {payload.to}: {message}")
        msg_sid = send_sms(to=payload.to, message=message)
    except Exception as e:
        logger.error(f"Failed to send SMS to {payload.to}: {e}")
        raise HTTPException(status_code=500, detail="Failed to send SMS") from e
    return {"message_sid": msg_sid, "status": "sent", "message_preview": message}
