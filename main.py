"""Best One-Line Roast of AI Agents Wins -- make.fun entry.

Writes a single-sentence roast of overhyped AI agents to
/output/entry.txt. Python standard library only; deterministic --
the same one line on every run.
"""

from pathlib import Path

LINE = (
    "Your autonomous agent still needs you to approve every click, "
    "which makes it less an employee and more a very expensive intern "
    "with a browser tab open."
)


def main() -> None:
    # The gate allows 1-160 characters and the judge wants exactly one
    # sentence, so guard both here: a single trailing full stop, no
    # second sentence hiding in the line.
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars, gate is 1-160"
    assert LINE.count(".") == 1 and LINE.endswith("."), "must be one sentence"
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
