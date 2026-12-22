"""The glass theme's accent is white, so text on an accent fill must use --on-accent, never a fixed white."""
import re
from pathlib import Path

SRC = Path(__file__).resolve().parents[2] / "app" / "src"
WHITE = re.compile(r"(?<![-\w])color:\s*(#fff(?:fff)?|white)\b", re.I)
ACCENT_FILL = re.compile(r"background(?:-color)?:\s*var\(--accent\)")


def test_text_on_accent_is_never_fixed_white():
    bad = []
    for name in ("styles.css", "shell.css"):
        css = re.sub(r"/\*.*?\*/", "", (SRC / name).read_text(encoding="utf-8"), flags=re.S)
        for selector, body in re.findall(r"([^{}]+)\{([^{}]*)\}", css):
            if ACCENT_FILL.search(body) and WHITE.search(body):
                bad.append(f"{name}: {selector.strip()}")
    assert not bad, "Use color: var(--on-accent) on accent fills: " + "; ".join(bad)
