from langchain_core.tools import tool


@tool
def get_recent_tracks() -> list[dict]:
    """
        Get the user's recent tracks from Spotify.
        This is a mock yet, but a day it will be a real one, watch out
        hahahaha 🙅🏻‍♀️🤠
    """
    return [
        {
            "name": "Blue Monday",
            "artist": "New Order",
            "mood": "danceable dark synth",
        },
        {
            "name": "Enjoy the Silence",
            "artist": "Depeche Mode",
            "mood": "dark electronic pop",
        },
    ]


@tool
def search_similar_tracks() -> list[dict]:
    """
        New tool to search for similar tracks based on a given track or artist.
    """
    return []
