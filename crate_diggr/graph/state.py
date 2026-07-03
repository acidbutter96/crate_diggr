from typing import NotRequired, TypedDict


class MusicAgentState(TypedDict):
    user_request: str

    listening_history: NotRequired[list[dict]]
    recommended_tracks: NotRequired[list[dict]]

    playlist_plan: NotRequired[dict]
    approved_for_write_actions: NotRequired[bool]
    created_playlist_id: NotRequired[str | None]

    evaluation: NotRequired[dict]

    errors: NotRequired[list[str]]
    used_fallback: NotRequired[bool]
