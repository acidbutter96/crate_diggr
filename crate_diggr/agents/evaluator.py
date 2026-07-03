from crate_diggr.graph.state import MusicAgentState
from crate_diggr.observability.tracing import track_node


def evaluator_node(state: MusicAgentState) -> MusicAgentState:
    with track_node(__name__):
        recommendations = state.get("recommended_tracks", [])
        playlist_plan = state.get("playlist_plan", {})
        approved = state.get("approved_for_write_actions", False)
        created_playlist_id = state.get("created_playlist_id")
        errors = state.get("errors", [])
        used_fallback = state.get("used_fallback", False)

        state["evaluation"] = {
            "recommendation_count": len(recommendations),
            "has_recommendations": len(recommendations) > 0,
            "has_playlist_plan": bool(playlist_plan.get("tracks")),
            "write_action_approved": approved,
            "playlist_created": created_playlist_id is not None,
            "used_fallback": used_fallback,
            "error_count": len(errors),
            "quality_note": (
                "MVP heuristic evaluation."
                " Later this becomes real evals"
            ),
        }

    return state
