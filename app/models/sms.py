from pydantic import BaseModel


class DeliveryContext(BaseModel):
    name: str
    phone: str
    address: str | None = None
    status: str | None = None
    order_id: str | None = None


class SMSNotificationRequest(BaseModel):
    to: str
    context: DeliveryContext


class SMSRequest(BaseModel):
    to: str
    message: str
