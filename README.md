# E-Commerce Platform - Python/FastAPI Implementation

A modern e-commerce application built with FastAPI backend and React frontend.

## 🏗️ Architecture

- **Backend**: Python 3.11 with FastAPI
- **Frontend**: React 18 with React Router
- **Database**: PostgreSQL 15
- **API Documentation**: FastAPI automatic documentation

## 📋 Prerequisites

- Python 3.11+
- Node.js 18+ and npm
- PostgreSQL 15+ (or use Docker)
- Docker and Docker Compose (optional)

## 🚀 Quick Start with Docker

1. **Clone the repository** (if applicable)

2. **Navigate to the project directory**:
   ```bash
   cd ecommerce-python
   ```

3. **Start all services**:
   ```bash
   docker-compose up --build
   ```

4. **Access the application**:
   - Frontend: http://localhost:3002
   - Backend API: http://localhost:8082
   - API Documentation: http://localhost:8082/docs
   - Alternative API Docs: http://localhost:8082/redoc

## 🛠️ Manual Setup

### Backend Setup

1. **Navigate to backend directory**:
   ```bash
   cd backend
   ```

2. **Create a virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Create a `.env` file**:
   ```bash
   DATABASE_URL=postgresql://postgres:postgres@localhost:5432/ecommerce_db
   ```

5. **Ensure PostgreSQL is running** and create a database:
   ```sql
   CREATE DATABASE ecommerce_db;
   ```

6. **Start the server**:
   ```bash
   uvicorn main:app --reload --host 0.0.0.0 --port 8080
   ```

   The backend will start on http://localhost:8080

### Frontend Setup

1. **Navigate to frontend directory**:
   ```bash
   cd frontend
   ```

2. **Install dependencies**:
   ```bash
   npm install
   ```

3. **Start the development server**:
   ```bash
   npm start
   ```

   The frontend will start on http://localhost:3000

## 📡 API Endpoints

### Products

- `GET /products` - Get all products
- `GET /products/{product_id}` - Get product by ID
- `POST /products` - Create a new product
- `PUT /products/{product_id}` - Update a product
- `DELETE /products/{product_id}` - Delete a product
- `GET /products/search?query={query}` - Search products

### API Documentation

FastAPI provides automatic interactive API documentation:
- Swagger UI: http://localhost:8080/docs (or http://localhost:8082/docs in Docker)
- ReDoc: http://localhost:8080/redoc (or http://localhost:8082/redoc in Docker)

## 🗄️ Database Schema

The `products` table includes:
- `id` (Primary Key, Integer)
- `name` (Required, VARCHAR)
- `description` (TEXT)
- `price` (Required, DECIMAL)
- `category` (Required, VARCHAR)
- `stock_quantity` (Required, INTEGER)
- `image_url` (VARCHAR)

## 🎨 Features

- ✅ View all products
- ✅ Search and filter products
- ✅ View product details
- ✅ Admin panel for CRUD operations
- ✅ Responsive design
- ✅ Loading and error states
- ✅ Automatic API documentation with FastAPI

## 🧪 Testing

### Backend Tests
```bash
cd backend
pytest
```

## 📦 Project Structure

```
ecommerce-python/
├── backend/
│   ├── routes/
│   │   └── products.py
│   ├── database.py
│   ├── models.py
│   ├── main.py
│   ├── requirements.txt
│   └── Dockerfile
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── services/
│   │   └── App.js
│   └── package.json
└── docker-compose.yml
```

## 🔧 Configuration

### Backend Configuration

Create a `.env` file in the backend directory:
```
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/ecommerce_db
```

### Frontend Configuration

Create a `.env` file in the frontend directory:
```
REACT_APP_API_URL=http://localhost:8080
```

## 📝 License

This project is created for educational purposes.

# ecommerce-python
