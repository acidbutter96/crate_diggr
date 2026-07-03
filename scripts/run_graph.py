from crate_diggr.graph.workflow import build_music_graph


def main():
    graph = build_music_graph()

    result = graph.invoke(
        {
            "user_request": "Recommend dark synth songs based on my taste",
        }
    )

    # print(result)


if __name__ == "__main__":
    main()
