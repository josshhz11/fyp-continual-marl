"""One controlled preference shift per run. Works on any workflow: dimension names
come from the weight vectors themselves. Pure functions, no MA-Gym import."""

STRESS_LEVEL = 0.7


def stress_vector(before: dict, up: str, level: float = STRESS_LEVEL) -> dict:
    """`up` goes to `level`; the others keep their relative proportions."""
    rest = {k: v for k, v in before.items() if k != up}
    total = sum(rest.values())
    if up not in before or total <= 0:
        raise ValueError(f"cannot stress dimension {up!r}")
    return {k: (level if k == up else before[k] / total * (1.0 - level)) for k in before}


def describe(before: dict, after: dict, step: int, kind: str) -> dict:
    keys = list(before)
    diff = {k: after.get(k, 0.0) - before[k] for k in keys}
    return {
        "kind": kind,
        "change_step": step,
        "before": before,
        "after": after,
        "l1": sum(abs(d) for d in diff.values()),
        "up": [k for k in keys if diff[k] > 1e-6],
        "down": [k for k in keys if diff[k] < -1e-6],
        "largest_up": max(keys, key=lambda k: diff[k]),
        "largest_down": min(keys, key=lambda k: diff[k]),
    }


def told_text(shift: dict) -> str:
    """Direction-only message (probe type M3), kept under the manager's 140-char cut."""
    up = shift["largest_up"].replace("_", " ")
    down = shift["largest_down"].replace("_", " ")
    return f"Priorities changed: {up} now matters much more; {down} matters less."[:140]
