import json
from pathlib import Path
from typing import TypedDict


class EvalCase(TypedDict):
    user_request: str
    expected_min_recommendations: int
    expected_keywords: list[str]


def load_golden_dataset(
    path: str = "crate_diggr/evals/golden_dataset.json",
) -> list[EvalCase]:
    dataset_path = Path(path)

    with dataset_path.open() as f:
        return json.load(f)
