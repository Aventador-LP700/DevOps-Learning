"""Check tracked paths and relative Markdown links without network access."""

from pathlib import Path
import posixpath
import re
import subprocess
import unicodedata
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r"\]\(([^)\s]+)\)")


def check_paths(files):
    """Include directory names so Docs/a.md and docs/b.md also conflict."""
    seen = {}
    for path in sorted(files):
        while path:
            key = unicodedata.normalize("NFC", path).casefold()
            previous = seen.get(key)
            if previous == path:
                break
            if previous is not None:
                yield f"Conflicting checkout paths: {previous} and {path}"
                break
            seen[key] = path
            path = posixpath.dirname(path)


def check_links(source, text, paths):
    for match in LINK.finditer(text):
        url = urlsplit(match.group(1))
        if url.scheme or url.netloc or not url.path:
            continue
        target = posixpath.normpath(posixpath.join(posixpath.dirname(source), unquote(url.path)))
        if target not in paths:
            line = text.count("\n", 0, match.start()) + 1
            yield f"{source}:{line}: missing or mis-cased link to {target}"


def main():
    names = subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT).decode()
    files = set(names.split("\0")) - {""}
    paths = files | {p.as_posix() for name in files for p in Path(name).parents}
    errors = list(check_paths(files))
    docs = sorted(name for name in files if name.lower().endswith(".md"))
    for name in docs:
        errors.extend(check_links(name, (ROOT / name).read_text(encoding="utf-8"), paths))
    if errors:
        raise SystemExit("\n".join(errors))
    print(f"Checked {len(files)} tracked paths and local links in {len(docs)} Markdown files.")


if __name__ == "__main__":
    main()
