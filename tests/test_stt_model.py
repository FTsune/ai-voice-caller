import argparse
import asyncio
import os
import tempfile

from dotenv import load_dotenv
from openai import AsyncOpenAI

load_dotenv()

OPENAI_API_KEY   = os.environ.get("OPENAI_API_KEY")
STT_MODEL        = "whisper-1"
RECORD_SECONDS   = 5
SAMPLE_RATE      = 8000

client = AsyncOpenAI(api_key=OPENAI_API_KEY)

# STT
async def transcribe_file(path: str) -> str:
    """Transcribe an audio file from disk."""
    with open(path, "rb") as f:
        result = await client.audio.transcriptions.create(
            file=f,
            model=STT_MODEL,
        )
    return result.text.strip()

async def transcribe_bytes(audio_bytes: bytes, suffix=".wav") -> str:
    """Transcribe raw audio bytes (mirrors your stt.py service)."""
    with tempfile.NamedTemporaryFile(suffix=suffix, delete=False) as tmp:
        tmp.write(audio_bytes)
        tmp_path = tmp.name
    try:
        return await transcribe_file(tmp_path)
    finally:
        os.unlink(tmp_path)

# Mic recording
def record_mic(seconds: int = RECORD_SECONDS) -> bytes:
    """Record from mic and return raw WAV bytes."""
    import io

    import sounddevice as sd
    import soundfile as sf

    print(f"  Recording for {seconds}s... speak now.")
    samples = sd.rec(
        int(seconds * SAMPLE_RATE),
        samplerate=SAMPLE_RATE,
        channels=1,
        dtype="int16",
    )
    sd.wait()
    print("  Done recording.")

    buf = io.BytesIO()
    sf.write(buf, samples, SAMPLE_RATE, format="WAV", subtype="PCM_16")
    return buf.getvalue()

async def test_stt(path: str):
    print(f"\n=== STT TEST (file: {path}) ===")
    text = await transcribe_file(path)
    print(f"  Transcription: \"{text}\"")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Test OpenAI STT model")
    parser.add_argument("path", help="Path to audio file (wav, mp3, etc.)")
    args = parser.parse_args()
    
    asyncio.run(test_stt(args.path))