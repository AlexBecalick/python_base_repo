"""Rename the template package: python scripts/rename_project.py new_name."""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FILES = [
    "pyproject.toml",
    "envs/environment.yml",
    "README.md",
    "src/my_project/__init__.py",
    "tests/test_example.py",
]


def main() -> None:
    """Replace my_project / my-project everywhere and rename the package dir."""
    if len(sys.argv) != 2 or not re.fullmatch(r"[a-z][a-z0-9_]*", sys.argv[1]):
        sys.exit("usage: rename_project.py new_name  (lowercase, digits, _)")
    if not (ROOT / "src/my_project").is_dir():
        sys.exit("src/my_project not found: already renamed?")
    snake = sys.argv[1]
    kebab = snake.replace("_", "-")
    for rel in FILES:
        path = ROOT / rel
        text = path.read_text()
        path.write_text(text.replace("my_project", snake).replace("my-project", kebab))
    (ROOT / "src/my_project").rename(ROOT / "src" / snake)
    print(f"Renamed to {snake} (env and distribution name: {kebab}).")
    print("Now regenerate the lock (README, 'Add a dependency').")


if __name__ == "__main__":
    main()
