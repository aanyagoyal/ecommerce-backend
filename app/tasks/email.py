from app.tasks import celery

@celery.task
def send_order_confirmation_email(email: str, order_id: int):
    print(f"Email sent to {email} for order {order_id}")
    return True