from crate_diggr.evals.dataset import EvalCase
from crate_diggr.graph.state import MusicAgentState


def calculate_recommendation_count_score(
    state: MusicAgentState,
    eval_case: EvalCase,
):
    ...


def calculate_keyword_match_score(
    state: MusicAgentState,
    eval_case: EvalCase,
):
    ...
