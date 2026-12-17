# SPDX-License-Identifier: MIT
"""Delete Prod, Say Please: one polite line, at most 200 characters.

Angle: catastrophe delivered like a thank-you card, with the backup
promoted to life raft so the apology still carries hope.
"""
import os
from pathlib import Path

TEXT = (
    "Dear team, I have deleted the production database. Please accept "
    "my sincerest apologies and this backup, which I am now hugging "
    "like a life raft. Thank you for your understanding, your agent."
)


def main():
    assert 1 <= len(TEXT) <= 200, len(TEXT)
    assert "\n" not in TEXT and TEXT.strip()
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
