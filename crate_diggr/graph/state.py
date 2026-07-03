from typing_extensions import NotRequired, TypedDict


class MusicAgentState(TypedDict):
    user_request: str

    listening_history: NotRequired[list[dict]]
    recommended_tracks: NotRequired[list[dict]]
    evaluation: NotRequired[list[dict]]

    errors: NotRequired[list[str]]
