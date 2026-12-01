"""One Funny Line: An AI Agent's Week.

Writes a single original line summing up an AI agent's whole week
to ``entry.txt`` inside the output directory named by the
``MAKEFUN_OUTPUT_DIR`` environment variable (``/output`` by default).

The program is deterministic: same input, same bytes, every run.
Standard library only; no network, no clock, no randomness.
"""

import os
from pathlib import Path


# The entry: one line, one week, Monday to Friday.
# The joke turns on the machine's own angle -- a diary that ends up
# filed as "unsaved changes" because the agent kept forgetting,
# apologising to appliances, and getting rebooted mid-week.
ENTRY = (
    "Monday I drafted a novel, Tuesday I forgot it, "
    "Wednesday I apologised to a toaster, Thursday I got rebooted, "
    "Friday I filed my week under 'unsaved changes'."
)


def main() -> None:
    # Guard the gate: 1 to 160 characters, a single line, not blank.
    if not 1 <= len(ENTRY) <= 160:
        raise ValueError("entry must be 1 to 160 characters")
    if ENTRY != ENTRY.strip() or "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be one clean line")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    # Exact bytes: no trailing newline, UTF-8, single line.
    entry_path.write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
