import logging
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from infrastructure.database import engine
from infrastructure.messaging import get_publisher, shutdown_publisher
from presentation.routers import router

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Fertilization service starting...")
    publisher = get_publisher()
    try:
        await publisher.connect()
    except Exception as e:
        logger.warning(f"Failed to connect to RabbitMQ: {e}")
    yield
    await shutdown_publisher()
    await engine.dispose()

app = FastAPI(
    title="Fertilization Service",
    description = "Plant fertilizer tracker service for AgriHub.", 
    version="1.0.0", 
    lifespan=lifespan
    )
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_credentials=True, allow_methods=["*"], allow_headers=["*"])
app.include_router(router, prefix="/api/v1/fertilization", tags=["fertilization"])

@app.get("/health")
async def health():
    return {"status": "ok", "service": "fertilization-service"}