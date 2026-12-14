"""Checks README.md list entries: '- [Name](url) - Description.' with a capitalised description ending in a full stop
(an optional '(our guide)' / '(open source)' link may follow), no duplicate URLs, and alphabetical order inside each
section (except the curated 'Models' and 'Hardware guides' sections, which are ordered by size and relevance).
python3 scripts/check_format.py README.md
"""
import re
import sys

UNSORTED = {"Models for low-VRAM PCs", "Hardware guides", "Learn"}
ENTRY = re.compile(r"^- \[(?P<name>[^\]]+)\]\((?P<url>https?://[^)\s]+)\) - (?P<desc>[A-Z].*?\.)( \(\[[^\]]+\]\(https?://[^)\s]+\)\))?$")

def main(path):
    errors, urls, section, names = [], {}, None, []
    lines = open(path, encoding="utf-8").read().splitlines()
    in_contents = False

    def flush():
        if section and section not in UNSORTED and names != sorted(names, key=str.casefold):
            errors.append(f"'{section}': entries are not in alphabetical order: {', '.join(names)}")

    for i, line in enumerate(lines, 1):
        h = re.match(r"^(#{2,3}) (.+)$", line)
        if h:
            flush()
            section, names = h.group(2), []
            in_contents = section == "Contents"
            continue
        if line.startswith("**") and section in UNSORTED:
            continue
        if in_contents or not line.startswith("- "):
            continue
        m = ENTRY.match(line)
        if not m:
            errors.append(f"line {i}: does not match '- [Name](url) - Description.': {line[:90]}")
            continue
        names.append(m.group("name"))
        url = m.group("url").split("?")[0].rstrip("/").lower()
        if url in urls:
            errors.append(f"line {i}: duplicate link (also on line {urls[url]}): {url}")
        urls[url] = i
    flush()
    if errors:
        print("\n".join(errors))
        sys.exit(1)
    print(f"OK: {len(urls)} entries")

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "README.md")
