import razorpay
from fastapi import HTTPException
from app.core.config import get_settings
from uuid import uuid4


settings = get_settings()
client = None
if not settings.razorpay_mock_mode and settings.razorpay_key_id and settings.razorpay_key_secret:
    client = razorpay.Client(auth=(settings.razorpay_key_id, settings.razorpay_key_secret))


def create_order(amount_rupees: float, receipt: str) -> dict:
    if settings.razorpay_mock_mode or client is None:
        return {
            "id": f"order_mock_{uuid4().hex[:16]}",
            "amount": int(amount_rupees * 100),
            "currency": "INR",
            "receipt": receipt,
            "status": "created",
        }

    order_data = {
        "amount": int(amount_rupees * 100),
        "currency": "INR",
        "receipt": receipt,
        "payment_capture": 1,
    }
    return client.order.create(data=order_data)


def verify_signature(order_id: str, payment_id: str, signature: str) -> None:
    if settings.razorpay_mock_mode or client is None:
        if not signature:
            raise HTTPException(status_code=400, detail="Missing mock signature")
        return

    params = {
        "razorpay_order_id": order_id,
        "razorpay_payment_id": payment_id,
        "razorpay_signature": signature,
    }
    try:
        client.utility.verify_payment_signature(params)
    except Exception as exc:
        raise HTTPException(status_code=400, detail="Invalid payment signature") from exc
