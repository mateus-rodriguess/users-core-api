import logging

from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError
from fastapi.responses import ORJSONResponse
from starlette.middleware.cors import CORSMiddleware

from app.core.logging_config import setup_logging
from app.core.settings import get_settings
from app.modules.main_router import router as api_router
from app.shared.dependencies import lifespan
from app.shared.middlewares.exception_handler import (
    ExceptionHandlerMiddleware,
    validate_error_exception_handler,
)
from app.shared.middlewares.request_id import RequestIdMiddleware
from app.shared.middlewares.utils_header import header_utils
from app.utils.indentifier import custom_generate_unique_id

setup_logging(log_level="DEBUG")

logger = logging.getLogger(__name__)

settings = get_settings()

APP_NAME = settings.APP_NAME
VERSION = settings.VERSION
DEBUG = settings.DEBUG
DESCRIPTION = settings.DESCRIPTION
DESCRIPTION_AUTH = settings.DESCRIPTION_AUTH
BACKEND_CORS_ORIGINS = settings.BACKEND_CORS_ORIGINS


app = FastAPI(
    debug=DEBUG,
    version=VERSION,
    title=APP_NAME,
    description=DESCRIPTION,
    openapi_url="/openapi.json",
    generate_unique_id_function=custom_generate_unique_id,
    lifespan=lifespan,
    default_response_class=ORJSONResponse,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[str(origin).strip("/") for origin in BACKEND_CORS_ORIGINS],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.add_middleware(ExceptionHandlerMiddleware)
app.add_exception_handler(RequestValidationError, validate_error_exception_handler)
app.middleware("http")(header_utils)
app.add_middleware(RequestIdMiddleware)
app.include_router(router=api_router)
