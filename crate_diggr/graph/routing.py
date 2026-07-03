from crate_diggr.graph.state import MusicAgentState


def route_after_recommendation(state: MusicAgentState) -> str:
    approved = state.get("approved_for_write_actions", False)

    if approved:
        return "playlist"

    return "evaluator"
