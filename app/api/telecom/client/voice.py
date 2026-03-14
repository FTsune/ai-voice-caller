from twilio.rest import Client

from app.config.config import env

_client = Client(env.TWILIO_ACCOUNT_SID, env.TWILIO_AUTH_TOKEN)


def build_stream_twiml() -> str:
    return f"""
    <Response>
        <Say>Hello, this is your delivery assistant. Please hold.</Say>
        <Connect>
            <Stream url="wss://{env.BASE_URL}/telecom/ws/audio"/>
        </Connect>
    </Response>
    """.strip()


def trigger_call(to: str) -> str:
    """Initiates an outbound call. Returns the call SID."""
    call = _client.calls.create(
        to=to,
        from_=env.TWILIO_PHONE_NUMBER,
        url=f"https://{env.BASE_URL}/telecom/voice",
    )
    assert call.sid is not None
    return call.sid
