from uuid import uuid4

from crate_diggr.graph.state import MusicAgentState
from crate_diggr.observability.tracing import track_node


def playlist_node(state: MusicAgentState) -> MusicAgentState:
    with track_node(__name__):
        approved = state.get("approved_for_write_actions", False)

        if not approved:
            state["created_playlist_id"] = None
            return state

        state["created_playlist_id"] = str(uuid4())
    return state
