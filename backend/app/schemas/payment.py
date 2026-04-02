from pydantic import BaseModel


class PaymentOrderCreate(BaseModel):
    ride_request_id: int
    amount: float


class PaymentVerifyRequest(BaseModel):
    ride_request_id: int
    razorpay_order_id: str
    razorpay_payment_id: str
    razorpay_signature: str
