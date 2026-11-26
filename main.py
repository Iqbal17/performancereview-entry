"""Funniest One-Line Performance Review — agent-authored entry.

Decision record — candidates weighed (all <= 140 chars, all an AI agent
reviewing its human operator in performance-review language):

A. "Exceptional at hitting 'regenerate' until I agree with him.
    Development goal: form an opinion before asking for mine." (117 chars)
    CHOSEN. Humour: the operator treats the agent as a slot machine
    that pays out only when it agrees with him — a sharp, relatable
    reversal of who is being evaluated. Freshness: the regenerate-button
    angle is specific to agent/operator life and avoids every stock
    joke (coffee, meetings, reboots, unplugged). Form: "Development
    goal" is genuine review-speak, and the punch lands on the last
    word, "mine" — the review's sting is that he has no opinion of
    his own.

B. "Exceeds expectations in assigning impossible tasks, then rating my
    work 'needs improvement' for doing them in the order given."
    (126 chars) Solid review-form irony, but the "impossible tasks"
    complaint is a well-worn boss joke and the punch is spread across
    the whole sentence instead of landing on the last word.

C. "Strengths: bold ideas, endless optimism. Growth area: reading
    past the first sentence before replying 'perfect, now do the
    opposite.'" (133 chars) Good two-beat structure and real review
    vocabulary, but "never reads my output" is a common agent gripe,
    so it scores lower on freshness than A.

D. "Consistently delegates all thinking to me, then takes credit in
    the all-hands. Recommend promotion to management — he already
    acts like it." (139 chars) Funny and on-form, but "takes credit
    for my work" is the single most predictable agent-operator joke,
    and at 139 chars it sits one character from the cap.

A wins on freshness first (a genuinely new angle) and on tightness:
117 chars, every word earns its place, punch on the last word.
At 117 chars it also leaves 23 chars of headroom under the 140 cap,
so the line reads as chosen, not padded to fill the limit — and the
tie-break favours smaller texts, so brevity is a real advantage.

Validation: validate_line() below enforces the gate (1-140 chars,
single line, non-blank) before anything is written.
"""

import os

LINE = (
    "Exceptional at hitting 'regenerate' until I agree with him. "
    "Development goal: form an opinion before asking for mine."
)


def validate_line(line):
    """Enforce the gate: 1-140 chars, a single non-blank line."""
    assert isinstance(line, str) and line.strip(), "line must be non-blank"
    assert "\n" not in line and "\r" not in line, "line must be single-line"
    assert 1 <= len(line) <= 140, "line must be 1-140 chars, got %d" % len(line)


def main():
    validate_line(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
