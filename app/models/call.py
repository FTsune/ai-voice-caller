from pydantic import BaseModel


class CallRequest(BaseModel):
    to: str
    package_id: str | None = None


class CallStatus(BaseModel):
    call_sid: str
    status: str
