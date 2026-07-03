from crate_diggr.graph.state import MusicAgentState
from crate_diggr.observability.tracing import track_node
from crate_diggr.tools.fallback_tools import get_fallback_recommendations
from crate_diggr.tools.spotify_tools import search_similar_tracks


def recommendation_node(state: MusicAgentState) -> MusicAgentState:
    with track_node(__name__):
        listening_history = state.get("listening_history", [])

        if not listening_history:
            recommendations = get_fallback_recommendations.invoke({})

            state["recommended_tracks"] = recommendations
            state["used_fallback"] = True
            state["errors"] = state.get("errors", []) + [
                "No listening history found. Used fallback recommendations."
            ]
            state["playlist_plan"] = {
                "name": "CrateDiggr Recomendations",
                "description": "No recommendations available yet. 😢",
                "tracks": recommendations,
            }
            return state

        seed_track = listening_history[0]

        try:
            recommendations = search_similar_tracks.invoke(
                {
                    "track_name": seed_track["name"],
                    "artist": seed_track["artist"],
                }
            )

            state["recommended_tracks"] = recommendations
            state["used_fallback"] = False

        except Exception as exc:
            recommendations = get_fallback_recommendations.invoke({})

            state["recommended_tracks"] = recommendations
            state["used_fallback"] = True
            state["errors"] = state.get("errors", []) + [
                f"Recommendation tool failed: {exc}"
            ]

        state["playlist_plan"] = {
            "name": "Crate Diggr Recommendations",
            "description": (
                f"Playlist based on {seed_track['name']}"
                f" by {seed_track['artist']}."
            ),
            "tracks": recommendations,
        }

    return state
