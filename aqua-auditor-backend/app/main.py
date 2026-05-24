import sys
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from loguru import logger
from app.config import settings
from app.routers import health, calculate, regions

# Configure Loguru for beautiful, structured logging
logger.remove()
logger.add(sys.stdout, format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | <level>{level: <8}</level> | <cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> - <level>{message}</level>")

def create_app() -> FastAPI:
    application = FastAPI(title=settings.app_name, version=settings.app_version)
    
    # Enable CORS for frontend API consumption
    application.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    
    application.include_router(health.router, tags=["Health"])
    application.include_router(calculate.router, tags=["Calculation"])
    application.include_router(regions.router, tags=["Regions"])
    
    # Middleware to log every incoming request
    @application.middleware("http")
    async def log_requests(request: Request, call_next):
        logger.info(f"Incoming request: {request.method} {request.url}")
        response = await call_next(request)
        logger.info(f"Response status: {response.status_code}")
        return response
        
    return application

app = create_app()
logger.info(f"Starting {settings.app_name} v{settings.app_version}...")
