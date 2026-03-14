from openai import AsyncOpenAI

from app.config.config import env

client = AsyncOpenAI(api_key=env.OPENAI_API_KEY)


async def transcribe(audio_bytes: bytes) -> str:
    """Transcribes raw audio bytes to text using OpenAI Whisper."""
    result = await client.audio.transcriptions.create(
        file=audio_bytes,
        model=env.OPENAI_STT_MODEL,
    )
    return result.text.strip()
