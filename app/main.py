from fastapi import FastAPI
from prometheus_fastapi_instrumentator import Instrumentator
from app.api import auth_routes, predict_route
from app.middlewares.logging_middlewares import LoggingMiddleaware
from app.core.exceptions import register_exception_handler


app = FastAPI(title='Car Price prediction')

# link middleware
app.add_middleware(LoggingMiddleaware)

# Link endpoints
app.include_router(auth_routes.router, tags=['auth'])
app.include_router(predict_route.router, tags=['Prediction'])

# monitoring using Promethus
Instrumentator().instrument(app).expose(app)

# add exception handler
register_exception_handler(app)