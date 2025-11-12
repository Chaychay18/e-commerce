# E-commerce Backend API

A modern, clean e-commerce backend built with FastAPI and PostgreSQL.

## 🚀 Features

- **User Authentication**: JWT-based login/registration with secure password hashing
- **Product Management**: Full CRUD operations for products with search and filtering
- **Database**: PostgreSQL with SQLAlchemy ORM
- **Security**: Argon2 password hashing, JWT tokens, CORS protection
- **API Documentation**: Auto-generated OpenAPI/Swagger docs
- **Health Monitoring**: Database connection health checks

## 📋 Requirements

- Python 3.8+
- PostgreSQL 12+
- pip

## 🛠️ Installation

### 1. Clone and Setup

```bash
cd backend
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Database Setup

1. Create a PostgreSQL database:
```sql
CREATE DATABASE ecommerce_db;
CREATE USER ecommerce_user WITH PASSWORD 'your_password';
GRANT ALL PRIVILEGES ON DATABASE ecommerce_db TO ecommerce_user;
```

2. Copy and configure environment variables:
```bash
cp .env.example .env
```

3. Edit `.env` with your database configuration:
```
DATABASE_URL=postgresql://ecommerce_user:your_password@localhost:5432/ecommerce_db
SECRET_KEY=your-super-secret-key-change-this-in-production
```

### 3. Run the Application

```bash
# Development mode
uvicorn main:app --reload

# Production mode
uvicorn main:app --host 0.0.0.0 --port 8000
```

## 📚 API Documentation

Once running, visit:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## 🔗 API Endpoints

### Authentication
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - Login user
- `GET /api/auth/me` - Get current user info
- `POST /api/auth/logout` - Logout user

### Products
- `GET /api/products/` - Get all products (with search/filter)
- `GET /api/products/{id}` - Get specific product
- `POST /api/products/` - Create product (admin only)
- `PUT /api/products/{id}` - Update product (admin only)
- `DELETE /api/products/{id}` - Delete product (admin only)
- `GET /api/products/categories/` - Get all categories
- `GET /api/products/featured/` - Get featured products

### Users
- `GET /api/users/profile` - Get user profile

### Health
- `GET /` - API root info
- `GET /health` - Health check

## 🏗️ Project Structure

```
backend/
├── app/
│   ├── core/
│   │   ├── config.py      # Configuration settings
│   │   ├── database.py    # Database connection and session
│   │   ├── security.py    # JWT and password utilities
│   │   └── deps.py        # Authentication dependencies
│   ├── models/
│   │   ├── user.py        # User and related models
│   │   ├── product.py     # Product and related models
│   │   └── order.py       # Order and related models
│   ├── schemas/
│   │   ├── user.py        # User Pydantic schemas
│   │   └── product.py     # Product Pydantic schemas
│   └── routes/
│       ├── auth.py        # Authentication endpoints
│       ├── products.py    # Product endpoints
│       ├── users.py       # User endpoints
│       ├── cart.py        # Shopping cart endpoints
│       └── orders.py      # Order endpoints
├── main.py                # FastAPI application entry point
├── requirements.txt       # Python dependencies
├── .env.example          # Environment variables template
└── README.md             # This file
```

## 🔐 Security Features

- **Password Hashing**: Argon2 algorithm for secure password storage
- **JWT Authentication**: Secure token-based authentication
- **CORS Protection**: Configurable cross-origin resource sharing
- **Input Validation**: Pydantic schemas for data validation
- **SQL Injection Protection**: SQLAlchemy ORM protection

## 🧪 Testing (Optional)

Run tests with:
```bash
pytest
```

## 📝 Environment Variables

Key environment variables in `.env`:

```env
# Database
DATABASE_URL=postgresql://user:password@localhost:5432/dbname

# Security
SECRET_KEY=your-secret-key
ACCESS_TOKEN_EXPIRE_MINUTES=30

# CORS
ALLOWED_ORIGINS=["http://localhost:5173"]

# App
DEBUG=true
```

## 🚀 Deployment Notes

1. Set `DEBUG=false` in production
2. Use a strong, randomly generated `SECRET_KEY`
3. Configure proper database connection pooling
4. Set up reverse proxy (nginx) for production
5. Use environment-specific database URLs

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License.