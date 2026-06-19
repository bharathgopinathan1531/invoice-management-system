from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from fastapi import Query
from datetime import date

from app.database import get_db
from app.schemas.invoice import (InvoiceCreate, InvoiceResponse)
from app.services.invoice_service import create_invoice, get_all_invoices
from app.models.invoice import Invoice
from app.core.dependencies import(get_current_user, admin_required)

router = APIRouter()

@router.post(
    "/invoices", 
    response_model=InvoiceResponse
)

def add_invoice(
    invoice: InvoiceCreate,
    db: Session = Depends(get_db),
    
):
    
    return create_invoice(db, invoice)

@router.get("/invoices")
def get_invoices(
    status: str = Query(None),
    due_date_before: date = Query(None),
    page: int = Query(1),
    limit: int = Query(10),
    db: Session = Depends(get_db)
):
    query = db.query(Invoice)

    if status:
        query = query.filter(
            Invoice.status == status
        )

    if due_date_before:
        query = query.filter(
            Invoice.due_date < due_date_before
        )

    total = query.count()

    skip = (page - 1) * limit

    invoices = query.offset(skip).limit(limit).all()

    return {
        "total": total,
        "page": page,
        "limit": limit,
        "data": invoices
    }
    
    
@router.get("/invoices/all")
def read_all_invoices(
    db: Session = Depends(get_db)
):
    return get_all_invoices(db)
    
@router.get("/invoices/{invoice_id}")
def get_invoice(
    invoice_id: int,
    db: Session = Depends(get_db)
):
    invoice = db.query(Invoice).filter(
        Invoice.id == invoice_id
    ).first()

    if not invoice:
        raise HTTPException(
            404,
            "Invoice not found"
        )

    return invoice

