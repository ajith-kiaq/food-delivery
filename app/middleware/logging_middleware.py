import logging
import time

from starlette.middleware.base import BaseHTTPMiddleware
from fastapi import Request


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

logger = logging.getLogger("food-delivery")


class LoggingMiddleware(BaseHTTPMiddleware):

    async def dispatch(self, request: Request, call_next):

        start_time = time.time()

        logger.info(
            f"Incoming Request : {request.method} {request.url.path}"
        )

        response = await call_next(request)

        process_time = time.time() - start_time

        logger.info(
            f"Completed : {response.status_code} "
            f"in {process_time:.3f} sec"
        )

        return response