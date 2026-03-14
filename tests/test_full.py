import argparse
import asyncio

from test_stt_model import transcribe_bytes
from test_tts_model import speak

RECORD_SECONDS   = 5
SAMPLE_RATE      = 8000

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

async def test_full_loop():
    print("\n=== FULL LOOP: mic -> STT -> TTS ===")

    # 1. Record
    audio_bytes = record_mic()

    # 2. STT
    print("  Transcribing...")
    text = await transcribe_bytes(audio_bytes)
    print(f"  You said: \"{text}\"")

    if not text:
        print("  Nothing transcribed. Exiting.")
        return

    # 3. Echo back via TTS
    await speak(f"You said: {text}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Test full voice loop: mic -> STT -> TTS"
    )
    args = parser.parse_args()

    asyncio.run(test_full_loop())