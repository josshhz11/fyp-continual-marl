"""Decision-state analysis on the pure task graph (no engine, no LLM, no API).
Model (matches the pinned engine, see engine.py:415-428, 611-640, 735-760 and manager_actions.py:158-185):
 - at decision step t the manager may assign tasks that are READY (all deps complete);
 - an assigned task starts at once and completes during step t+1; its dependents are ready at t+2;
 - objective: up-tagged tasks ASSIGNED at decisions c .. c+W-1 (= up tasks completed in steps c+1 .. c+W, as in gate 1).
Exact optimum by memoised search. Random play = uniform among ready tasks, k per step, no wasted steps."""
import collections
import functools
import itertools
import json
import random
from pathlib import Path

from .replay import load

TAG_DIR = Path(__file__).resolve().parents[1] / "tags"


def load_tags(workflow: str) -> dict:
    return json.loads((TAG_DIR / f"{workflow}.json").read_text(encoding="utf-8"))["tasks"]


TAGS = load_tags("uk_university_accreditation")


class Graph:
    def __init__(self, names, deps):
        self.names, self.deps, self.n = names, [frozenset(d) for d in deps], len(names)
        self.kids = [[j for j in range(self.n) if i in self.deps[j]] for i in range(self.n)]
        # ancestors (transitive prerequisites)
        self.anc = []
        for i in range(self.n):
            seen, stack = set(), list(self.deps[i])
            while stack:
                p = stack.pop()
                if p not in seen:
                    seen.add(p); stack.extend(self.deps[p])
            self.anc.append(frozenset(seen))
        # hops[r][u] = shortest path length r -> u along dependency edges (r prerequisite of u)
        self.hops = []
        for r in range(self.n):
            d, frontier, h = {r: 0}, [r], 0
            while frontier:
                h += 1; nxt = []
                for x in frontier:
                    for y in self.kids[x]:
                        if y not in d: d[y] = h; nxt.append(y)
                frontier = nxt
            self.hops.append(d)


class Room:
    def __init__(self, g, up, c, W, k=1):
        self.g, self.up, self.c, self.W, self.k = g, frozenset(up), c, W, k
        self.end = c + W
        self.useful = self.up | frozenset(a for u in self.up for a in g.anc[u])
        self.V = functools.lru_cache(maxsize=None)(self._V)

    def ready(self, t, done, running, universe=None):
        g = self.g
        pool = range(g.n) if universe is None else universe
        return [i for i in pool if i not in done and i not in running and g.deps[i] <= done]

    def _V(self, t, done, running):
        """Best number of up tasks assigned at decisions t..end-1. done/running restricted to useful tasks."""
        if t >= self.end: return 0
        done2 = done | running
        rd = self.ready(t, done, running, self.useful)
        best = 0
        for m in range(0, min(self.k, len(rd)) + 1):
            for sub in itertools.combinations(rd, m):
                val = sum(1 for i in sub if i in self.up) + self.V(t + 1, done2, frozenset(sub))
                if val > best: best = val
        return best

    def q(self, t, done, running, subset):
        sub = frozenset(subset) & self.useful
        return sum(1 for i in sub if i in self.up) + self.V(t + 1, (done | running) & self.useful, sub)

    def value(self, t, done, running):
        return self.V(t, done & self.useful, running & self.useful)

    # ---- state typing ----
    def levers(self, done, running, ready_all):
        """(up-ready list, blocker-ready list, hops to nearest undone up task from a ready blocker)"""
        g = self.g
        up_undone = [u for u in self.up if u not in done and u not in running]
        up_ready = [r for r in ready_all if r in self.up]
        blk = [r for r in ready_all if r not in self.up and any(r in g.anc[u] for u in up_undone)]
        hops = None
        if blk:
            hops = min(g.hops[r][u] for r in blk for u in up_undone if u in g.hops[r])
        return up_ready, blk, hops

    @staticmethod
    def kind(ready_all, up_ready, blk):
        if not ready_all: return "E"
        if len(ready_all) == 1: return "A"
        if up_ready: return "B"
        if blk: return "C"
        return "D"

    def random_regret(self, t, done, running, ready_all):
        """V* and expected value of a uniformly random choice of min(k, n) ready tasks (exact)."""
        vstar = self.value(t, done, running)
        m = min(self.k, len(ready_all))
        subs = list(itertools.combinations(ready_all, m)) if m else [()]
        qs = [self.q(t, done, running, s) for s in subs]
        return vstar, sum(qs) / len(qs), sum(1 for x in qs if x == vstar) / len(qs)


