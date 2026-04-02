from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.security import get_current_user
from app.db.session import get_db
from app.models.models import Payment, RideRequest, User
from app.schemas.payment import PaymentOrderCreate, PaymentVerifyRequest
from app.services.payment_service import create_order, verify_signature

router = APIRouter(prefix="/payments", tags=["payments"])


@router.post("/order")
def create_payment_order(payload: PaymentOrderCreate, db: Session = Depends(get_db), _: User = Depends(get_current_user)):
    req = db.query(RideRequest).filter(RideRequest.id == payload.ride_request_id).first()
    if not req:
        raise HTTPException(status_code=404, detail="Ride request not found")

    order = create_order(payload.amount, f"ride_req_{payload.ride_request_id}")
    payment = Payment(
        ride_request_id=payload.ride_request_id,
        amount=payload.amount,
        razorpay_order_id=order["id"],
        status="created",
    )
    db.add(payment)
    db.commit()
    return {"order": order}


@router.post("/verify")
def verify_payment(payload: PaymentVerifyRequest, db: Session = Depends(get_db), _: User = Depends(get_current_user)):
    payment = db.query(Payment).filter(Payment.ride_request_id == payload.ride_request_id).first()
    if not payment:
        raise HTTPException(status_code=404, detail="Payment not found")

    verify_signature(payload.razorpay_order_id, payload.razorpay_payment_id, payload.razorpay_signature)
    payment.razorpay_payment_id = payload.razorpay_payment_id
    payment.signature = payload.razorpay_signature
    payment.status = "paid"
    db.commit()
    return {"status": "verified"}
