def send_payment_email(email: str, invoice_id: int):
    print(
        f"Payment successful! Email sent to {email} for Invoice #{invoice_id}"
    )