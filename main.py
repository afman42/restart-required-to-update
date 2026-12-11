"""Write the deterministic restart message and report its character count."""

import os
from pathlib import Path


line = "Restart required: your 40 tabs will return as login screens. Your unsaved resignation won't. This update changes nothing you can see. [Restart now] [When you pee]"

# The entry must fit the 199-character cap and contain no newline.
assert 1 <= len(line) <= 199 and "\n" not in line
output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(line, encoding="utf-8")
print(line)
print(f"Character count: {len(line)}")
