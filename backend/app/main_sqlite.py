from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import HTTPBearer
import uvicorn
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session

# SQLite Database setup
SQLALCHEMY_DATABASE_URL = "sqlite:///./farmer_delivery.db"
engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Import models after Base is defined
from app.models.user import User
from app.models.product import Product, ProductCategory
from app.models.order import Order, OrderItem
from app.models.delivery import Delivery

# Create tables
Base.metadata.create_all(bind=engine)

# Initialize FastAPI app
app = FastAPI(
    title="Farmer Delivery App API",
    description="A platform connecting local farmers with customers for fresh produce delivery",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Security
security = HTTPBearer()

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:8080", "http://localhost:19006"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Basic routes
@app.get("/")
async def root():
    return {"message": "Welcome to Farmer Delivery App API", "status": "running"}

@app.get("/health")
async def health_check():
    return {"status": "healthy", "version": "1.0.0", "database": "sqlite"}

@app.get("/test-db")
async def test_database(db: Session = Depends(get_db)):
    try:
        # Test database connection
        result = db.execute("SELECT 1").fetchone()
        return {"database": "connected", "test_query": "success"}
    except Exception as e:
        return {"database": "error", "message": str(e)}

# Import and include routers (simplified versions)
from app.routers import auth

app.include_router(auth.router, prefix="/api/v1/auth", tags=["Authentication"])

if __name__ == "__main__":
    print("🚀 Starting Farmer Delivery App...")
    print("📊 Database: SQLite")
    print("🌐 API Docs: http://localhost:8000/docs")
    print("❤️  Health Check: http://localhost:8000/health")
    
    uvicorn.run(
        "main_sqlite:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )
