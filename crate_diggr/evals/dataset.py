import json
from pathlib import Path
from typing import TypedDict


class EvalCase(TypedDict):
    user_request: str
    expected_min_recommendations: int
    expected_keywords: list[str]


def load_golden_dataset(
    path: str = "data/golden_dataset.json",
) -> list[EvalCase]:
    dataset_path = Path(Path().resolve() / path)

    with dataset_path.open() as f:
        return json.load(f)
