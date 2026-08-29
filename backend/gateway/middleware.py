"""
FastAPI Middleware for Request Tracing, Correlation IDs, Execution Timing, and Standardized Error Envelopes.
"""

import time
import uuid
from fastapi import Request, Response
from fastapi.responses import JSONResponse
from starlette.middleware.base import BaseHTTPMiddleware

from backend.common.exceptions import CDPException
from backend.common.logging import logger


class RequestTracingMiddleware(BaseHTTPMiddleware):
    """Assigns unique correlation IDs, measures request latency, and injects security headers."""

    async def dispatch(self, request: Request, call_next) -> Response:
        start_time = time.perf_counter()
        correlation_id = request.headers.get("X-Correlation-ID") or str(uuid.uuid4())
        request.state.correlation_id = correlation_id

        try:
            response = await call_next(request)
            duration_ms = int((time.perf_counter() - start_time) * 1000)

            # Response Headers
            response.headers["X-Correlation-ID"] = correlation_id
            response.headers["X-Response-Time"] = f"{duration_ms}ms"
            response.headers["X-Content-Type-Options"] = "nosniff"
            response.headers["X-Frame-Options"] = "DENY"
            response.headers["X-XSS-Protection"] = "1; mode=block"

            # Access log
            logger.info(
                f"{request.method} {request.url.path} [{response.status_code}] ({duration_ms}ms)",
                extra={"correlation_id": correlation_id, "path": request.url.path, "status": response.status_code},
            )
            return response

        except CDPException as cdp_err:
            duration_ms = int((time.perf_counter() - start_time) * 1000)
            logger.warning(
                f"CDP Exception during {request.method} {request.url.path}: {cdp_err.message}",
                extra={"correlation_id": correlation_id, "error_code": cdp_err.error_code},
            )
            resp = JSONResponse(
                status_code=cdp_err.status_code,
                content=cdp_err.to_dict(),
            )
            resp.headers["X-Correlation-ID"] = correlation_id
            resp.headers["X-Response-Time"] = f"{duration_ms}ms"
            return resp

        except Exception as unhandled_err:
            duration_ms = int((time.perf_counter() - start_time) * 1000)
            logger.error(
                f"Unhandled 500 error during {request.method} {request.url.path}: {str(unhandled_err)}",
                extra={"correlation_id": correlation_id},
                exc_info=True,
            )
            resp = JSONResponse(
                status_code=500,
                content={
                    "error": {
                        "code": "INTERNAL_SERVER_ERROR",
                        "message": "An unexpected error occurred processing your request.",
                        "correlation_id": correlation_id,
                    }
                },
            )
            resp.headers["X-Correlation-ID"] = correlation_id
            resp.headers["X-Response-Time"] = f"{duration_ms}ms"
            return resp
