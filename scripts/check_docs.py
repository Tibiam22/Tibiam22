"""Check relative Markdown file links and parse SVG XML; no network access."""
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]


def main():
    errors = []
    for path in sorted(ROOT.rglob("*.md")):
        if ".git" in path.parts:
            continue
        text = path.read_text(encoding="utf-8")
        # Ignore fenced examples; validate actual Markdown and HTML links.
        text = re.sub(r"```.*?```", "", text, flags=re.S)
        links = re.findall(r"\]\(([^)\s]+)\)", text) + re.findall(r'(?:src|href)="([^"]+)"', text)
        for link in links:
            parsed = urlsplit(link)
            if parsed.scheme or parsed.netloc or not parsed.path:
                continue
            candidate = (path.parent / unquote(parsed.path)).resolve()
            if not candidate.is_relative_to(ROOT) or not candidate.exists():
                errors.append(f"{path.relative_to(ROOT)}: broken local link {link}")
    for path in ROOT.rglob("*.svg"):
        if ".git" not in path.parts:
            try:
                ET.parse(path)
            except ET.ParseError as exc:
                errors.append(f"{path.relative_to(ROOT)}: invalid SVG: {exc}")
    if errors:
        raise SystemExit("\n".join(errors))
    print("Local documentation links and SVGs passed.")


if __name__ == "__main__":
    main()
