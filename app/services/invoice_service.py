from app.models.invoice import Invoice
from app.models.customer import Customer
from fastapi import HTTPException
from app.models.invoice_item import InvoiceItem
from sqlalchemy.orm import joinedload

def create_invoice(db, invoice):

    customer = db.query(Customer).filter(
        Customer.id == invoice.customer_id
    ).first()

    if not customer:
            raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )

    if not customer.is_active:
        raise HTTPException(
            status_code=400,
            detail="Customer inactive"
        )

    subtotal = 0

    for item in invoice.items:
        subtotal += item.quantity * item.price

    total_amount = (
        subtotal
        + invoice.tax
        - invoice.discount
    )

    if total_amount <= 0:
        raise HTTPException(
            status_code=400,
            detail="Invalid total amount"
        )

    db_invoice = Invoice(
        customer_id=invoice.customer_id,
        tax=invoice.tax,
        discount=invoice.discount,
        total_amount=total_amount,
        paid_amount=0,
        remaining_amount=total_amount,
        status="pending",
        due_date=invoice.due_date,
        amount=subtotal
    )

    db.add(db_invoice)
    db.commit()
    db.refresh(db_invoice)

    for item in invoice.items:
        db_item = InvoiceItem(
            invoice_id=db_invoice.id,
            product_name=item.product_name,
            quantity=item.quantity,
            price=item.price
        )

        db.add(db_item)

    db.commit()
    
    db.refresh(db_invoice)
    
    return db_invoice

def get_all_invoices(db):
    return (
        db.query(Invoice)
        .options(
            joinedload(Invoice.customer),
            joinedload(Invoice.items)
        )
        .all()
    )

