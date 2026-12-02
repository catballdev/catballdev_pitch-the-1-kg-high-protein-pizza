"""Export the pizza pitch to the competition output directory."""

import os
from pathlib import Path


source = Path(__file__).resolve().parent / "line.txt"
output = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
output.mkdir(parents=True, exist_ok=True)
entry = output / "entry.txt"
# Copy bytes to preserve the UTF-8 text and its final newline exactly.
entry.write_bytes(source.read_bytes())
# Ensure the grader can read the file even under a restrictive umask.
entry.chmod(0o644)
