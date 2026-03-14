# AI Voice Caller

AI-powered voice and SMS communication platform built with FastAPI. Handles real-time voice calls via Twilio Media Streams and SMS notifications, using OpenAI for speech-to-text (STT), text-to-speech (TTS), and response generation. Integrates with Pancake for order and delivery context.

## Features

- **Voice calls** — Real-time AI voice conversations over Twilio (WebSocket audio streaming)
- **SMS notifications** — LLM-generated SMS for order updates and ad-hoc messages
- **Order integration** — Pancake API for delivery status and order lookup
- **Voice agent** — Pydantic AI agent with tools (e.g., package status lookup)

## Prerequisites

### Required Tools

- **Python 3.12+** — Required runtime for this project. Install from [here](https://www.python.org/downloads/)
- **uv** — Python package manager. Install from [here](https://docs.astral.sh/uv/getting-started/installation/)

### IDE Extensions

To use this project’s linting and formatting setup:

- **Ruff** (Formatting & Linting)
  - Enable "Auto Format on Save"
  - Set Ruff as the default formatter

## Local Development Setup

> [!IMPORTANT]  
> This project uses `uv` as its package manager. Install it [here](https://docs.astral.sh/uv/getting-started/installation/).

1. Clone the repository and enter the project directory:

```bash
git clone https://github.com/FTsune/ai-voice-caller.git
cd ai-voice-caller
```

2. Create and activate the virtual environment and sync dependencies:

```bash
uv venv
.venv\Scripts\activate   # Windows
# source .venv/bin/activate   # macOS/Linux
uv sync
```

3. Copy [.env.example](.env.example) to `.env` and fill in the values below.

## Environment Variables

| Variable              | Required | Default                       | Description                                                           |
| --------------------- | -------- | ----------------------------- | --------------------------------------------------------------------- |
| `OPENAI_API_KEY`      | Yes      | —                             | OpenAI API key                                                        |
| `OPENAI_MODEL`        | No       | `gpt-4o-mini`                 | Model for chat/completions                                            |
| `OPENAI_STT_MODEL`    | No       | `whisper-1`                   | Speech-to-text model                                                  |
| `OPENAI_TTS_MODEL`    | No       | `gpt-4o-mini-tts`             | Text-to-speech model                                                  |
| `OPENAI_VOICE_MODEL`  | No       | `marin`                       | TTS voice (e.g. `alloy`, `echo`, `fable`, `marin`, `onyx`, `shimmer`) |
| `TWILIO_ACCOUNT_SID`  | Yes      | —                             | Twilio account SID                                                    |
| `TWILIO_AUTH_TOKEN`   | Yes      | —                             | Twilio auth token                                                     |
| `TWILIO_PHONE_NUMBER` | Yes      | —                             | Twilio phone number for outbound calls/SMS                            |
| `BASE_URL`            | Yes      | —                             | Base URL of your app (used by Twilio for webhooks)                    |
| `PANCAKE_BASE_URL`    | No       | `https://pos.pages.fm/api/v1` | Pancake API base URL                                                  |
| `PANCAKE_SHOP_ID`     | Yes      | —                             | Pancake shop ID                                                       |
| `PANCAKE_API_KEY`     | Yes      | —                             | Pancake API key                                                       |
| `LOG_LEVEL`           | No       | `INFO`                        | Logging level                                                         |

## Running the App

```bash
uv run uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`.

## API Endpoints

| Method | Path                     | Description                                               |
| ------ | ------------------------ | --------------------------------------------------------- |
| GET    | `/`                      | Health check                                              |
| POST   | `/telecom/voice`         | Twilio voice webhook (returns TwiML to open media stream) |
| WS     | `/telecom/ws/audio`      | WebSocket for real-time voice conversation                |
| POST   | `/llm/notify/{order_id}` | Generate and send SMS for an order                        |
| POST   | `/llm/call`              | Initiate an outbound AI voice call                        |
| POST   | `/llm/sms/adhoc`         | Generate and send an ad-hoc SMS                           |

## Project Structure

```
ai-voice-caller/
├── app/
│   ├── main.py              # FastAPI app and route registration
│   ├── agents/              # Pydantic AI agents (voice, SMS) + prompts
│   ├── api/
│   │   ├── llm/             # LLM endpoints, STT/TTS, response generation
│   │   ├── telecom/         # Twilio voice webhook, WebSocket, SMS client
│   │   └── integrations/    # External APIs (Pancake orders)
│   ├── config/              # Settings and logging
│   └── models/              # Request/response schemas
├── tests/
├── pyproject.toml
└── .env.example
```

## Tech Stack

- **FastAPI** — Web framework
- **Twilio** — Voice and SMS
- **OpenAI** — Whisper (STT), TTS, GPT (responses)
- **Pydantic AI** — Agent framework
- **uvicorn** — ASGI server
