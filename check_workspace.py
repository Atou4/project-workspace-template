"""Check local Markdown links and resource IDs in a portable workspace."""

import argparse
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit


LINK = re.compile(r"\]\((<[^>]+>|[^)]+)\)")
RESOURCE_ID = re.compile(r"^\|\s*([A-Z][A-Z0-9-]*-RES-\d+)\s*\|", re.MULTILINE)


def check_workspace(root: Path) -> list[str]:
    errors = []
    if not (root / "AGENTS.md").is_file():
        errors.append("Missing AGENTS.md")
    index = root / "resources" / "INDEX.md"
    if not index.is_file():
        errors.append("Missing resources/INDEX.md")
    else:
        seen = set()
        for identifier in RESOURCE_ID.findall(index.read_text()):
            if identifier in seen:
                errors.append(f"Duplicate resource ID: {identifier}")
            seen.add(identifier)

    for source in sorted(root.rglob("*.md")):
        for match in LINK.finditer(source.read_text()):
            target = urlsplit(match[1].strip("<>"))
            if target.scheme in {"http", "https", "mailto"} or not target.path:
                continue
            if target.scheme or target.netloc:
                errors.append(f"{source.relative_to(root)}: non-portable link {match[1]}")
                continue
            destination = (source.parent / unquote(target.path)).resolve()
            if target.path.startswith("/") or not destination.is_relative_to(root):
                errors.append(f"{source.relative_to(root)}: link escapes workspace: {match[1]}")
            elif not destination.is_file():
                errors.append(f"{source.relative_to(root)}: missing link target {match[1]}")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("workspace", type=Path)
    root = parser.parse_args().workspace.resolve()
    errors = check_workspace(root)
    if errors:
        print("\n".join(errors))
        return 1
    print(f"PASS: local links and resource IDs in {root.name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
