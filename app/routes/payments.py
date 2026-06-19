from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.payment import (
    PaymentCreate,
    PaymentResponse
)
from app.services.payment_service import make_payment
from app.models.payment import Payment
from fastapi import BackgroundTasks
from app.services.email_service import send_payment_email

router = APIRouter()

@router.post(
    "/payments/pay/{invoice_id}",
    response_model=PaymentResponse
)
def pay_invoice(
    invoice_id: int,
    payment: PaymentCreate,
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db)
):
    result = make_payment(
        db,
        invoice_id,
        payment
    )

    background_tasks.add_task(
        send_payment_email,
        "customer@example.com",
        invoice_id
    )

    return result

@router.get(
    "/payments/{payment_id}",
    response_model=PaymentResponse
)
def get_payment(
    payment_id: int,
    db: Session = Depends(get_db)
):
    return db.query(Payment).filter(
        Payment.id == payment_id
    ).first()
    
@router.get("/payments")
def get_payments(
    method: str = Query(None),
    db: Session = Depends(get_db)
):
    query = db.query(Payment)

    if method:
        query = query.filter(
            Payment.payment_method == method
        )

    return query.all()    