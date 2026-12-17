"""One file turns every error into the same JSON shape."""
from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from app.core.errors import AppError


def _error(code: str, message: str, status: int) -> JSONResponse:
    return JSONResponse({"error": {"code": code, "message": message}}, status_code=status)


def register_error_handlers(app: FastAPI) -> None:
    @app.exception_handler(AppError)
    async def app_error(_: Request, e: AppError):
        return _error(e.code, e.message, e.status)

    @app.exception_handler(RequestValidationError)
    async def validation(_: Request, e: RequestValidationError):
        first = e.errors()[0]
        return _error("validation_error", f"{first['loc'][-1]}: {first['msg']}", 422)
