"""Funniest Error Message for Real Life Wins — entry 3.

Writes one single-sentence error message to entry.txt inside the
output directory named by MAKEFUN_OUTPUT_DIR (falling back to
/output when the variable is unset).
"""

import os

ENTRY = (
    "ERROR 0xBEEF: FridgeDoorOpen 9:41 — no decision made; "
    "subject still standing in the cold light, hoping dinner appears."
)


def main() -> None:
    # Gate check, mirrored locally: UTF-8 text of 1-180 characters,
    # a single sentence of at most 25 words.
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    assert len(ENTRY.split()) <= 25, len(ENTRY.split())
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
