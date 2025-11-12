from fastapi import Request, Response, HTTPException, status
from starlette.middleware.base import BaseHTTPMiddleware
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded
from typing import Dict
import time

# Initialize rate limiter
limiter = Limiter(key_func=get_remote_address)


class RateLimitMiddleware(BaseHTTPMiddleware):
    """Rate limiting middleware for API protection"""

    def __init__(self, app, calls: int = 60, period: int = 60):
        super().__init__(app)
        self.calls = calls  # Number of calls allowed
        self.period = period  # Time period in seconds
        self.clients: Dict[str, Dict] = {}

    async def dispatch(self, request: Request, call_next):
        # Get client IP address
        client_ip = get_remote_address(request)
        current_time = time.time()

        # Clean up old entries
        self._cleanup_old_entries(current_time)

        # Check if client exists
        if client_ip not in self.clients:
            self.clients[client_ip] = {
                "count": 1,
                "reset_time": current_time + self.period
            }
        else:
            client_data = self.clients[client_ip]

            # Check if period has reset
            if current_time > client_data["reset_time"]:
                client_data["count"] = 1
                client_data["reset_time"] = current_time + self.period
            else:
                client_data["count"] += 1

                # Check if rate limit exceeded
                if client_data["count"] > self.calls:
                    raise HTTPException(
                        status_code=status.HTTP_429_TOO_MANY_REQUESTS,
                        detail="Rate limit exceeded",
                        headers={
                            "X-RateLimit-Limit": str(self.calls),
                            "X-RateLimit-Remaining": "0",
                            "X-RateLimit-Reset": str(int(client_data["reset_time"]))
                        }
                    )

        response = await call_next(request)

        # Add rate limit headers
        client_data = self.clients.get(client_ip, {})
        remaining = max(0, self.calls - client_data.get("count", 0))
        response.headers["X-RateLimit-Limit"] = str(self.calls)
        response.headers["X-RateLimit-Remaining"] = str(remaining)
        response.headers["X-RateLimit-Reset"] = str(int(client_data.get("reset_time", 0)))

        return response

    def _cleanup_old_entries(self, current_time: float):
        """Remove old entries to prevent memory leaks"""
        expired_ips = [
            ip for ip, data in self.clients.items()
            if current_time > data["reset_time"] + self.period
        ]
        for ip in expired_ips:
            del self.clients[ip]


# Rate limit decorator for specific endpoints
def rate_limit(calls: int = 60, period: int = 60):
    """Rate limit decorator for specific endpoints"""
    return limiter.limit(f"{calls}/{period}minutes")