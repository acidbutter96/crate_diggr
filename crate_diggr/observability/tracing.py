import logging
import time
from typing import Iterator


logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger("crate_diggr")


def track_node(node_name: str) -> Iterator[None]:
    start = time.perf_counter()

    try:
        ...  # do something
        yield

    except Exception:
        ...
        raise
