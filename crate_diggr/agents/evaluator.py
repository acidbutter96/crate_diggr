from crate_diggr.graph.state import MusicAgentState
from crate_diggr.observability.tracing import track_node


def evaluator_node(state: MusicAgentState) -> MusicAgentState:
    with track_node(__name__):
        recommendation = state.get("recommended_tracks", [])
        state["evaluation"] = {
            "recommendation_count": len(recommendation),
            "has_recommendation": len(recommendation) > 0,
            "quality_note": (
                "MVP heuristic evaluation."
                " Later this becomes real evals"
            ),
        }

    return state
