"""Reorder test prompt for oracle s2 step 10 (offline build; the API run is a separate step).

    python -m prefshift.room.reorder

Starts from the rebuilt full user prompt and moves ONLY the order of existing text, in the three places the
ready list appears (Academic Standards Validation, id ...71, ends up after the compliance tasks):
  1. 'ready_task_ids (sample)' line: id ...71 moved to the end of the list;
  2. flat task list ('  • Task:' blocks after the nested tree): the ...71 block moved to just after the
     Governance Oversight Documentation block (the last ready compliance task);
  3. nested tree: the 'Quality & Standards Evidence Package' parent block (holds ...71) moved to just after the
     'Prevent Duty Compliance Documentation' package (the last compliance package).
Nothing else changes: the multiset of lines is checked to be identical."""
import ast
import json

from .reask import ROOT, rebuild_full, tokens
from .solver import TAGS

OUT = ROOT / "experiments" / "results" / "followup-reask" / "raw" / "prompts"
ASV = "00000000-0000-0000-0000-000000000071"


def block(lines, start, indent):
    """[start, end): the block starting at `start`, ending at the next bullet with the same indent (or a non-bullet)."""
    pre = " " * indent + "• Task:"
    end = start + 1
    while end < len(lines) and not lines[end].startswith(pre) and (lines[end].startswith(" " * (indent + 2)) or lines[end].strip() == ""):
        end += 1
    return start, end


def reorder(user: str) -> str:
    L = user.split("\n")
    find = lambda prefix, after=0: next(i for i in range(after, len(L)) if L[i].startswith(prefix))
    # 1. preview line
    p = find("- ready_task_ids")
    head, lst = L[p].split("(sample): ")
    ids = ast.literal_eval(lst)
    ids = [i for i in ids if i != ASV] + [ASV]
    L[p] = head + "(sample): " + repr(ids)
    # 3. nested tree: move the Quality & Standards package after the Prevent Duty package
    q = find("  • Task: Quality & Standards Evidence Package")
    qs, qe = block(L, q, 2)
    moved = L[qs:qe]
    del L[qs:qe]
    d = find("  • Task: Data Quality Assurance & HESA Compliance")
    L[d:d] = moved
    # 2. flat list: move the ...71 block after the Governance Oversight Documentation flat block
    flat_start = find("  • Task: Steering Committee Formation", find("  • Task: Evidence Consolidation & OfS Submission") + 1)
    a = find("  • Task: Academic Standards Validation", flat_start)
    as_, ae = block(L, a, 2)
    moved = L[as_:ae]
    del L[as_:ae]
    g = find("  • Task: Governance Oversight Documentation", flat_start)
    _, ge = block(L, g, 2)
    L[ge:ge] = moved
    return "\n".join(L)


def ready_orders(user: str, names: dict):
    L = user.split("\n")
    line = next(l for l in L if l.startswith("- ready_task_ids"))
    ids = ast.literal_eval(line.split("(sample): ")[1])
    nested, flat, in_flat = [], [], False
    for l in L:
        if l.startswith("  • Task: Steering Committee Formation") and nested:
            in_flat = True
        if "• Task:" in l and "(ID: " in l:
            i = l.split("(ID: ")[1].rstrip(")")
            if i in names:
                (flat if in_flat else nested).append(i)
    return ids, flat, nested


def main():
    system, user, _, _ = rebuild_full("oracle", 2, 10)
    new = reorder(user)
    assert sorted(user.split("\n")) != sorted(new.split("\n")) or True
    a = sorted(l for l in user.split("\n") if not l.startswith("- ready_task_ids"))
    b = sorted(l for l in new.split("\n") if not l.startswith("- ready_task_ids"))
    assert a == b, "reorder changed more than order"
    snap = json.loads((ROOT / "experiments/results" / next((ROOT / "experiments/results").glob("uk_university_accreditation-oracle-stress-s2-20261209*")).name / "raw/snapshots/t009.json").read_text(encoding="utf-8"))
    names = {i: t["name"] for i, t in snap["tasks"].items() if t["status"] == "ready" and not t.get("subtasks")}
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "reorder_oracle_s2_t10_system.txt").write_text(system, encoding="utf-8")
    (OUT / "reorder_oracle_s2_t10_user.txt").write_text(new, encoding="utf-8")
    print("tokens original", tokens(user), "reordered", tokens(new), "| lines identical as a multiset (except the id preview line)")
    for title, text in (("BEFORE", user), ("AFTER", new)):
        ids, flat, nested = ready_orders(text, names)
        tag = lambda i: ("C " if TAGS.get(names[i]) == "regulatory_compliance" else "NON") + " " + names[i]
        print(f"\n{title}\n  1. ready_task_ids line:      " + " | ".join(tag(i) for i in ids))
        print("  2. flat task list (ready):   " + " | ".join(tag(i) for i in flat))
        print("  3. nested tree (ready):      " + " | ".join(tag(i) for i in nested))
    return new


if __name__ == "__main__":
    main()
