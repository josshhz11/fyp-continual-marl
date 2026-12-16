"""Tests of the exact solver and state typing on tiny hand-made graphs, plus the gate-1 reproduction.
Needs the MA-Gym venv (the scenarios are loaded for the reproduction test).

    PYTHONPATH=src external/manager_agent_gym/.venv/Scripts/python.exe tests/test_room.py"""

from prefshift.room.chain import case
from prefshift.room.gate1 import headroom
from prefshift.room.solver import Graph, Room


def test_state_types_on_a_small_graph():
    # a -> b -> up ; x, y independent ; z needs x
    g = Graph(["a", "b", "up", "x", "y", "z"], [set(), {0}, {1}, set(), set(), {3}])
    room = Room(g, {2}, 0, 5)
    e = frozenset()
    assert room.kind([], [], []) == "E"
    assert room.kind([0], *room.levers(e, e, [0])[:2]) == "A"
    ready = [0, 3, 4]                       # a (blocker of up), x, y
    up_r, blk, hops = room.levers(e, e, ready)
    assert (up_r, blk, hops) == ([], [0], 2) and room.kind(ready, up_r, blk) == "C"
    d = frozenset({0, 1})                   # a and b done: up is ready
    ready = [2, 3, 4]
    up_r, blk, _ = room.levers(d, e, ready)
    assert room.kind(ready, up_r, blk) == "B"
    r2 = Room(g, {5}, 0, 5)                 # z needs x
    assert r2.kind([0, 3, 4], *r2.levers(e, e, [0, 3, 4])[:2]) == "C"
    r3 = Room(g, {2}, 0, 5)
    assert r3.kind([3, 4], *r3.levers(e, e, [3, 4])[:2]) == "D"   # a not ready: nothing helps


def test_exact_value_and_regret_on_a_chain():
    # each hop costs two steps (assign, then complete next step), so W=5 allows 2 hops, W=8 allows 3
    assert [case(L, 5)[0] for L in (1, 2, 3)] == [1, 1, 0]
    assert [case(L, 8)[0] for L in (2, 3, 4)] == [1, 1, 0]
    v, mq, hit = case(2, 5)
    assert abs((v - mq) - 0.75) < 1e-9      # a random first pick among 4 ready tasks is right 1 time in 4


def test_k_per_step_changes_the_value():
    g = Graph(["u1", "u2", "u3"], [set(), set(), set()])
    assert Room(g, {0, 1, 2}, 0, 2, k=1).value(0, frozenset(), frozenset()) == 2
    assert Room(g, {0, 1, 2}, 0, 2, k=2).value(0, frozenset(), frozenset()) == 3
    assert Room(g, {0, 1, 2}, 0, 2, k=3).value(0, frozenset(), frozenset()) == 3


def test_gate1_reproduces():
    n_up, rows = headroom(300)
    assert n_up == 11
    gains = {c: g for c, _, _, g in rows}
    for c, ref in ((4, 1.56), (8, 1.59), (12, 1.46)):    # notes/prefshift-feasibility.md, 2000 seeds
        assert abs(gains[c] - ref) < 0.15, (c, gains[c])


if __name__ == "__main__":
    for name, fn in sorted(globals().items()):
        if name.startswith("test_"):
            fn()
            print("ok", name)
