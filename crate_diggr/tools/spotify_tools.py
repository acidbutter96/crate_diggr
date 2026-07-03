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
def search_similar_tracks(
    track_name: str,
    artist: str,
) -> list[dict]:
    """
        Tool to search similar tracks
    """
    if track_name == "FAIL":
        raise RuntimeError("Simulated Spotify failure 👹")

    return [
        {
            "name": "A Forest",
            "artist": "The Cure",
            "reason": "Dark atmosphere and strong bassline.",
        },
        {
            "name": "Bizarre Love Triangle",
            "artist": "New Order",
            "reason": "Synth-pop energy similar to the listening history.",
        },
        {
            "name": "Personal Jesus",
            "artist": "Depeche Mode",
            "reason": "Dark electronic mood and iconic rhythm.",
        },
        {
            "name": "Just Like Heaven",
            "artist": "The Cure",
            "reason": "Upbeat yet melancholic, fitting the user's taste.",
        },
        {
            "name": "Temptation",
            "artist": "New Order",
            "reason": (
                "Energetic and danceable, aligning"
                " with the user's preferences."
            ),
        },
        {
            "name": "Strangelove",
            "artist": "Depeche Mode",
            "reason": (
                "Dark and emotional, resonating"
                " with the user's listening history."
            ),
        },
    ]
