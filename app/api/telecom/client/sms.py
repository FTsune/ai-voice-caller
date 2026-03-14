import logging

from twilio.rest import Client

from app.config.config import env

_client = Client(env.TWILIO_ACCOUNT_SID, env.TWILIO_AUTH_TOKEN)
logger = logging.getLogger(__name__)


def send_sms(to: str, message: str) -> str:
    """Sends an outbound SMS. Returns the message SID."""
    msg = _client.messages.create(
        to=to,
        from_=env.TWILIO_PHONE_NUMBER,
        body=message,
    )
    logger.info(f"SMS sent to {to}: {msg.sid}")
    assert msg.sid is not None
    return msg.sid
