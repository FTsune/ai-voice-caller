from pydantic import BaseModel, field_validator
from pydantic_ai import Agent

from app.config.config import env

from .prompts.sms_prompt import SMS_SYSTEM_PROMPT


class SMSOutput(BaseModel):
    message: str

    @field_validator("message")
    @classmethod
    def check_length(cls, v):
        if len(v) > 160:
            raise ValueError(f"SMS exceeds 160 characters {len(v)}")
        return v


sms_agent = Agent(
    model=env.OPENAI_MODEL, system_prompt=SMS_SYSTEM_PROMPT, output_type=SMSOutput
)
