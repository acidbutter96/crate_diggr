from crate_diggr.graph.workflow import build_music_graph


def test_graph_returns_recommendations() -> None:
    graph = build_music_graph()

    result = graph.invoke(
        {
            "user_request": "Recommend dark synth songs",
        },
    )

    assert result["listening_history"]
    assert result["recommended_tracks"]
    assert result["evaluation"]["has_recommendation"] is True
