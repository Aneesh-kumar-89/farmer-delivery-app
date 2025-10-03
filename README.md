# 🚀 Farmer-to-Customer Food Delivery App

A comprehensive full-stack platform connecting local farmers with customers for fresh produce delivery. Built with modern technologies and following industry best practices.

## 📋 Table of Contents

- [Features](#features)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Quick Start](#quick-start)
- [API Documentation](#api-documentation)
- [Frontend Apps](#frontend-apps)
- [Deployment](#deployment)
- [Contributing](#contributing)

## ✨ Features

### 🌾 For Farmers
- **Product Management**: Add, edit, and manage fresh produce listings
- **Inventory Tracking**: Real-time stock management
- **Order Processing**: Receive and manage customer orders
- **Dashboard Analytics**: Sales insights and performance metrics

### 🛒 For Customers
- **Product Browsing**: Search and filter fresh produce by category, location, price
- **Order Placement**: Easy checkout with delivery/pickup options
- **Order Tracking**: Real-time delivery status updates
- **Profile Management**: Save addresses and preferences

### 🚚 For Delivery Agents
- **Order Assignment**: Accept available delivery orders
- **Real-time Tracking**: GPS-based location updates
- **Status Management**: Update delivery progress
- **Earnings Dashboard**: Track completed deliveries and ratings

### 👨‍💼 For Admins
- **User Management**: Manage farmers, customers, and delivery agents
- **Product Oversight**: Feature products and manage categories
- **Order Monitoring**: View and manage all platform orders
- **Analytics Dashboard**: Comprehensive platform insights

## 🛠 Tech Stack

### Backend
- **FastAPI** - Modern, fast web framework for building APIs
- **PostgreSQL** - Robust relational database
- **SQLAlchemy** - Python SQL toolkit and ORM
- **JWT Authentication** - Secure token-based authentication
- **WebSockets** - Real-time delivery tracking
- **Pydantic** - Data validation using Python type annotations

### Frontend
- **React Native** - Cross-platform mobile app development
- **React Admin (Refine)** - Admin dashboard framework
- **Redux Toolkit** - State management
- **Axios** - HTTP client for API calls

### DevOps & Deployment
- **Docker & Docker Compose** - Containerization
- **PostgreSQL** - Production database
- **Redis** - Caching and session management
- **Nginx** - Reverse proxy and load balancing

## 📁 Project Structure

```
farmer_delivery_app/
│
├── backend/                     # FastAPI Backend
│   ├── app/
│   │   ├── main.py             # FastAPI application entry point
│   │   ├── config.py           # Configuration settings
│   │   ├── database.py         # Database connection and session
│   │   ├── auth.py             # Authentication utilities
│   │   ├── schemas.py          # Pydantic models
│   │   ├── models/             # SQLAlchemy models
│   │   │   ├── __init__.py
│   │   │   ├── user.py         # User model
│   │   │   ├── product.py      # Product and Category models
│   │   │   ├── order.py        # Order and OrderItem models
│   │   │   └── delivery.py     # Delivery model
│   │   └── routers/            # API route handlers
│   │       ├── __init__.py
│   │       ├── auth.py         # Authentication routes
│   │       ├── farmers.py      # Farmer-specific routes
│   │       ├── customers.py    # Customer-specific routes
│   │       ├── delivery.py     # Delivery agent routes
│   │       └── admin.py        # Admin routes
│   ├── requirements.txt        # Python dependencies
│   └── Dockerfile             # Docker configuration
│
├── frontend/                   # Frontend Applications
│   ├── mobile_app/            # React Native Mobile App
│   │   ├── src/
│   │   │   ├── navigation/    # Navigation setup
│   │   │   ├── screens/       # App screens
│   │   │   ├── store/         # Redux store and slices
│   │   │   ├── services/      # API services
│   │   │   └── components/    # Reusable components
│   │   ├── App.tsx           # Main app component
│   │   └── package.json      # Dependencies
│   │
│   └── admin_panel/          # React Admin Dashboard
│       ├── src/
│       │   ├── pages/        # Admin pages
│       │   ├── components/   # UI components
│       │   └── authProvider.ts
│       ├── App.tsx
│       └── package.json
│
├── docker-compose.yml         # Multi-container Docker setup
├── .env.example              # Environment variables template
└── README.md                 # Project documentation
```

## 🚀 Quick Start

### Prerequisites
- **Docker & Docker Compose** (recommended)
- **Python 3.11+** (for local development)
- **Node.js 18+** (for frontend development)
- **PostgreSQL 15+** (if running locally)

### Option 1: Docker Setup (Recommended)

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd farmer_delivery_app
   ```

2. **Set up environment variables**
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

3. **Start all services**
   ```bash
   docker-compose up -d
   ```

4. **Access the applications**
   - **API Documentation**: http://localhost:8000/docs
   - **Admin Panel**: http://localhost:3000
   - **API Health Check**: http://localhost:8000/health

### Option 2: Local Development Setup

#### Backend Setup

1. **Navigate to backend directory**
   ```bash
   cd backend
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up database**
   ```bash
   # Make sure PostgreSQL is running
   createdb farmer_delivery_db
   ```

5. **Run the application**
   ```bash
   uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
   ```

#### Mobile App Setup

1. **Navigate to mobile app directory**
   ```bash
   cd frontend/mobile_app
   ```

2. **Install dependencies**
   ```bash
   npm install
   ```

3. **Start the development server**
   ```bash
   npm start
   ```

#### Admin Panel Setup

1. **Navigate to admin panel directory**
   ```bash
   cd frontend/admin_panel
   ```

2. **Install dependencies**
   ```bash
   npm install
   ```

3. **Start the development server**
   ```bash
   npm run dev
   ```

## 📚 API Documentation

### Authentication Endpoints
- `POST /api/v1/auth/register` - User registration
- `POST /api/v1/auth/login` - User login
- `POST /api/v1/auth/refresh` - Refresh access token
- `GET /api/v1/auth/me` - Get current user info

### Customer Endpoints
- `GET /api/v1/customers/products` - Browse products
- `POST /api/v1/customers/orders` - Create order
- `GET /api/v1/customers/orders` - Get user orders
- `GET /api/v1/customers/search` - Search products

### Farmer Endpoints
- `POST /api/v1/farmers/products` - Add product
- `GET /api/v1/farmers/products` - Get farmer's products
- `PUT /api/v1/farmers/products/{id}` - Update product
- `GET /api/v1/farmers/orders` - Get orders for farmer's products

### Delivery Endpoints
- `GET /api/v1/delivery/available-orders` - Get available orders
- `POST /api/v1/delivery/accept-order/{id}` - Accept delivery
- `PATCH /api/v1/delivery/deliveries/{id}` - Update delivery status
- `WebSocket /api/v1/delivery/ws/{user_id}` - Real-time tracking

### Admin Endpoints
- `GET /api/v1/admin/users` - Manage users
- `GET /api/v1/admin/products` - Manage products
- `GET /api/v1/admin/orders` - Manage orders
- `GET /api/v1/admin/dashboard/stats` - Dashboard analytics

**Full API Documentation**: Visit http://localhost:8000/docs when running the backend

## 📱 Frontend Apps

### Mobile App Features
- **Multi-role Support**: Different interfaces for customers, farmers, and delivery agents
- **Real-time Updates**: WebSocket integration for live order tracking
- **Offline Support**: Basic offline functionality for essential features
- **Push Notifications**: Order status and delivery updates

### Admin Panel Features
- **Comprehensive Dashboard**: Analytics and key metrics
- **User Management**: CRUD operations for all user types
- **Product Management**: Oversee all platform products
- **Order Monitoring**: Real-time order status tracking
- **Delivery Management**: Assign and monitor deliveries

## 🚀 Deployment

### Production Deployment Options

#### Option 1: Railway
```bash
# Install Railway CLI
npm install -g @railway/cli

# Login and deploy
railway login
railway init
railway up
```

#### Option 2: Render
1. Connect your GitHub repository
2. Configure build settings:
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`

#### Option 3: Fly.io
```bash
# Install Fly CLI
curl -L https://fly.io/install.sh | sh

# Deploy
fly launch
fly deploy
```

### Environment Variables for Production

```env
# Database
DATABASE_URL=postgresql://user:password@host:port/database

# Security
SECRET_KEY=your-super-secure-secret-key-minimum-32-characters
ENVIRONMENT=production
DEBUG=false

# CORS
ALLOWED_HOSTS=["https://yourdomain.com","https://admin.yourdomain.com"]

# Optional Services
REDIS_URL=redis://your-redis-url
SMTP_HOST=your-smtp-host
AWS_S3_BUCKET_NAME=your-s3-bucket
```

## 🧪 Testing

### Backend Testing
```bash
cd backend
pytest tests/ -v
```

### Frontend Testing
```bash
cd frontend/mobile_app
npm test

cd ../admin_panel
npm test
```

## 🤝 Contributing

1. **Fork the repository**
2. **Create a feature branch**: `git checkout -b feature/amazing-feature`
3. **Commit changes**: `git commit -m 'Add amazing feature'`
4. **Push to branch**: `git push origin feature/amazing-feature`
5. **Open a Pull Request**

### Development Guidelines
- Follow **PEP 8** for Python code
- Use **TypeScript** for frontend development
- Write **comprehensive tests** for new features
- Update **documentation** for API changes
- Follow **conventional commits** for commit messages

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🆘 Support

- **Documentation**: Check this README and API docs
- **Issues**: Create a GitHub issue for bugs or feature requests
- **Discussions**: Use GitHub Discussions for questions

## 🎯 Roadmap

### Phase 1 (Current)
- ✅ Core API development
- ✅ Basic mobile app
- ✅ Admin dashboard
- ✅ Docker setup

### Phase 2 (Next)
- [ ] Payment integration (Stripe/PayPal)
- [ ] Push notifications
- [ ] Advanced analytics
- [ ] Multi-language support

### Phase 3 (Future)
- [ ] AI-powered recommendations
- [ ] Subscription orders
- [ ] Farmer marketplace expansion
- [ ] Integration with farming IoT devices

---

**Built with ❤️ for connecting farmers and communities**
