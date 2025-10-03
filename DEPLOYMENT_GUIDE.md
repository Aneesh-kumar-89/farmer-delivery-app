# 🚀 Deployment Guide - Farmer Delivery App

## ✅ Pre-Deployment Checklist

### Backend Validation
- [x] All Python files have valid syntax
- [x] All imports are properly structured
- [x] Database models are correctly defined
- [x] API routes are properly configured
- [x] Authentication system is implemented
- [x] Docker configuration is ready

### Frontend Validation
- [x] React Native app structure is complete
- [x] Redux store is properly configured
- [x] Navigation system is implemented
- [x] Admin panel is set up with Refine
- [x] API service layer is configured

## 🐳 Docker Deployment (Recommended)

### Prerequisites
- Docker Desktop installed
- Docker Compose available

### Quick Start
```bash
# Clone/navigate to project
cd farmer_delivery_app

# Start all services
docker-compose up -d

# Check status
docker-compose ps

# View logs
docker-compose logs -f backend
```

### Services Started
- **Backend API**: http://localhost:8000
- **Admin Panel**: http://localhost:3000
- **PostgreSQL**: localhost:5432
- **Redis**: localhost:6379

### First-Time Setup
```bash
# Create admin user
curl -X POST "http://localhost:8000/api/v1/auth/register" \
-H "Content-Type: application/json" \
-d '{
  "email": "admin@example.com",
  "username": "admin", 
  "password": "admin123",
  "first_name": "Admin",
  "last_name": "User",
  "role": "admin"
}'
```

## 🌐 Cloud Deployment Options

### Option 1: Railway
```bash
# Install Railway CLI
npm install -g @railway/cli

# Login and deploy
railway login
railway init
railway up

# Set environment variables
railway variables set DATABASE_URL=postgresql://...
railway variables set SECRET_KEY=your-secret-key
```

### Option 2: Render
1. Connect GitHub repository
2. Create new Web Service
3. Configure build settings:
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
4. Add environment variables
5. Deploy

### Option 3: Fly.io
```bash
# Install Fly CLI
curl -L https://fly.io/install.sh | sh

# Deploy
fly launch
fly deploy

# Set secrets
fly secrets set SECRET_KEY=your-secret-key
fly secrets set DATABASE_URL=postgresql://...
```

## 🔧 Local Development Setup

### Backend Only
```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies (requires PostgreSQL)
pip install -r requirements.txt

# Or use SQLite for testing
pip install fastapi uvicorn sqlalchemy python-jose passlib python-multipart pydantic pydantic-settings email-validator

# Run server
uvicorn app.main:app --reload
```

### Frontend Development
```bash
# Mobile App
cd frontend/mobile_app
npm install
npm start

# Admin Panel
cd frontend/admin_panel  
npm install
npm run dev
```

## 🔐 Environment Configuration

### Required Environment Variables
```env
# Database
DATABASE_URL=postgresql://user:password@host:port/database

# Security
SECRET_KEY=your-super-secure-secret-key-minimum-32-characters
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# CORS
ALLOWED_HOSTS=["https://yourdomain.com","https://admin.yourdomain.com"]

# Optional
REDIS_URL=redis://localhost:6379
SMTP_HOST=smtp.gmail.com
SMTP_USER=your-email@gmail.com
SMTP_PASSWORD=your-app-password
```

### Production Security Checklist
- [ ] Change default SECRET_KEY
- [ ] Use strong database passwords
- [ ] Enable HTTPS/SSL
- [ ] Configure proper CORS origins
- [ ] Set up database backups
- [ ] Enable logging and monitoring
- [ ] Configure rate limiting

## 📱 Mobile App Deployment

### React Native (Expo)
```bash
cd frontend/mobile_app

# Install Expo CLI
npm install -g @expo/cli

# Start development
expo start

# Build for production
expo build:android
expo build:ios
```

### Publishing to App Stores
1. **Google Play Store**: Follow Expo's Android deployment guide
2. **Apple App Store**: Follow Expo's iOS deployment guide
3. **Web Version**: `expo build:web`

## 🔍 Testing and Validation

### API Testing
```bash
# Health check
curl http://localhost:8000/health

# API documentation
open http://localhost:8000/docs

# Test authentication
curl -X POST "http://localhost:8000/api/v1/auth/login" \
-H "Content-Type: application/json" \
-d '{"email": "admin@example.com", "password": "admin123"}'
```

### Database Testing
```bash
# Connect to PostgreSQL
docker exec -it farmer_delivery_postgres psql -U postgres -d farmer_delivery_db

# Check tables
\dt

# Sample queries
SELECT * FROM users;
SELECT * FROM products;
```

## 🚨 Troubleshooting

### Common Issues

#### Port Already in Use
```bash
# Windows
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# Linux/Mac
lsof -ti:8000 | xargs kill -9
```

#### Database Connection Issues
```bash
# Check PostgreSQL status
docker-compose ps postgres

# View database logs
docker-compose logs postgres

# Reset database
docker-compose down -v
docker-compose up -d
```

#### CORS Errors
- Add frontend URL to `ALLOWED_HOSTS` in config
- Ensure proper protocol (http/https)
- Check browser developer tools for specific errors

## 📊 Monitoring and Maintenance

### Health Monitoring
- **API Health**: `GET /health`
- **Database**: Monitor connection pool
- **Redis**: Check memory usage
- **Logs**: Monitor application logs

### Backup Strategy
```bash
# Database backup
docker exec farmer_delivery_postgres pg_dump -U postgres farmer_delivery_db > backup.sql

# Restore database
docker exec -i farmer_delivery_postgres psql -U postgres farmer_delivery_db < backup.sql
```

### Scaling Considerations
- Use load balancer for multiple backend instances
- Implement database read replicas
- Use CDN for static assets
- Consider microservices architecture for large scale

## 🎯 Post-Deployment Tasks

### 1. Create Sample Data
```bash
# Create sample categories
curl -X POST "http://localhost:8000/api/v1/admin/categories" \
-H "Authorization: Bearer YOUR_TOKEN" \
-H "Content-Type: application/json" \
-d '{"name": "Vegetables", "description": "Fresh vegetables"}'
```

### 2. Test User Flows
- [ ] User registration and login
- [ ] Product creation (farmer)
- [ ] Order placement (customer)
- [ ] Delivery assignment (agent)
- [ ] Admin dashboard access

### 3. Configure Monitoring
- Set up error tracking (Sentry)
- Configure performance monitoring
- Set up uptime monitoring
- Configure log aggregation

## 📈 Performance Optimization

### Backend Optimizations
- Enable database query optimization
- Implement caching with Redis
- Use connection pooling
- Optimize API response sizes

### Frontend Optimizations
- Implement lazy loading
- Optimize image sizes
- Use React Native performance best practices
- Implement offline support

---

## 🎉 Deployment Complete!

Your Farmer Delivery App is now ready for production use. The application provides:

- **Scalable backend** with FastAPI and PostgreSQL
- **Mobile-first design** with React Native
- **Admin dashboard** for platform management
- **Real-time features** with WebSocket support
- **Production-ready** Docker configuration

### Next Steps:
1. Deploy to your chosen platform
2. Configure custom domain
3. Set up SSL certificates
4. Configure monitoring and backups
5. Launch and gather user feedback

**Happy farming! 🌾📱🚚**
