# Custom exception handlers for consistent error response 
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse


async def unhandled_exception_handler(request: Request, exc: Exception):
    return JSONResponse(
        status_code=500,
        content={
            "detail": "Internal Server Error"
        }
    )


def register_exception_handler(app: FastAPI):
    app.add_exception_handler(Exception, unhandled_exception_handler)