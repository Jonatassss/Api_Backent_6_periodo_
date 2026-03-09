from fastapi import FastAPI, Request, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from app.core.database import init_db
from app.core.exceptions import AppError
from app.core.responses import create_response
from app.routes import courses, enrollments, relations, users


def create_app() -> FastAPI:
    app = FastAPI(title="StudyManager API")

    @app.on_event("startup")
    def on_startup() -> None:
        init_db()

    @app.exception_handler(AppError)
    async def app_error_handler(_: Request, exc: AppError) -> JSONResponse:
        body = create_response(False, exc.message, None)
        return JSONResponse(status_code=exc.status_code, content=body)

    @app.exception_handler(RequestValidationError)
    async def validation_error_handler(_: Request, exc: RequestValidationError) -> JSONResponse:
        body = create_response(False, "Validation error", exc.errors())
        return JSONResponse(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, content=body)

    @app.get("/", tags=["health"])
    async def healthcheck() -> dict:
        return create_response(True, "StudyManager API is running", None)

    app.include_router(users.router)
    app.include_router(courses.router)
    app.include_router(enrollments.router)
    app.include_router(relations.router)

    return app


app = create_app()

