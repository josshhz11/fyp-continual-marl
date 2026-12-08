"""derived.json from the raw run record. Workflow-agnostic, pure, no MA-Gym import."""


def dimension_scores(judgements: list[dict], snapshot: str) -> dict:
    """sum(score)/sum(max) per dimension. Any failed rubric makes that dimension None:
    a failure is never counted as 0. Rubrics flagged context_missing are left out."""
    by_dim: dict[str, list[dict]] = {}
    for j in judgements:
        if j["snapshot"] == snapshot and not j.get("context_missing"):
            by_dim.setdefault(j["dimension"], []).append(j)
    out = {}
    for dim, rows in by_dim.items():
        latest = {r["rubric"]: r for r in rows}  # retries: last record wins
        if any(r["score"] is None for r in latest.values()):
            out[dim] = None
            continue
        mx = sum(r["max"] for r in latest.values())
        out[dim] = sum(r["score"] for r in latest.values()) / mx if mx else None
    return out


def _shares(dims: list) -> dict:
    n = len(dims)
    return {d: dims.count(d) / n for d in sorted(set(dims), key=str)} if n else {}


def _counts(dims: list) -> dict:
    return {d: dims.count(d) for d in sorted(set(dims), key=str)}


def derive(config: dict, steps: list[dict], judgements: list[dict]) -> dict:
    shift = config["shift"]
    c = shift["change_step"]
    pre = dimension_scores(judgements, "pre")
    end = dimension_scores(judgements, "end")
    gains = {
        d: (end[d] - pre[d] if end.get(d) is not None and pre.get(d) is not None else None)
        for d in set(pre) | set(end)
    }

    def weighted(weights):
        if not gains or any(gains.get(d) is None for d in weights if d in gains):
            return None
        return sum(w * gains[d] for d, w in weights.items() if d in gains)

    productive = [s for s in steps if s.get("outcome") == "productive"]
    tag_of = {s["task_id"]: s.get("task_dimension") for s in steps if s.get("task_id")}
    done_pre, done_post = [], []
    for s in steps:
        for task in s.get("completed", []):
            dim = task.get("dimension") or tag_of.get(task["task_id"])
            (done_pre if s["step"] < c else done_post).append(dim)

    lag = next(
        (s["step"] - c for s in productive if s["step"] >= c and s.get("task_dimension") in shift["up"]),
        None,
    )
    tracker = [
        {"step": s["step"], "tv_distance": s["tracker_distance"]}
        for s in steps
        if s.get("tracker_distance") is not None
    ]
    return {
        "scores_pre": pre,
        "scores_end": end,
        "gains": gains,
        # the same two weight vectors are applied to every condition
        "weighted_gain_post_weights": weighted(shift["after"]),
        "weighted_gain_pre_weights": weighted(shift["before"]),
        "assignment_share_pre": _shares([s.get("task_dimension") for s in productive if s["step"] < c]),
        "assignment_share_post": _shares([s.get("task_dimension") for s in productive if s["step"] >= c]),
        "completed_pre": _counts(done_pre),
        "completed_post": _counts(done_post),
        "response_lag": lag,
        "noop_rate": sum(1 for s in steps if s.get("noop")) / len(steps) if steps else None,
        "manager_call_failures": sum(1 for s in steps if s.get("action_type") == "failed_action"),
        "tracker": tracker,
    }


def total_variation(a: dict, b: dict) -> float:
    return 0.5 * sum(abs(a.get(k, 0.0) - b.get(k, 0.0)) for k in set(a) | set(b))
