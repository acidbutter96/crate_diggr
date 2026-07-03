from langchain_core.tools import tool


@tool
def get_recent_tracks() -> list[dict]:
    """
        New tool to fetch the user's recently played tracks from Spotify.
    """
    return {}


@tool
def search_similar_tracks() -> list[dict]:
    """
        New tool to search for similar tracks based on a given track or artist.
    """
    return {}
