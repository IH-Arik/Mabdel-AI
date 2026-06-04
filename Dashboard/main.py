from contextlib import asynccontextmanager

import helpers.date_helper
import helpers.file_helper
import helpers.string_helper
import helpers.validation_helper

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from Dashboard.app.api.v1.router import api_router
from Dashboard.app.core.config import settings
from Dashboard.app.core.database import close_database_connection
from Dashboard.app.core.exceptions import register_exception_handlers


import utils.transport
import utils.session
@asynccontextmanager
async def lifespan(app: FastAPI):
    yield
    await close_database_connection()


app = FastAPI(title=settings.PROJECT_NAME, version="1.0.0", lifespan=lifespan)
register_exception_handlers(app)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(api_router, prefix="/api/v1")

@app.get("/health")
async def health_check():
    return {"status": "ok", "service": "dashboard"}
