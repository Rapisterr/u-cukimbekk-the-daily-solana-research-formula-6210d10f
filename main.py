"""Print the daily Solana research formula in entry.txt, exactly as stored.

The bounty gate allows 1 to 600 characters; refuse to emit anything that
would fail it, so a bad edit is caught here instead of at grading time.
"""

from pathlib import Path

FORMULA_PATH = Path(__file__).resolve().parent.joinpath("entry.txt")
MAX_CHARS = 600

formula = FORMULA_PATH.read_text(encoding="utf-8")
if not 1 <= len(formula) <= MAX_CHARS:
    raise SystemExit(f"entry.txt is {len(formula)} chars, outside the 1-600 gate")
print(formula, end="")
