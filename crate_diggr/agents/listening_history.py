from crate_diggr.graph.state import MusicAgentState


def listening_history_node(state: MusicAgentState) -> MusicAgentState:
    state["listening_history"] = [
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

    return state
