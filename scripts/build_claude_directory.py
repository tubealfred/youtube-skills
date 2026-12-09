"""Build or check the Claude Directory package from the shared skill sources."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / "claude-directory"
PLAIN_FIELD = re.compile(
    r'(?:name: [a-z0-9-]+|user-invocable: (?:true|false)|'
    r'(?:description|version|compatibility): "(?:[^"\\]|\\.)+")'
)


def directory_skill(source: str) -> bytes:
    opening, frontmatter, body = source.split("---\n", maxsplit=2)
    lines = frontmatter.splitlines()
    if opening or sum(line.startswith("metadata: ") for line in lines) != 1:
        raise ValueError("Expected skill frontmatter with a standalone host metadata line")
    portable = [line for line in lines if not line.startswith("metadata: ")]
    if any(
        any(ord(character) < 32 or ord(character) == 127 for character in line)
        or not PLAIN_FIELD.fullmatch(line)
        for line in portable
    ):
        raise ValueError("Claude Directory skill frontmatter must use plain key-value lines")
    return ("---\n" + "\n".join(portable) + "\n---\n" + body).encode("utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()

    files = {
        PACKAGE / name: (ROOT / name).read_bytes()
        for name in (".claude-plugin/plugin.json", ".claude-plugin/icon.png", ".mcp.json", "LICENSE")
    }
    version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
    manifest = json.loads(files[PACKAGE / ".claude-plugin/plugin.json"])
    if manifest.get("version") != version:
        parser.error("The Claude manifest and VERSION must match")

    for source in sorted((ROOT / "skills").glob("*/SKILL.md")):
        files[PACKAGE / source.relative_to(ROOT)] = directory_skill(source.read_text(encoding="utf-8"))
        for reference in sorted((source.parent / "references").rglob("*.md")):
            files[PACKAGE / reference.relative_to(ROOT)] = reference.read_bytes()

    readme = PACKAGE / "README.md"
    expected = set(files) | {readme}
    actual = {path for path in PACKAGE.rglob("*") if path.is_file() or path.is_symlink()}
    unexpected = actual - expected
    if unexpected:
        parser.error("Remove unexpected package files: " + ", ".join(str(path.relative_to(PACKAGE)) for path in sorted(unexpected)))
    if readme.is_symlink() or not readme.is_file():
        parser.error("The Claude Directory package needs README.md")

    if args.check:
        changed = [path for path, data in files.items() if not path.is_file() or path.is_symlink() or path.read_bytes() != data]
        if changed:
            parser.error("Run scripts/build_claude_directory.py to refresh: " + ", ".join(str(path.relative_to(PACKAGE)) for path in changed))
    else:
        for path, data in files.items():
            if path.is_symlink():
                parser.error(f"Expected a regular file: {path}")
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)

    text_size = 0
    for path in expected:
        if path.suffix == ".png":
            continue
        data = path.read_bytes()
        try:
            data.decode("utf-8")
        except UnicodeDecodeError:
            parser.error(f"Expected UTF-8 text: {path.relative_to(PACKAGE)}")
        if b"\x00" in data or data.startswith(b"#!"):
            parser.error(f"Expected a non-executable text file: {path.relative_to(PACKAGE)}")
        text_size += len(data)
    if text_size > 500 * 1024:
        parser.error("The Claude Directory package exceeds the 500 KiB non-image limit")
    print(f"Claude Directory package: {len(expected)} files, {text_size} non-image bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
