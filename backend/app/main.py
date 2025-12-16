"""
Main FastAPI application entry point.

Why this file exists:
- Initializes the FastAPI app
- Sets up middleware (CORS, etc.)
- Registers all route handlers
- Creates database tables on startup
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import settings
import logging

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Initialize FastAPI app
app = FastAPI(
    title="AI Math Tutor API",
    version="1.0.0",
    description="Backend API for AI Math Tutor SaaS",
    docs_url="/docs",  # Swagger UI at /docs
    redoc_url="/redoc"  # ReDoc at /redoc
)

# CORS middleware - allows frontend to make requests
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],  # Allow all HTTP methods
    allow_headers=["*"],  # Allow all headers
)

# Try to initialize database tables
try:
    from app.database import engine
    from app import models
    
    # Create all tables if they don't exist
    models.Base.metadata.create_all(bind=engine)
    logger.info("✅ Database connected and tables created")
except Exception as e:
    logger.error(f"❌ Database initialization failed: {e}")
    logger.warning("⚠️  Continuing without database (limited functionality)")

# Root endpoint
@app.get("/")
def root():
    """
    Root endpoint - basic info about the API.
    Useful for verifying the API is running.
    """
    return {
        "message": "AI Math Tutor API",
        "version": "1.0.0",
        "status": "healthy",
        "docs": "/docs",
        "environment": settings.ENVIRONMENT
    }

# Health check endpoint
@app.get("/health")
def health_check():
    """
    Health check endpoint for monitoring and load balancers.
    Returns 200 if the service is up.
    """
    return {
        "status": "ok",
        "environment": settings.ENVIRONMENT,
        "database": "connected" if _check_database() else "disconnected"
    }

def _check_database():
    """Check if database is accessible"""
    try:
        from app.database import engine
        with engine.connect() as conn:
            conn.execute("SELECT 1")
        return True
    except:
        return False

# Startup event
@app.on_event("startup")
async def startup_event():
    """Runs when the application starts"""
    logger.info("🚀 Starting AI Math Tutor API...")
    logger.info(f"📍 Environment: {settings.ENVIRONMENT}")
    logger.info(f"🔗 Database: {settings.DATABASE_URL.split('@')[-1] if '@' in settings.DATABASE_URL else 'SQLite'}")

# Shutdown event
@app.on_event("shutdown")
async def shutdown_event():
    """Runs when the application shuts down"""
    logger.info("👋 Shutting down AI Math Tutor API...")

# Import and register routers (will be added in future sprints)
# from app.routes import solve, check, tutor, conversations
# app.include_router(solve.router, prefix="/api/v1", tags=["solve"])
# app.include_router(check.router, prefix="/api/v1", tags=["check"])
# app.include_router(tutor.router, prefix="/api/v1", tags=["tutor"])
# app.include_router(conversations.router, prefix="/api/v1", tags=["conversations"])