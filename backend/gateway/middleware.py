import re
import time
import uuid
from typing import Any
from fastapi import Request, Response
from fastapi.responses import JSONResponse
from starlette.middleware.base import BaseHTTPMiddleware

from backend.common.exceptions import CDPException
from backend.common.logging import logger

SAFE_CORRELATION_ID_REGEX = re.compile(r"^[a-zA-Z0-9\-_]{1,64}$")


def _inject_security_headers(headers: Any, correlation_id: str, duration_ms: int) -> None:
    """Inject standard enterprise security and telemetry headers."""
    headers["X-Correlation-ID"] = correlation_id
    headers["X-Request-ID"] = correlation_id
    headers["X-Response-Time"] = f"{duration_ms}ms"
    headers["X-Content-Type-Options"] = "nosniff"
    headers["X-Frame-Options"] = "DENY"
    headers["X-XSS-Protection"] = "1; mode=block"
    headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
    headers["Permissions-Policy"] = "camera=(), microphone=(), geolocation=()"


class RequestTracingMiddleware(BaseHTTPMiddleware):
    """Assigns unique correlation IDs, measures request latency, and injects security headers."""

    async def dispatch(self, request: Request, call_next) -> Response:
        start_time = time.perf_counter()
        raw_corr_id = request.headers.get("X-Correlation-ID") or request.headers.get("X-Request-ID") or ""
        if raw_corr_id and SAFE_CORRELATION_ID_REGEX.match(raw_corr_id):
            correlation_id = raw_corr_id
        else:
            correlation_id = str(uuid.uuid4())

        request.state.correlation_id = correlation_id

        try:
            response = await call_next(request)
            duration_ms = int((time.perf_counter() - start_time) * 1000)

            # Response Headers
            _inject_security_headers(response.headers, correlation_id, duration_ms)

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
            _inject_security_headers(resp.headers, correlation_id, duration_ms)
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
            _inject_security_headers(resp.headers, correlation_id, duration_ms)
            return resp
