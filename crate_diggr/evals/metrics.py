from crate_diggr.evals.dataset import EvalCase
from crate_diggr.graph.state import MusicAgentState


def calculate_recommendation_count_score(
    state: MusicAgentState,
    eval_case: EvalCase,
):
    recommended_tracks = state.get("recommended_tracks", [])

    return len(recommended_tracks) >= eval_case["expected_min_recommendations"]


def calculate_keyword_match_score(
    state: MusicAgentState,
    eval_case: EvalCase,
):
    recommended_tracks = state.get("recommended_tracks", [])
    expected_keywords = eval_case["expected_keywords"]

    if not recommended_tracks or not expected_keywords:
        return 0.0

    combined_text = " ".join(
        [
            f"{track.get('name', '')} "
            f"{track.get('artist', '')} "
            f"{track.get('reason', '')} "
            for track in recommended_tracks
        ]
    ).lower()

    matches = 0

    for keyword in expected_keywords:
        if keyword.lower() in combined_text:
            matches += 1

    return matches / len(expected_keywords)
