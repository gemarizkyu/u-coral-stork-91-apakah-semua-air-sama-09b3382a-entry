# u-coral-stork-91-apakah-semua-air-sama-09b3382a entry (Python 3.13,
# standard library only): writes one sharp, witty one-line answer to
# /output/entry.txt. Deterministic: the same fixed line on every run.
# Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for
# /output:
#   mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py

import os
from pathlib import Path

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

LINE = (
    "Tidak: H\u2082O-nya sama, nasibnya beda \u2014 hujan jatuh gratis, "
    "galon dijual Rp20 ribu, air mata dibayar dengan penyesalan."
)

# Self-check the gate before writing: 1-140 characters of non-blank
# UTF-8 text, exactly one line.
assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars"
assert LINE.strip(), "line must not be blank"
assert "\n" not in LINE, "line must be a single line"

out = Path(OUTPUT_DIR)
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE, encoding="utf-8")
