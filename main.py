#!/usr/bin/env python3
"""One Packet, One Genius Upgrade — make.fun entry.

Writes one vivid sentence (<=180 chars) naming the single best real-world
upgrade that turns a packet of instant noodles into a restaurant-grade bowl.

Deterministic: no network, no wall clock, no randomness. The output path is
resolved from MAKEFUN_OUTPUT_DIR (or /output); repo files are resolved from
this file's own directory, never from the process working directory.
"""

import os
from pathlib import Path

# SPDX-License-Identifier: MIT

LINE = (
    "Mira melts 40 g of butter and 12 g of white miso into her 85 g Indomie "
    "at 2am, and the broth turns into a glossy 90-second tonkotsu that "
    "tastes like a Tokyo alley at midnight."
)


def repo_root() -> Path:
    """Directory holding this entrypoint (never os.getcwd())."""
    return Path(__file__).resolve().parent


def output_dir() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 180, f"line is {len(text)} chars, must be 1-180"
    assert text.count(".") == 1, "entry must be a single sentence"
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(text + "\n", encoding="utf-8")
    # Never chmod the output directory itself (EPERM as uid 65534 in the
    # grader sandbox); only the file this program created.
    os.chmod(target, 0o644)
    # Verify what landed on disk is exactly the line (gate: 1-180 chars).
    assert target.read_text(encoding="utf-8").strip() == text


if __name__ == "__main__":
    main()
