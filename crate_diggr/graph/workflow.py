from langgraph.graph import END, START, StateGraph

from crate_diggr.agents.evaluator import evaluator_node
from crate_diggr.agents.listening_history import listening_history_node
from crate_diggr.agents.playlist import playlist_node
from crate_diggr.agents.recommendation import recommendation_node
from crate_diggr.graph.routing import route_after_recommendation
from crate_diggr.graph.state import MusicAgentState


def build_music_graph():
    graph = StateGraph(MusicAgentState)

    # add the nodes
    graph.add_node("listening_history", listening_history_node)
    graph.add_node("recommendation", recommendation_node)
    graph.add_node("playlist", playlist_node)
    graph.add_node("evaluator", evaluator_node)

    # add edges

    graph.add_edge(START, "listening_history")
    graph.add_edge("listening_history", "recommendation")
    graph.add_conditional_edges(
        "recommendation",
        route_after_recommendation,
        {
            "playlist": "playlist",
            "evaluator": "evaluator",
        },
    )
    graph.add_edge("playlist", "evaluator")
    graph.add_edge("evaluator", END)

    return graph.compile()
