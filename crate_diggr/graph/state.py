from typing import NotRequired, TypedDict


class MusicAgentState(TypedDict):
    user_request: str

    listening_history: NotRequired[list[dict]]
    recommended_tracks: NotRequired[list[dict]]
    evaluation: NotRequired[dict]

    errors: NotRequired[list[str]]
