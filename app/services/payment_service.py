from fastapi import HTTPException

from app.models.invoice import Invoice
from app.models.payment import Payment
from datetime import date


def make_payment(db, invoice_id, payment_data):

    invoice = db.query(Invoice).filter(
        Invoice.id == invoice_id
    ).first()

    if not invoice:
        raise HTTPException(
            status_code=404,
            detail="Invoice not found"
        )

    if invoice.status == "Paid":
        raise HTTPException(
        status_code=400,
        detail="Invoice already fully paid"
    )
    if invoice.remaining_amount is None:
        invoice.remaining_amount = invoice.total_amount

    if invoice.paid_amount is None:
       invoice.paid_amount = 0
        
        
    if payment_data.amount > invoice.remaining_amount:
        raise HTTPException(
            status_code=400,
            detail="Payment exceeds remaining amount"
        )

    payment = Payment(
        invoice_id=invoice_id,
        amount=payment_data.amount,
        payment_method=payment_data.payment_method,
        status="Success"
    )
    
    invoice.paid_amount += payment_data.amount

    invoice.remaining_amount -= payment_data.amount
    
    if invoice.remaining_amount == 0:
        invoice.status = "Paid"

    elif date.today() > invoice.due_date:
         invoice.status = "Overdue"

    else:
         invoice.status = "Pending"
    
    db.add(payment)
    db.commit()
    db.refresh(payment)

    return payment