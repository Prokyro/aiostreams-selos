"""Check that every badge image is stored in this repository."""

import json
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
PREFIX = "https://raw.githubusercontent.com/Prokyro/aiostreams-selos/main/"


def problem(image):
    if not image.startswith(PREFIX):
        return "outside this repository"
    relative = unquote(urlsplit(image).path.split("/main/", 1)[1])
    if not (ROOT / relative).is_file():
        return "file not found"
    return None


def main():
    badges = json.loads((ROOT / "badges.json").read_text(encoding="utf-8"))["badges"]
    images = [(badge["label"], badge["image"]) for badge in badges if badge.get("image")]
    problems = [(label, image, problem(image)) for label, image in images]
    problems = [entry for entry in problems if entry[2]]
    for label, image, reason in problems:
        print(f"{label}: {reason}: {image}", file=sys.stderr)
    print(f"{len(images)} images checked, {len(problems)} with problems")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
