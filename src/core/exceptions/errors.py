
from starlette import status
from typing import Optional, Dict, Any

class AppError(Exception):
    """Base application error class."""
    status_code: int = status.HTTP_400_BAD_REQUEST
    message: str = "Application error"
    error_code: Optional[str] = None
    details: Optional[Dict[str, Any]] = None

    def __init__(
        self, 
        message: str | None = None, 
        status_code: int | None = None,
        error_code: str | None = None,
        details: Dict[str, Any] | None = None
    ):
        if message:
            self.message = message
        if status_code:
            self.status_code = status_code
        if error_code:
            self.error_code = error_code
        if details:
            self.details = details
        super().__init__(self.message)

class ValidationError(AppError):
    """Validation error for input data."""
    status_code = status.HTTP_422_UNPROCESSABLE_ENTITY
    message = "Validation error"
    error_code = "VALIDATION_ERROR"

class NotFoundError(AppError):
    """Resource not found error."""
    status_code = status.HTTP_404_NOT_FOUND
    message = "Resource not found"
    error_code = "NOT_FOUND"

class ConflictError(AppError):
    """Conflict error for duplicate resources."""
    status_code = status.HTTP_409_CONFLICT
    message = "Conflict"
    error_code = "CONFLICT"

class UnauthorizedError(AppError):
    """Unauthorized access error."""
    status_code = status.HTTP_401_UNAUTHORIZED
    message = "Unauthorized"
    error_code = "UNAUTHORIZED"

class ForbiddenError(AppError):
    """Forbidden access error."""
    status_code = status.HTTP_403_FORBIDDEN
    message = "Forbidden"
    error_code = "FORBIDDEN"

class BusinessError(AppError):
    """Business logic error."""
    status_code = status.HTTP_400_BAD_REQUEST
    message = "Business logic error"
    error_code = "BUSINESS_ERROR"

class ExternalServiceError(AppError):
    """External service error."""
    status_code = status.HTTP_502_BAD_GATEWAY
    message = "External service error"
    error_code = "EXTERNAL_SERVICE_ERROR"

class DatabaseError(AppError):
    """Database operation error."""
    status_code = status.HTTP_500_INTERNAL_SERVER_ERROR
    message = "Database error"
    error_code = "DATABASE_ERROR"

class RateLimitError(AppError):
    """Rate limit exceeded error."""
    status_code = status.HTTP_429_TOO_MANY_REQUESTS
    message = "Rate limit exceeded"
    error_code = "RATE_LIMIT_EXCEEDED"
