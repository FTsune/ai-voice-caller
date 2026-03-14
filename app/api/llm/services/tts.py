from openai import AsyncOpenAI

from app.config.config import env

client = AsyncOpenAI(api_key=env.OPENAI_API_KEY)


async def synthesize(text: str) -> bytes:
    """Converts text to speech audio bytes using OpenAI TTS."""
    response = await client.audio.speech.create(
        model=env.OPENAI_TTS_MODEL,
        voice=env.OPENAI_VOICE_MODEL,
        input=text,
        response_format="pcm",  # Twilio expects mulaw 8kHz for Media Streams
    )
    return response.content
