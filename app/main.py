from fastapi import FastAPI
from app.api import auth, products, cart, orders, payments
from app.core.database import Base, engine
from app.models import user, product, cart as cart_model, order

# Database tables banao automatically
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="E-commerce Backend",
    description="Production ready e-commerce API",
    version="1.0.0"
)

# Routers include karo
app.include_router(auth.router)
app.include_router(products.router)
app.include_router(cart.router)
app.include_router(orders.router)
app.include_router(payments.router)

@app.get("/")
def root():
    return {"message": "E-commerce API is running 🚀"}