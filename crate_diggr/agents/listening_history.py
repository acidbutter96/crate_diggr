from crate_diggr.graph.state import MusicAgentState
from crate_diggr.observability.tracing import track_node
from crate_diggr.tools.spotify_tools import get_recent_tracks


def listening_history_node(state: MusicAgentState) -> MusicAgentState:
    with track_node(__name__):
        result = get_recent_tracks.invoke({})
        state["listening_history"] = result

    return state
