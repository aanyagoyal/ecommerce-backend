# E-commerce Backend

A REST API for an e-commerce platform built with FastAPI and PostgreSQL. Handles authentication, product management, cart, orders, and payments — fully containerized with Docker.

---

## Tech Stack

| | |
|---|---|
| Framework | FastAPI |
| Database | PostgreSQL + SQLAlchemy |
| Migrations | Alembic |
| Cache / Broker | Redis |
| Background Jobs | Celery |
| Auth | JWT (access + refresh tokens) |
| Payments | Razorpay |
| Containerization | Docker + Docker Compose |

---

## Features

- User registration and login with JWT authentication
- Role-based access control — admin and user permissions
- Product catalog with search and filter by category and price
- Cart management with stock validation
- Order placement with automatic stock deduction
- Razorpay payment integration with webhook verification
- Async email notifications using Celery and Redis

---

## Getting Started

Requires Docker Desktop.

```bash
git clone https://github.com/aanyagoyal/ecommerce-backend.git
cd ecommerce-backend

# Add your credentials to .env
docker-compose up --build
docker-compose exec app alembic upgrade head
```

API docs: `http://localhost:8000/docs`

---

## API Reference

**Auth**
POST   /auth/register        Register a new user
POST   /auth/login           Login and receive tokens
POST   /auth/refresh         Refresh access token

**Products**
GET    /products/            List all products
GET    /products/{id}        Get a single product
POST   /products/            Create product          [Admin only]
PUT    /products/{id}        Update product          [Admin only]
DELETE /products/{id}        Delete product          [Admin only]

**Cart**
GET    /cart/                View cart
POST   /cart/add             Add item to cart
DELETE /cart/remove/{id}     Remove item from cart

**Orders**
POST   /orders/place         Place an order
GET    /orders/              View order history
GET    /orders/{id}          View a single order

**Payments**
POST   /payments/create/{id} Initiate Razorpay payment
POST   /payments/webhook     Handle payment webhook

---

## Project Structure

ecommerce-backend/
├── app/
│   ├── api/            # Route handlers
│   ├── core/           # Config, database, security
│   ├── models/         # Database models
│   ├── schemas/        # Request and response schemas
│   └── tasks/          # Background tasks
├── migrations/         # Database migrations
├── Dockerfile
├── docker-compose.yml
└── requirements.txt

---

## Environment Variables

Create a `.env` file with these values:
DATABASE_URL=postgresql://postgres:password@db:5432/ecommerce
SECRET_KEY=your-secret-key
REDIS_URL=redis://redis:6379/0
RAZORPAY_KEY_ID=your-razorpay-key
RAZORPAY_KEY_SECRET=your-razorpay-secret
EMAIL_FROM=your-email@gmail.com

