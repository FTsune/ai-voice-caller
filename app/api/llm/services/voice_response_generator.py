from app.agents.voice_agent import voice_agent


async def respond(user_text: str, history: list) -> tuple[str, list]:
    result = await voice_agent.run(user_text, message_history=history)
    history = result.all_messages()
    return result.output.reply, history
