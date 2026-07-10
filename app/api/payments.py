from fastapi import APIRouter, Depends, HTTPException, Request
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.config import settings
from app.models.order import Order
import razorpay
import hmac
import hashlib

router = APIRouter(prefix="/payments", tags=["Payments"])

client = razorpay.Client(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET))

# Payment order banao
@router.post("/create/{order_id}")
def create_payment(order_id: int, db: Session = Depends(get_db)):
    order = db.query(Order).filter(Order.id == order_id).first()
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")

    if order.payment_status == "paid":
        raise HTTPException(status_code=400, detail="Order already paid")

    # Razorpay order banao
    razorpay_order = client.order.create({
        "amount": int(order.total_amount * 100),  # Paise mein
        "currency": "INR",
        "receipt": f"order_{order.id}",
        "payment_capture": 1
    })

    return {
        "razorpay_order_id": razorpay_order["id"],
        "amount": razorpay_order["amount"],
        "currency": razorpay_order["currency"],
        "key": settings.RAZORPAY_KEY_ID
    }

# Webhook — Razorpay payment verify karo
@router.post("/webhook")
async def payment_webhook(request: Request, db: Session = Depends(get_db)):
    body = await request.body()
    signature = request.headers.get("X-Razorpay-Signature")

    # Signature verify karo
    expected = hmac.new(
        settings.RAZORPAY_KEY_SECRET.encode(),
        body,
        hashlib.sha256
    ).hexdigest()

    if signature != expected:
        raise HTTPException(status_code=400, detail="Invalid signature")

    data = await request.json()
    if data["event"] == "payment.captured":
        payment = data["payload"]["payment"]["entity"]
        receipt = payment.get("order_id")

        # Order dhundo aur paid mark karo
        orders = db.query(Order).all()
        for order in orders:
            razorpay_order = client.order.fetch(receipt)
            if razorpay_order.get("receipt") == f"order_{order.id}":
                order.payment_status = "paid"
                order.status = "confirmed"
                db.commit()
                break

    return {"status": "ok"}