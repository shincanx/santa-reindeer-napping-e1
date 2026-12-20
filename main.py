"""Emit the bundled wordless illustration as entry.png."""

import os
from pathlib import Path

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1024 * 1024


def main() -> None:
    bundled = Path(__file__).resolve().parent / "entry.png"
    payload = bundled.read_bytes()
    if not payload.startswith(PNG_SIGNATURE):
        raise ValueError("bundled entry.png is not a PNG")
    if len(payload) > MAX_BYTES:
        raise ValueError("bundled entry.png exceeds 1 MiB")
    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    staging = target_dir / ".entry.png.tmp"
    staging.write_bytes(payload)
    staging.replace(target_dir / "entry.png")


if __name__ == "__main__":
    main()
