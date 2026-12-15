"""Synthetic check: an up-tagged task at the end of a chain of L prerequisites, with 3 irrelevant ready tasks.

    python -m prefshift.room.chain
"""
import random

from .solver import Graph, Room

# one up task u at the end of a chain of L prerequisites; the first is ready now; 3 other ready tasks are irrelevant
def case(L, W, distractors=3):
    names = [f"b{i}" for i in range(L)] + ["up"] + [f"x{i}" for i in range(distractors)]
    deps = [set() if i == 0 else {i - 1} for i in range(L)] + [{L - 1}] + [set() for _ in range(distractors)]
    g = Graph(names, deps); up = {L}
    room = Room(g, up, 0, W, 1)
    done, running = frozenset(), frozenset()
    rd = room.ready(0, done, running)
    v, mq, opt = room.random_regret(0, done, running, rd)
    # probability that random play (uniform among ready each step) still gets the up task assigned in window
    hit = 0
    for s in range(4000):
        r = random.Random(s); d, run, got = frozenset(), frozenset(), 0
        for t in range(W):
            rr = room.ready(t, d, run); pick = r.choice(rr) if rr else None
            got += pick == L; d, run = d | run, frozenset([pick] if pick is not None else [])
        hit += got
    return v, mq, hit / 4000
def main():
    print("hops  W | best | random one-step value | regret | P(random reaches up task in window)")
    for W in (5, 8):
        for L in (1, 2, 3, 4):
            v, mq, hit = case(L, W); print(f"{L:>4} {W:>2} | {v} | {mq:.2f} | {v-mq:.2f} | {hit:.2f}")



if __name__ == "__main__":
    main()
