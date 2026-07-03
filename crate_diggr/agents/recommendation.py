from crate_diggr.graph.state import MusicAgentState
from crate_diggr.observability.tracing import track_node
from crate_diggr.tools.spotify_tools import search_similar_tracks


def recommendation_node(state: MusicAgentState) -> MusicAgentState:
    with track_node(__name__):
        listening_history: list[dict] = state.get("listening_history", [])

        if not listening_history:
            state["recommended_tracks"] = []
            state["playlist_plan"] = {
                "name": "CrateDiggr Recomendations",
                "description": "No recommendations available yet. 😢",
                "tracks": [],
            }
            return state

        seed_track = listening_history[0]  # last played track is the seed
        recommendations = search_similar_tracks.invoke(
            {
                "track_name": seed_track["name"],
                "artist": seed_track["artist"],
            }
        )

        state["recommended_tracks"] = recommendations
        state["playlist_plan"] = {
            "name": "Crate Diggr Recommendations",
            "description": (
                f"Playlist based on {seed_track['name']}"
                f" by {seed_track['artist']}."
            ),
            "tracks": recommendations,
        }

    return state
