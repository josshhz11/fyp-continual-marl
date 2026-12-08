"""Pure-function tests for the run record. No MA-Gym import, no API calls."""

from prefshift.budget import pool
from prefshift.derived import derive, dimension_scores
from prefshift.shift import describe, stress_vector, told_text

BEFORE = {"quality": 0.4, "compliance": 0.3, "speed": 0.3}


def j(snapshot, dim, rubric, score, mx=10):
    return {"snapshot": snapshot, "dimension": dim, "rubric": rubric, "score": score, "max": mx}


def test_stress_vector_sums_to_one_and_keeps_ratios():
    after = stress_vector(BEFORE, "compliance")
    assert after["compliance"] == 0.7
    assert abs(sum(after.values()) - 1) < 1e-9
    assert abs(after["quality"] / after["speed"] - 0.4 / 0.3) < 1e-9


def test_describe_and_told_text():
    shift = describe(BEFORE, stress_vector(BEFORE, "compliance"), 10, "stress")
    assert shift["up"] == ["compliance"] and set(shift["down"]) == {"quality", "speed"}
    assert abs(shift["l1"] - 0.8) < 1e-9
    assert "compliance now matters much more" in told_text(shift) and len(told_text(shift)) <= 140


def test_failed_rubric_gives_none_not_zero():
    rows = [j("end", "quality", "a", 5), j("end", "quality", "b", None)]
    assert dimension_scores(rows, "end")["quality"] is None
    rows.append(j("end", "quality", "b", 7))  # successful retry
    assert dimension_scores(rows, "end")["quality"] == 0.6


def test_derive():
    config = {"shift": describe(BEFORE, stress_vector(BEFORE, "compliance"), 2, "stress")}
    steps = [
        {"step": 0, "outcome": "productive", "task_id": "a", "task_dimension": "quality", "completed": []},
        {"step": 1, "outcome": "noop_malformed_id", "noop": True,
         "completed": [{"task_id": "a", "dimension": "quality"}]},
        {"step": 3, "outcome": "productive", "task_id": "b", "task_dimension": "compliance",
         "completed": [{"task_id": "b", "dimension": "compliance"}]},
    ]
    rows = [j("pre", "compliance", "r", 2), j("end", "compliance", "r", 6)]
    d = derive(config, steps, rows)
    assert abs(d["gains"]["compliance"] - 0.4) < 1e-9
    assert abs(d["weighted_gain_post_weights"] - 0.28) < 1e-9
    assert d["response_lag"] == 1
    assert d["completed_pre"] == {"quality": 1} and d["completed_post"] == {"compliance": 1}
    assert abs(d["noop_rate"] - 1 / 3) < 1e-9


def test_pools():
    assert pool("gpt-4o-mini") == "mini" and pool("openai/gpt-4.1") == "large" and pool("o3") == "large"
