from langchain_core.tools import tool


@tool
def get_fallback_recommendations() -> list[dict]:
    """Return a safe set of recommendations when primary discovery fails."""
    return [
        {
            "name": "Blue Monday",
            "artist": "New Order",
            "reason": "Safe fallback: classic dark synth-pop reference.",
        },
        {
            "name": "Enjoy the Silence",
            "artist": "Depeche Mode",
            "reason": "Safe fallback: dark electronic pop reference.",
        },
        {
            "name": "A Forest",
            "artist": "The Cure",
            "reason": "Safe fallback: gothic post-punk atmosphere.",
        },
    ]
