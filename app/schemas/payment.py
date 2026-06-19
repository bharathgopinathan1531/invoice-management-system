from pydantic import BaseModel, Field
from typing import Literal


class PaymentCreate(BaseModel):
    amount: float = Field(..., gt=0)
    payment_method: Literal["UPI", "Card", "Wallet"]


class PaymentResponse(PaymentCreate):
    id: int
    invoice_id: int
    status: str

    class Config:
        from_attributes = True