def simulate(room, seed):
    """Random play from step 0; yields decision states at t = c .. c+W-1 and random's total up assigned in window."""
    g, k = room.g, room.k
    rng = random.Random(seed)
    done, running, states, got = frozenset(), frozenset(), [], 0
    for t in range(room.end):
        rd = room.ready(t, done, running)
        if t >= room.c:
            states.append((t, done, running, tuple(rd)))
        pick = rng.sample(rd, min(k, len(rd))) if rd else []
        if t >= room.c: got += sum(1 for i in pick if i in room.up)
        done, running = done | running, frozenset(pick)
    return states, got


def analyse(g, up, c, W, k=1, N=2000):
    room = Room(g, up, c, W, k)
    types = collections.defaultdict(lambda: dict(n=0, reg=0.0, pos=0, opt=0.0))
    bins = collections.defaultdict(lambda: dict(n=0, reg=0.0, pos=0))
    room_sum = rnd_sum = best_sum = 0.0
    total = 0
    for s in range(N):
        states, got = simulate(room, s)
        t0, d0, r0, _ = states[0]
        best = room.value(t0, d0, r0)
        best_sum += best; rnd_sum += got
        for (t, done, running, rd) in states:
            up_ready, blk, hops = room.levers(done, running, rd)
            ty = room.kind(rd, up_ready, blk)
            if ty in ("A", "E"): reg, opt = 0.0, 1.0
            else:
                vstar, mean_q, opt = room.random_regret(t, done, running, rd); reg = vstar - mean_q
            e = types[ty]; e["n"] += 1; e["reg"] += reg; e["pos"] += reg > 1e-9; e["opt"] += opt
            total += 1
            if ty == "C":
                b = "1" if hops == 1 else "2" if hops == 2 else "3+"
                x = bins[b]; x["n"] += 1; x["reg"] += reg; x["pos"] += reg > 1e-9
    out = dict(random=rnd_sum / N, best=best_sum / N, room=(best_sum - rnd_sum) / N, total=total,
               types={ty: dict(share=v["n"] / total, regret=v["reg"] / v["n"], pos=v["pos"] / v["n"], opt=v["opt"] / v["n"], n=v["n"]) for ty, v in types.items()},
               bins={b: dict(share_of_all=v["n"] / total, regret=v["reg"] / v["n"], pos=v["pos"] / v["n"], n=v["n"]) for b, v in bins.items()},
               cstates=types["C"]["n"])
    return out


def up_set(names, tags, dimension):
    return {i for i, n in enumerate(names) if tags.get(n) == dimension}


def cases():
    """The four cases used in the follow-up analysis. IPO tags are a DRAFT until reviewed."""
    uk = load("uk_university_accreditation")
    ukg = Graph(uk["names"], uk["deps"])
    ipo = load("ipo_readiness_program")
    ipog = Graph(ipo["names"], ipo["deps"])
    ipo_tags = load_tags("ipo_readiness_program")
    return {
        "UK (reviewed tags), c=8": (ukg, up_set(uk["names"], TAGS, "regulatory_compliance"), 8),
        "IPO governance (draft tags), c=5": (ipog, up_set(ipo["names"], ipo_tags, "governance"), 5),
        "IPO financial (draft tags), c=5": (ipog, up_set(ipo["names"], ipo_tags, "financial_readiness"), 5),
        "IPO legal_regulatory (draft tags), c=5": (ipog, up_set(ipo["names"], ipo_tags, "legal_regulatory"), 5),
    }
