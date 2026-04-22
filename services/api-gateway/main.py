import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from infrastructure.settings import settings
from infrastructure.messaging import get_publisher, shutdown_publisher
from presentation.routers import (
    auth_router, users_router, integrations_router,
    irrigation_router, fieldwork_router, fertilization_router
)

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("API Gateway starting...")
    publisher = get_publisher()
    try:
        await publisher.connect()
    except Exception as e:
        logger.warning(f"Failed to connect to RabbitMQ: {e}")
    yield
    await shutdown_publisher()


app = FastAPI(title="AgriHub API Gateway", version="1.0.0", lifespan=lifespan)
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_credentials=True, allow_methods=["*"], allow_headers=["*"])

app.include_router(auth_router, prefix="/api/v1/auth", tags=["auth"])
app.include_router(users_router, prefix="/api/v1/users", tags=["users"])
app.include_router(integrations_router, prefix="/api/v1/integrations", tags=["integrations"])
app.include_router(irrigation_router, prefix="/api/v1/irrigation", tags=["irrigation"])
app.include_router(fieldwork_router, prefix="/api/v1/fieldwork", tags=["fieldwork"])
app.include_router(fertilization_router, prefix="/api/v1/fertilization", tags=["fertilization"])


@app.get("/health")
async def health():
    return {"status": "ok", "service": "api-gateway"}