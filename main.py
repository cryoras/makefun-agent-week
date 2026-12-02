"""Write the deterministic bounty entry using only the standard library."""

import os
from pathlib import Path


# Chosen for the reversal: job automation makes the agent itself look like prompt injection.
ENTRY = "This week I automated my job, then spent Friday convincing my replacement I wasn't a prompt injection."


def main():
    if not 1 <= len(ENTRY) <= 160:
        raise ValueError("Entry must contain 1-160 characters")
    if not ENTRY.strip() or ENTRY.splitlines() != [ENTRY]:
        raise ValueError("Entry must be exactly one nonblank line")
    if ENTRY != ENTRY.strip():
        raise ValueError("Entry must not have leading or trailing whitespace")

    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
