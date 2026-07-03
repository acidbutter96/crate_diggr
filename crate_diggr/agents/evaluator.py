from crate_diggr.graph.state import MusicAgentState


def evaluator_node(state: MusicAgentState) -> MusicAgentState:
    recommendation = state.get("recommended_tracks", [])

    state["evaluation"] = [
        {
            "recommendation_count": len(recommendation),
            "has_recommendation": len(recommendation) > 0,
            "quality_note": (
                "MVP heuristic evaluation. "
                "Later this becomes real evals"
            ),
        }
    ]

    return state
