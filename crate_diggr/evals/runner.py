

from crate_diggr.evals.dataset import load_golden_dataset
from crate_diggr.evals.metrics import (
    calculate_keyword_match_score,
    calculate_recommendation_count_score,
)
from crate_diggr.graph.workflow import build_music_graph


def main():
    graph = build_music_graph()
    dataset = load_golden_dataset()

    total_cases = len(dataset)
    passed_count_check = 0
    keyword_scores = []

    for eval_case in dataset:
        result = graph.invoke(
            {
                "user_request": eval_case["user_request"],
            }
        )

        payload = {
            "state": result,
            "eval_case": eval_case
        }

        count_passed = calculate_recommendation_count_score(
            **payload,
        )
        keyword_score = calculate_keyword_match_score(
            **payload,
        )

        if count_passed:
            passed_count_check += 1

        keyword_scores.append(keyword_score)

        print("\n=== Eval Case ===")
        print(f"Request: {eval_case['user_request']}")
        print(f"Count passed: {count_passed}")
        print(f"Keyword score: {keyword_score:.2f}")
        print(f"Recommendations: {len(result.get('recommended_tracks', []))}")

    count_pass_rate = (
        passed_count_check / total_cases
        if total_cases else 0.0
    )
    average_keyword_score = (
        sum(keyword_scores) / len(keyword_scores)
        if keyword_scores
        else 0.0
    )

    print("\n=== Final Eval Results ===")
    print(f"Count pass rate: {count_pass_rate:.2%}")
    print(f"Average keyword score: {average_keyword_score:.2%}")


if __name__ == "__main__":
    main()
