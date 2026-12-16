"""Reproduce gate 1 (headroom) for UK with the reviewed tags.

    python -m prefshift.room.gate1 [N]        (PYTHONPATH=<repo>/src, MA-Gym venv)

Prints random, best (exact search) and the extra up-weighted tasks finished in the 5 steps after
a shift at steps 4, 8, 12 of 16. Reference values from notes/prefshift-feasibility.md with 2000
seeds: +1.56 / +1.59 / +1.46."""

import sys

from .replay import best, load, play
from .solver import TAGS, up_set


def headroom(n_seeds: int = 2000, steps=(4, 8, 12)):
    g = load("uk_university_accreditation")
    up = up_set(g["names"], TAGS, "regulatory_compliance")
    rows = []
    for c in steps:
        cache, r_t, b_t = {}, 0, 0
        for s in range(n_seeds):
            r, st = play(g, up, c, "random", s)
            if st not in cache:
                cache[st] = best(g, up, c, st)
            r_t += r
            b_t += cache[st]
        rows.append((c, r_t / n_seeds, b_t / n_seeds, (b_t - r_t) / n_seeds))
    return len(up), rows


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 2000
    n_up, rows = headroom(n)
    print("up-weighted tasks:", n_up)
    for c, r, b, gain in rows:
        print(f"c={c:>2} random {r:.2f} best {b:.2f} gain {gain:+.2f}")
