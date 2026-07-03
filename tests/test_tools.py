from crate_diggr.tools.spotify_tools import (
    get_recent_tracks,
    search_similar_tracks,
)


## ========== SPOTIFY TOOLS TESTS ============== ##
def test_get_recent_tracks():
    result = get_recent_tracks.invoke({})

    assert len(result)

    assert result[0]["name"] == "Blue Monday"
    assert result[0]["artist"] == "New Order"


def test_search_similar_tracks():
    result = search_similar_tracks.invoke(
        {
            "track_name": "Enjoy the Silence",
            "artist": "Depeche Mode",
        }
    )

    assert len(result) > 0

    assert result[0]["name"]
    assert result[0]["artist"]
    assert result[0]["reason"]
