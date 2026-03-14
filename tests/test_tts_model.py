import argparse
import asyncio
import os

from dotenv import load_dotenv
from openai import AsyncOpenAI

load_dotenv()

OPENAI_API_KEY   = os.environ.get("OPENAI_API_KEY")
TTS_MODEL        = "gpt-4o-mini-tts"
VOICE            = "cedar"
RECORD_SECONDS   = 5
SAMPLE_RATE      = 24000

client = AsyncOpenAI(api_key=OPENAI_API_KEY)

# TTS
async def synthesize(text: str) -> bytes:
    """Convert text to mulaw audio bytes (mirrors your tts.py service)."""
    response = await client.audio.speech.create(
        model=TTS_MODEL,
        voice=VOICE,
        input=text,
        instructions="Be polite, friendly, and natural",
        response_format="pcm"
    )
    return response.content

async def speak(text: str):
    import numpy as np
    import sounddevice as sd

    print(f'  Synthesizing: "{text}"')
    audio_bytes = await synthesize(text)

    samples = np.frombuffer(audio_bytes, dtype=np.int16)

    print(f"  Playing ({len(samples)} samples @ {SAMPLE_RATE}Hz)...")
    sd.play(samples, samplerate=SAMPLE_RATE, blocking=True)
    print("  Done.")

async def test_tts():
    print("\n=== TTS TEST ===")
    await speak("Hello, your package has arrived. Are you available to receive it?")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Test OpenAI TTS model.")
    args = parser.parse_args()

    asyncio.run(test_tts())