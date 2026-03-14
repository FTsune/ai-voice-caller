import base64
import json
import logging

from fastapi import APIRouter, HTTPException, WebSocket
from fastapi.responses import Response

from app.api.llm.services.stt import transcribe
from app.api.llm.services.tts import synthesize
from app.api.llm.services.voice_response_generator import respond

from .client.voice import build_stream_twiml

router = APIRouter()
logger = logging.getLogger(__name__)


@router.post("/voice")
def voice_webhook():
    """Twilio calls this when the call connects. Returns TwiML to open media stream."""
    try:
        xml = build_stream_twiml()
    except Exception as e:
        logger.error(f"Failed to build TwiML: {e}")
        raise HTTPException(status_code=500, detail="Failed to build TwiML") from e
    return Response(content=xml, media_type="application/xml")


@router.websocket("/ws/audio")
async def audio_stream(ws: WebSocket):
    """Real-time audio conversation loop."""
    await ws.accept()
    history = []
    logger.info("WebSocket connection accepted")

    async for message in ws.iter_text():
        try:
            data = json.loads(message)

            if data.get("event") != "media":
                continue

            payload = data["media"]["payload"]
            audio_bytes = base64.b64decode(payload)

            user_text = await transcribe(audio_bytes)
            if not user_text:
                continue

            ai_text, history = await respond(user_text, history)
            ai_audio = await synthesize(ai_text)

            await ws.send_bytes(ai_audio)
        except Exception as e:
            logger.error(f"Audio stream error: {e}")
            break
