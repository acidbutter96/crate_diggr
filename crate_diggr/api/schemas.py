from pydantic import BaseModel, Field


class RecommendationRequest(BaseModel):
    user_request: str = Field(
        ...,
        examples=["Recommend dark synth songs based on my taste."],
    )
    approved_for_write_actions: bool = False


class TrackRecommendation(BaseModel):
    name: str
    artist: str
    reason: str


class PlaylistPlan(BaseModel):
    name: str
    description: str
    tracks: list[TrackRecommendation]


class EvaluationResponse(BaseModel):
    recommendation_count: int
    has_recommendations: bool
    has_playlist_plan: bool
    write_action_approved: bool
    playlist_created: bool
    error_count: int
    quality_note: str


class RecommendationResponse(BaseModel):
    user_request: str
    listening_history: list[dict]
    recommended_tracks: list[TrackRecommendation]
    playlist_plan: PlaylistPlan
    created_playlist_id: str | None
    errors: list[str]
    evaluation: EvaluationResponse
