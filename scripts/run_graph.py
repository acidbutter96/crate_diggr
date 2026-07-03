from crate_diggr.graph.workflow import build_music_graph


def main():
    graph = build_music_graph()

    graph.invoke(
        {
            "user_request": "Recommend dark synth songs based on my taste",
        }
    )


if __name__ == "__main__":
    main()
