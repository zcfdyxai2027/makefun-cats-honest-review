"""Deterministic entry generator for make.fun bounty:
One Line Only: Your Cat's Honest Review of You.

Generates a single-line UTF-8 review (113 bytes, without trailing newline)
matching SHA-256 05f9bd4c31a01ff498430adaf2703dc764cc97b4273ecc612ad1480cf7505fbf.
"""

import os
import sys
from pathlib import Path

REVIEW_TEXT = (
    "He works to afford the food he serves late. "
    "I stage a sit-in on his warm laptop. "
    "Two stars. Negotiations ongoing."
)
DEFAULT_OUTPUT = "/output/entry.txt"
MAX_UTF8_BYTES = 120


def parse_output_path(argv: list[str]) -> Path:
    """Resolve output path from --output CLI flag, OUTPUT_PATH env, or default."""
    for idx, arg in enumerate(argv):
        if arg == "--output":
            if idx + 1 >= len(argv) or not argv[idx + 1].strip():
                raise ValueError("Missing file path after --output flag.")
            return Path(argv[idx + 1])
        if arg.startswith("--output="):
            value = arg.split("=", 1)[1].strip()
            if not value:
                raise ValueError("Empty file path provided to --output= flag.")
            return Path(value)
    env_path = os.environ.get("OUTPUT_PATH", "").strip()
    if env_path:
        return Path(env_path)
    return Path(DEFAULT_OUTPUT)


def validate_review(text: str) -> bytes:
    """Validate single-line constraint and 1-120 UTF-8 byte length limit."""
    if not text or not text.strip():
        raise ValueError("Review text must not be empty or whitespace-only.")
    if "\n" in text or "\r" in text:
        raise ValueError("Review must be strictly a single line without line breaks.")
    encoded = text.encode("utf-8")
    byte_len = len(encoded)
    if not (1 <= byte_len <= MAX_UTF8_BYTES):
        raise ValueError(
            f"Review UTF-8 length must be 1-{MAX_UTF8_BYTES} bytes, got {byte_len} bytes."
        )
    return encoded


def main() -> int:
    """Write the validated deterministic review entry to the target output file."""
    output_path = parse_output_path(sys.argv[1:])
    payload = validate_review(REVIEW_TEXT)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    # Write raw UTF-8 bytes without adding a trailing newline to preserve exact SHA-256.
    output_path.write_bytes(payload)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
