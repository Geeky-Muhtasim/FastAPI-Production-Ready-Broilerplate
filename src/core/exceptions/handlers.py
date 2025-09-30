
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from starlette import status
from sqlalchemy.exc import SQLAlchemyError
from pydantic import ValidationError as PydanticValidationError
from slowapi.errors import RateLimitExceeded
from loguru import logger
from .errors import AppError

def register_exception_handlers(app: FastAPI):
    """Register all exception handlers for the application."""
    
    @app.exception_handler(AppError)
    async def app_error_handler(request: Request, exc: AppError):
        """Handle custom application errors."""
        logger.error(
            "Application error occurred",
            error_code=exc.error_code,
            message=exc.message,
            status_code=exc.status_code,
            details=exc.details,
            path=request.url.path,
            method=request.method
        )
        
        response_data = {
            "error": {
                "code": exc.error_code or "APPLICATION_ERROR",
                "message": exc.message,
                "details": exc.details
            }
        }
        
        return JSONResponse(
            status_code=exc.status_code,
            content=response_data
        )

    @app.exception_handler(PydanticValidationError)
    async def validation_error_handler(request: Request, exc: PydanticValidationError):
        """Handle Pydantic validation errors."""
        logger.warning(
            "Validation error occurred",
            errors=exc.errors(),
            path=request.url.path,
            method=request.method
        )
        
        response_data = {
            "error": {
                "code": "VALIDATION_ERROR",
                "message": "Validation failed",
                "details": exc.errors()
            }
        }
        
        return JSONResponse(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            content=response_data
        )

    @app.exception_handler(SQLAlchemyError)
    async def database_error_handler(request: Request, exc: SQLAlchemyError):
        """Handle database errors."""
        logger.error(
            "Database error occurred",
            error=str(exc),
            error_type=type(exc).__name__,
            path=request.url.path,
            method=request.method
        )
        
        response_data = {
            "error": {
                "code": "DATABASE_ERROR",
                "message": "Database operation failed",
                "details": None
            }
        }
        
        return JSONResponse(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            content=response_data
        )

    @app.exception_handler(RateLimitExceeded)
    async def rate_limit_handler(request: Request, exc: RateLimitExceeded):
        """Handle rate limit exceeded errors."""
        logger.warning(
            "Rate limit exceeded",
            path=request.url.path,
            method=request.method,
            client_ip=request.client.host if request.client else None
        )
        
        response_data = {
            "error": {
                "code": "RATE_LIMIT_EXCEEDED",
                "message": "Rate limit exceeded",
                "details": {
                    "retry_after": exc.retry_after
                }
            }
        }
        
        return JSONResponse(
            status_code=status.HTTP_429_TOO_MANY_REQUESTS,
            content=response_data,
            headers={"Retry-After": str(exc.retry_after)}
        )

    @app.exception_handler(Exception)
    async def unhandled_error_handler(request: Request, exc: Exception):
        """Handle all unhandled exceptions."""
        logger.error(
            "Unhandled error occurred",
            error=str(exc),
            error_type=type(exc).__name__,
            path=request.url.path,
            method=request.method,
            exc_info=True
        )
        
        response_data = {
            "error": {
                "code": "INTERNAL_SERVER_ERROR",
                "message": "Internal server error",
                "details": None
            }
        }
        
        return JSONResponse(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            content=response_data
        )
