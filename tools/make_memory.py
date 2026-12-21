"""Build agent memory files (brief + own journal) to respawn a subagent whose context is full.

Usage: python tools/make_memory.py RUN_DIR
Output: RUN_DIR/memory/<id>.md, with the initial brief, the current situation, technical notes, and all of that
agent's journal entries.
"""
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from engine import params as P  # noqa: E402

TECH = """Technical notes the organizer has explained before:
- Buying property: `down_payment_percent` (1 for FLPP); a mortgage (KPR) is taken automatically for the rest of the price; `occupy: true` means you move into that property right away.
- `sell`: a number ≤100 means percent of holdings, >100 means a rupiah amount. `sell_house` uses the property number (Property #1 → 1).
- `seek_partner` only means looking for a new partner if you do not have one yet.
- The "Met a partner" note records your partner's situation when you met; their current situation is in the "Family" line."""


def main(run):
    run = os.path.abspath(run)
    with open(os.path.join(run, "state.json"), encoding="utf-8") as fh:
        st = json.load(fh)
    with open(os.path.join(os.path.dirname(__file__), "..", "AGENT_BRIEF.md"), encoding="utf-8") as fh:
        brief = fh.read().split("\n---\n", 1)[1].strip()
    year = P.START_YEAR + st["turn"]
    os.makedirs(os.path.join(run, "memory"), exist_ok=True)
    for pid, name, major in P.PEOPLE:
        p = st["people"][pid]
        age = p["age"]
        b = (brief.replace("{NAME}", name).replace("{GENDER}", P.GENDER_LABEL[P.GENDER[pid]]).replace("{ID}", pid)
             .replace("{MAJOR}", P.MAJOR_LABEL[major]).replace("{RUN}", run))
        L = [b, "", "---", "", f"## You now (August {year})",
             f"Time has passed. The first paragraph above describes the start of your life (age 18, year "
             f"{P.START_YEAR}). You are now {age} and have lived {st['turn']} years in this simulation. "
             "Below is **your memory**: the journal you wrote yourself every year. Read it as your memories, "
             "then continue your life consistently (personality, relationships, promises, and the lessons you have learned).",
             "", TECH, "", f"## Your memory (journal {P.START_YEAR}–{year - 1})", ""]
        for j in p.get("journal", []):
            L.append(f"**{j['year']} (age {j['age']}):** {j['text'].strip()}")
            L.append("")
        with open(os.path.join(run, "memory", f"{pid}.md"), "w", encoding="utf-8") as fh:
            fh.write("\n".join(L))
    print(f"Memory for August {year} written to {os.path.join(run, 'memory')}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "runs/run1")
