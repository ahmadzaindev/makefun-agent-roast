"""Best One-Line Roast of AI Agents Wins.

One sentence, at most 160 characters, aimed at the hype itself.
Candidates are scored on the brief's weights: the roast must hit
overhyped AI agents, land its punch on a first read through one sharp
turn, find a fresh angle instead of the stock hallucination, apology
or job-stealing bits, waste no words, and stay playful about the hype
without naming any real person or company.
"""

import os

GATE_MIN, GATE_MAX = 1, 160

CANDIDATES = [
    "An AI agent is just autocomplete that got promoted to middle "
    "management and now schedules meetings to review its own output.",
    "We replaced one employee with an agent, then hired two humans "
    "to supervise it and one more to explain its invoices.",
    "AI agents are sold as autonomous employees, then need a "
    "manager, a babysitter, and a credit card to order lunch.",
    "Calling it an agent is generous: it is an intern with a "
    "subscription fee and the confidence of a CEO.",
    "The agent revolution arrived: software that needs instructions, "
    "supervision, and a second software to check the first.",
    "An agent is a to-do list that talks back, bills monthly, and "
    "calls every errand a workflow.",
    "Autonomous, they said; my agent still asks permission to open "
    "the file it just created.",
    "The future of work is an agent doing the task, three agents "
    "reviewing it, and me paying for all four.",
    "My agent is fully autonomous right up to the moment it needs "
    "a password, a budget, and a human to blame.",
    "We bought an agent to save time; now my calendar has a "
    "recurring meeting called 'agent check-in'.",
]

# Hype itself is the target: autonomy, revolution, promotion, the pitch.
HYPE = ("autonomous", "revolution", "promoted", "sold as", "future of work",
        "employee", "agent")
# Fresh angles: management, supervision, billing, the intern reality.
FRESH = ("middle management", "supervise", "invoice", "intern",
         "subscription", "babysitter", "meetings", "review its own",
         "bills monthly",
         "workflow", "permission")
# Punch endings: the turn lands on the final words.
PUNCH = ("its own output.", "its invoices.", "order lunch.", "a ceo.",
         "check the first.", "a workflow.", "just created.", "all four.",
         "to blame.", "'agent check-in'.")
# Stock bits the brief explicitly tells entrants to sidestep.
STOCK = ("hallucinat", "apolog", "steal", "stealing jobs", "take our jobs",
         "as an ai", "chatbot")


def score(text):
    low = text.lower()
    points = 0
    points += 3 * sum(w in low for w in HYPE)     # roast of the hype
    points += 5 * sum(w in low for w in FRESH)    # a fresh observation
    if text.endswith(PUNCH):
        points += 7                               # punch on first read
    if ":" in text or "then " in low or "just " in low:
        points += 3                               # one sharp turn
    points -= 8 * sum(w in low for w in STOCK)    # reheated bits
    enders = sum(text.count(c) for c in ".!?")
    if enders > 1:
        points -= 20                              # a single sentence
    if "\n" in text:
        points -= 50
    if len(text) > GATE_MAX:
        points -= 100                             # hard gate
    points -= abs(len(text) - 115) // 20          # every word earns its place
    return points


def main():
    best = max(CANDIDATES, key=score)
    assert GATE_MIN <= len(best) <= GATE_MAX, f"gate: {len(best)} chars"
    assert best.strip(), "gate: blank"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(best + "\n")
    except OSError:
        path = "entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(best + "\n")
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    print(best)


if __name__ == "__main__":
    main()
