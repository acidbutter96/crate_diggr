from uuid import uuid4

from crate_diggr.graph.state import MusicAgentState
from crate_diggr.observability.tracing import track_node


def playlist_node(state: MusicAgentState) -> MusicAgentState:
    with track_node(__name__):
        state["created_playlist_id"] = str(uuid4())
    return state
