# Logs all incoming requuests and outgoing responses
import logging
from starlette.middleware.base import BaseHTTPMiddleware


class LoggingMiddleaware(BaseHTTPMiddleware):
    async def dispatch(self, request, call_next):
        logging.info(f"Request: {request.method} {request.url}")
        response = await call_next(request)
        logging.info(f"Rsponse: {response.status_code}")
        return response