from pydantic import BaseModel, Field


class RecommendationRequest(BaseModel):
    user_request: str = Field(
        ...,
        examples=["Recommend dark synth songs based on my taste."],
    )


class TrackRecommendation(BaseModel):
    name: str
    artist: str
    reason: str


class EvaluationResponse(BaseModel):
    recommendation_count: int
    has_recommendations: bool
    quality_note: str


class RecommendationResponse(BaseModel):
    user_request: str
    listening_history: list[dict]
    recommended_tracks: list[TrackRecommendation]
    evaluation: EvaluationResponse
