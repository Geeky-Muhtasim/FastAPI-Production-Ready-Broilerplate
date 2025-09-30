from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.trustedhost import TrustedHostMiddleware
from starlette.middleware.gzip import GZipMiddleware
from core.config import settings
from core.logging.logger import configure_logging
from core.middleware.request_id import RequestIDMiddleware
from core.exceptions.handlers import register_exception_handlers
from core.rate_limit.limiter import limiter, RateLimitMiddleware
from presentation.api import api

configure_logging()

app = FastAPI(
    title=settings.APP_NAME,
    version="0.2.0",
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json",
    description="""
    FastAPI SOLID Architecture Boilerplate
    
    A production-ready FastAPI boilerplate implementing SOLID principles and Clean Architecture.
    
    ## Features
    
    * **Authentication**: JWT-based authentication with role-based access control
    * **Authorization**: Permission-based authorization system
    * **Rate Limiting**: Built-in rate limiting for API endpoints
    * **Error Handling**: Comprehensive error handling with structured responses
    * **Logging**: Structured logging with request ID tracking
    * **Testing**: Complete test suite with unit, integration, and API tests
    * **Docker**: Containerization support for development and production
    * **CI/CD**: GitHub Actions pipeline for automated testing and deployment
    
    ## Architecture
    
    This application follows Clean Architecture principles:
    
    * **Domain Layer**: Pure business logic, framework-independent
    * **Infrastructure Layer**: External concerns (database, external APIs)
    * **Presentation Layer**: Thin API layer (FastAPI routers)
    * **Core Layer**: Shared utilities and cross-cutting concerns
    """,
    contact={
        "name": "API Support",
        "email": "support@example.com",
    },
    license_info={
        "name": "MIT",
        "url": "https://opensource.org/licenses/MIT",
    },
)

# Security middleware
app.add_middleware(
    TrustedHostMiddleware,
    allowed_hosts=["localhost", "127.0.0.1", "*.example.com"]
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE", "PATCH", "OPTIONS"],
    allow_headers=["*"],
    expose_headers=["X-Request-ID"]
)

# Compression middleware
app.add_middleware(GZipMiddleware, minimum_size=1000)

# Request ID middleware
app.add_middleware(RequestIDMiddleware)

# Rate limiting middleware
app.add_middleware(RateLimitMiddleware, limiter=limiter)

# Register exception handlers
register_exception_handlers(app)

# Include API routes
app.include_router(api)

@app.get("/health", tags=["health"])
def health():
    """Health check endpoint."""
    return {
        "status": "ok",
        "version": "0.2.0",
        "environment": settings.ENV,
        "debug": settings.DEBUG
    }

@app.get("/", tags=["root"])
def root():
    """Root endpoint with API information."""
    return {
        "message": "FastAPI SOLID Architecture Boilerplate",
        "version": "0.2.0",
        "docs": "/docs",
        "redoc": "/redoc",
        "health": "/health"
    }