import logging
import time
from collections.abc import Iterator
from contextlib import contextmanager

logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger("crate_diggr")


@contextmanager
def track_node(node_name: str) -> Iterator[None]:
    start = time.perf_counter()

    try:
        logger.info(
            "node=%s - status=started",
            node_name,
        )

        yield

        latency_ms = (time.perf_counter() - start) * 1000
        logger.info(
            "node=%s - status=completed - latency_ms=%.2f",
            node_name,
            latency_ms,
        )

    except Exception:
        latency_ms = (time.perf_counter() - start) * 1000
        logger.exception(
            "node=%s - status=failed - latency_ms=%.2f",
            node_name,
            latency_ms,
        )

        raise
