from crate_diggr.graph.state import MusicAgentState


def recommendation_node(state: MusicAgentState) -> MusicAgentState:
    state["recommended_tracks"] = [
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

    return state
