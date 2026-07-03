from uuid import UUID

import pytest

from crate_diggr.graph.state import MusicAgentState
from crate_diggr.graph.workflow import build_music_graph


@pytest.fixture
def graph_result():
    def result(
        ma_state: MusicAgentState | None = None,
    ):
        state = ma_state or {
            "user_request": "Recommend dark synth songs.",
        }
        graph = build_music_graph()
        return graph.invoke(state)

    return result


def test_graph_returns_recommendations(graph_result) -> None:
    result = graph_result()

    assert result["listening_history"]
    assert result["recommended_tracks"]
    assert result["evaluation"]["has_recommendations"] is True


def test_graph_does_not_create_playlist_without_approval(graph_result) -> None:
    result = graph_result({"user_request": "Recommend dark synth songs."})

    assert result
    assert result["evaluation"]
    assert result["evaluation"]["has_playlist_plan"] is True
    assert result.get("playlist_plan")
    assert result.get("created_playlist_id") is None


def test_graph_creates_playlist_with_approval(graph_result) -> None:
    result = graph_result(
        {
            "user_request": "Recommend dark synth songs.",
            "approved_for_write_actions": True,
        }
    )

    assert result
    assert result["evaluation"]
    assert result["evaluation"]["has_playlist_plan"] is True
    assert result["playlist_plan"]

    created_playlist_id = result.get("created_playlist_id")
    assert created_playlist_id
    assert UUID(created_playlist_id).version == 4
