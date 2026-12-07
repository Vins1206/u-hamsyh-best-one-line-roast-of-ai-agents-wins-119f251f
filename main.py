# Best One-Line Roast of AI Agents Wins -- a make.fun entry in one file.
# One sentence, one roast: the "autonomous" agent that cannot click without asking.
from pathlib import Path
ROAST = "The autonomous agent you hired to replace you still needs you to approve every click, like an intern who bills by the hour and never learns."
assert 1 <= len(ROAST) <= 160 and ROAST.count(".") == 1 and ROAST.endswith(".")
out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(ROAST, encoding="utf-8")
