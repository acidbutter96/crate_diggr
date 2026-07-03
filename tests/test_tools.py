from crate_diggr.agents.recommendation import recommendation_node
from crate_diggr.tools.spotify_tools import get_recent_tracks, search_similar_tracks


def test_get_recent_tracks() -> None:
    result = get_recent_tracks.invoke({})

    assert result
    assert result[0]["name"] == "Blue Monday"
    assert result[0]["artist"] == "New Order"


def test_search_similar_tracks() -> None:
    result = search_similar_tracks.invoke(
        {
            "track_name": "Enjoy the Silence",
            "artist": "Depeche Mode",
        }
    )

    assert result
    assert result[0]["name"]
    assert result[0]["artist"]
    assert result[0]["reason"]


def test_recommendation_uses_fallback_when_no_history() -> None:
    result = recommendation_node(
        {
            "user_request": "Recommend something.",
            "listening_history": [],
        }
    )

    assert result["used_fallback"] is True
    assert result["recommended_tracks"]
    assert result["errors"]
