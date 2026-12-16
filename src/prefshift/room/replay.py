"""Pure dependency-graph replay of the headroom simulation. No engine, agents or LLM.
Step t: (1) manager picks one task from what is ready, (2) running tasks complete,
(3) assigned tasks whose dependencies are all complete start. Same order as engine.py."""
import logging
import random

from .. import magym  # noqa: F401  (puts MA-Gym on sys.path)

logging.disable(logging.CRITICAL)
from examples.scenarios import SCENARIOS  # noqa: E402


def load(name):
    wf = SCENARIOS[name].create_workflow()
    leaf = {}
    def atoms(t):
        if t.subtasks: [atoms(s) for s in t.subtasks]
        else: leaf[t.id] = t
    for t in wf.tasks.values(): atoms(t)
    ids = list(leaf)
    def leaves(x):
        t = wf.find_task_by_id(x)
        if t is None: return []
        return [t.id] if not t.subtasks else [y for s in t.subtasks for y in leaves(s.id)]
    deps = {i: set() for i in ids}
    def walk(t, inh):
        d = inh | set(t.dependency_task_ids)
        if t.subtasks:
            for s in t.subtasks: walk(s, d)
        else:
            for x in d: deps[t.id] |= set(leaves(x))
    for t in list(wf.tasks.values()):
        if not getattr(t, "parent_task_id", None): walk(t, set())
    idx = {u: n for n, u in enumerate(ids)}
    return dict(names=[leaf[i].name for i in ids], desc=[leaf[i].description for i in ids],
                deps=[frozenset(idx[d] for d in deps[i] if d in idx and d != i) for i in ids])


def blockers(g, up):
    anc, stack = set(), list(up)
    while stack:
        for p in g["deps"][stack.pop()]:
            if p not in anc: anc.add(p); stack.append(p)
    return anc


def play(g, up, c, policy, seed, W=5, waste=0.0, trace=False):
    """policy 'random' | 'greedy' (up first, then blockers, from step c). Returns
    up-tagged completions in steps c+1..c+W, and optionally a per-step trace."""
    rng, wrng = random.Random(seed), random.Random(10_000 + seed)
    n = len(g["deps"]); anc = blockers(g, up)
    done, running, queued, gain, log, state_at_c = set(), set(), set(), 0, [], None
    for t in range(c + W + 1):
        ready = [i for i in range(n) if i not in done | running | queued and g["deps"][i] <= done]
        rng.shuffle(ready)
        if t == c: state_at_c = (frozenset(done), frozenset(running), frozenset(queued))
        if policy == "greedy" and t >= c: ready.sort(key=lambda i: (i not in up, i not in anc))
        pick = ready[0] if ready and not (waste and wrng.random() < waste) else None
        if pick is not None: queued.add(pick)
        completed = set(running); done |= completed; running = set()
        start = {i for i in queued if g["deps"][i] <= done}
        queued -= start; running = start
        if c < t <= c + W: gain += len(completed & up)
        if trace and t >= c: log.append(dict(t=t, ready=sorted(ready), pick=pick, completed=sorted(completed)))
    return (gain, state_at_c, log) if trace else (gain, state_at_c)


def best(g, up, c, state, W=5, pre=False):
    """Exact maximum of up completions in the window from the state at step c
    (branch and bound). pre=True also allows assigning not-yet-ready tasks."""
    useful = up | blockers(g, up)
    top = [0]
    seen = set()
    def go(k, done, running, queued, got):
        if k > W:                       # steps c..c+W simulated; completions at step c excluded
            top[0] = max(top[0], got); return
        bound = got + len((up - done) )
        bound = min(bound, got + len(up & (running | queued)) + max(0, W - k))
        if bound <= top[0]: return
        key = (k, done, running, queued)
        if key in seen: return
        seen.add(key)
        free = useful - done - running - queued
        options = [i for i in free if pre or g["deps"][i] <= done] or [None]
        options.sort(key=lambda i: (i not in up) if i is not None else 1)
        for pick in options:
            q = queued | {pick} if pick is not None else queued
            d = done | running
            start = frozenset(i for i in q if g["deps"][i] <= d)
            go(k + 1, d, start, frozenset(q - start), got + (len(running & up) if k >= 1 else 0))
    go(0, *state, 0)
    return top[0]
