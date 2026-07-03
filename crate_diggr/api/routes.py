from fastapi import APIRouter

from crate_diggr.api.schemas import (
    RecommendationRequest,
    RecommendationResponse,
)
from crate_diggr.graph.workflow import build_music_graph

router = APIRouter()


@router.get("/health")
def health_check() -> dict:
    return {"status": "ok"}


@router.post(
    "/recommend",
    response_model=RecommendationResponse,
)
def recommend_tracks(
    payload: RecommendationRequest,
) -> RecommendationResponse:
    graph = build_music_graph()

    result = graph.invoke(
        {
            "user_request": payload.user_request,
            "approved_for_write_actions": payload.approved_for_write_actions,
        }
    )

    return RecommendationResponse(
        user_request=result["user_request"],
        listening_history=result.get("listening_history", []),
        recommended_tracks=result.get("recommended_tracks", []),
        playlist_plan=result["playlist_plan"],
        created_playlist_id=result.get("created_playlist_id"),
        errors=result.get("errors", []),
        evaluation=result["evaluation"],
    )
