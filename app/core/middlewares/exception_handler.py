from collections.abc import Awaitable, Callable
from typing import Any

from fastapi import Request, Response, status
from fastapi.encoders import jsonable_encoder
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import JSONResponse

from app.core.settings import get_settings
from app.utils.logging_config import logger

settings = get_settings()


class ExceptionHandlerMiddleware(BaseHTTPMiddleware):
    async def dispatch(
        self, request: Request, call_next: Callable[[Request], Awaitable[Response]]
    ) -> Response:
        if settings.DEBUG:
            response = await call_next(request)
            if not isinstance(response, Response):
                raise TypeError("call_next did not return a Response object")
            return response
        try:
            response = await call_next(request)
            if not isinstance(response, Response):
                raise TypeError("call_next did not return a Response object")
            return response
        except Exception as error:
            logger.fatal(error)
            return JSONResponse(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                content=jsonable_encoder({"detail": "Internal server error."}),
            )


async def validate_error_exception_handler(
    _: Request,
    exc: Any,
) -> JSONResponse:
    return JSONResponse(
        status_code=status.HTTP_400_BAD_REQUEST,
        content=jsonable_encoder({"errors": exc.errors(), "body": exc.body}),
    )
