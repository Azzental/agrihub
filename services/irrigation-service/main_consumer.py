import asyncio
import logging
from infrastructure.consumers import run_consumer

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

if __name__ == "__main__":
    logger.info("Starting irrigation-service consumer...")
    asyncio.run(run_consumer())