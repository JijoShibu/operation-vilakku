#!/usr/bin/env python3
"""Check public navigation and verify the exact bytes of player downloads."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from functools import cache
import hashlib
from html import unescape
from pathlib import Path, PurePosixPath
from posixpath import normpath
import re
import subprocess
import sys
import time
import unicodedata
from urllib.error import HTTPError, URLError
from urllib.parse import unquote, urlsplit
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "checksums/SHA256SUMS"
RELEASES = "https://github.com/JijoShibu/operation-vilakku/releases"
DESTINATION = r"(?:<([^<>\n]+)>|((?:\\[()]|\([^()\s]*\)|[^<>()\s])+))"
INLINE_LINK = re.compile(r"(?<!\\)\]\(\s*" + DESTINATION + r"(?=\s|\))")
REFERENCE = re.compile(r"(?m)^ {0,3}\[[^\]\n]+\]:[ \t]*" + DESTINATION)
FENCE = re.compile(r"^ {0,3}(\x60{3,}|~{3,})(.*)$")
INLINE_CODE = re.compile(r"(?<!\x60)(\x60+)(?!\x60)(.+?)(?<!\x60)\1(?!\x60)")
ATX_HEADING = re.compile(r"^ {0,3}#{1,6}[ \t]+(.+?)(?:[ \t]+#+)?[ \t]*$")
SETEXT_HEADING = re.compile(r"^ {0,3}(?:=+|-+)[ \t]*$")
CUSTOM_ANCHOR = re.compile(r"""\s(?:name|id)\s*=\s*(["'])(.*?)\1""", re.I)


def markdown_lines(source):
    """Keep line numbers while removing comments and fenced code examples."""
    marker = ""
    in_comment = False
    for line in source.splitlines():
        fence = FENCE.match(line)
        if marker:
            if fence and fence[1].startswith(marker) and not fence[2].strip():
                marker = ""
            yield ""
            continue
        if fence and not in_comment:
            marker = fence[1]
            yield ""
            continue
        if in_comment:
            _, close, line = line.partition("-->")
            in_comment = not close
        line = re.sub(r"<!--.*?-->", "", line)
        line, opening, _ = line.partition("<!--")
        in_comment = in_comment or bool(opening)
        yield line


def destinations(source):
    # Mask link examples in inline code while keeping surrounding Markdown.
    content = "\n".join(
        INLINE_CODE.sub(lambda match: " " * len(match[0]), line)
        for line in markdown_lines(source)
    )
    for pattern in (INLINE_LINK, REFERENCE):
        for match in pattern.finditer(content):
            target = unescape(re.sub(r"\\([()])", r"\1", match[1] or match[2]))
            yield content.count("\n", 0, match.start()) + 1, target


def links(path):
    return [target for _, target in destinations(path.read_text(encoding="utf-8"))]


def heading_texts(lines):
    previous = ""
    for line in lines:
        heading = ATX_HEADING.match(line)
        if heading:
            yield heading[1]
            previous = ""
        elif SETEXT_HEADING.fullmatch(line):
            if previous:
                yield previous
            previous = ""
        else:
            # Support plain Setext headings as well as the repository's ATX headings.
            previous = line.strip() if not re.match(r"^(?: {4}|\t| {0,3}[-*+>#|])", line) else ""


def markdown_anchors(source):
    lines = list(markdown_lines(source))
    headings = set()
    for heading in heading_texts(lines):
        heading = INLINE_CODE.sub(r"\2", heading)
        heading = re.sub(r"!?\[([^\]]+)\](?:\([^)]*\)|\[[^\]]*\])", r"\1", heading)
        heading = unescape(re.sub(r"<[^>]+>", "", heading)).strip().lower()
        heading = re.sub(r"(?<!\w)_{1,3}(\w(?:.*?\w)?)_{1,3}(?!\w)", r"\1", heading)
        base = "".join(
            "-" if char == " " else char
            for char in heading
            if char in " -_" or unicodedata.category(char)[0] in "LMN"
        )
        anchor, suffix = base, 0
        while anchor in headings:
            suffix += 1
            anchor = f"{base}-{suffix}"
        headings.add(anchor)
    for line in lines:
        for tag in re.findall(r"<a\b[^>]*>", INLINE_CODE.sub("", line), re.I):
            headings.update(unescape(value) for _, value in CUSTOM_ANCHOR.findall(tag))
    return headings


def check_links():
    tracked = subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT).decode("utf-8")
    files = set(tracked.split("\0")) - {""}
    directories = {parent.as_posix() for name in files for parent in PurePosixPath(name).parents}
    pages = sorted(name for name in files if name.lower().endswith(".md"))

    @cache
    def anchors(page):
        return markdown_anchors((ROOT / page).read_text(encoding="utf-8"))

    paths_checked = anchors_checked = 0
    errors = []
    for page in pages:
        for line, target in destinations((ROOT / page).read_text(encoding="utf-8")):
            url = urlsplit(target)
            if url.scheme or url.netloc:
                continue
            link_path = unquote(url.path)
            folder = PurePosixPath(page).parent.as_posix()
            path = normpath(f"{folder}/{link_path}") if link_path else page
            location = f"{page}:{line}"
            if link_path.startswith("/") or (path not in files and path not in directories):
                errors.append(f"{location} has a broken or untracked link: {target}")
                continue
            paths_checked += bool(link_path)
            if not url.fragment:
                continue
            if path in directories:
                path = normpath(f"{path}/README.md")
            if path.lower().endswith(".md"):
                if path not in files or unquote(url.fragment) not in anchors(path):
                    errors.append(f"{location} has a missing Markdown anchor: {target}")
                anchors_checked += 1
    if errors:
        raise ValueError("\n".join(errors))
    print(f"{paths_checked} relative paths and {anchors_checked} anchors checked in {len(pages)} Markdown files.")


def read_manifest():
    hashes = {}
    for number, line in enumerate(MANIFEST.read_text(encoding="utf-8").splitlines(), 1):
        entry = re.fullmatch(r"([0-9a-f]{64})  ([A-Za-z0-9._-]+\.zip)", line)
        if not entry or entry[2] in hashes:
            raise ValueError(f"Invalid or duplicate checksum on manifest line {number}")
        hashes[entry[2]] = entry[1]
    return hashes


def release_inventory():
    hashes = read_manifest()
    guide_links = links(ROOT / "organizer-guides/README.md")
    roadmap_links = links(ROOT / "docs/release-roadmap.md")
    players = {}
    for page in sorted((ROOT / "challenges").glob("*/*/README.md")):
        urls = [url for url in links(page) if url.startswith(f"{RELEASES}/download/")]
        names = re.fullmatch(r"([a-z]-[0-9]+)-.+", page.parent.name)
        if len(urls) != 1 or not names:
            raise ValueError(f"{page.relative_to(ROOT)} needs one player download and a challenge ID")
        url = urls[0]
        challenge_id = names[1].replace("-", "")
        asset = re.fullmatch(
            rf"{re.escape(RELEASES)}/download/({challenge_id}-v[0-9]+\.[0-9]+\.[0-9]+)/"
            r"([A-Za-z0-9._-]+\.zip)", url
        )
        if not asset:
            raise ValueError(f"Invalid player download in {page.relative_to(ROOT)}")
        tag, filename = asset.groups()
        if guide_links.count(url) != 1 or roadmap_links.count(f"{RELEASES}/tag/{tag}") != 1:
            raise ValueError(f"Update the guide index and release roadmap for {filename}")
        digest = re.findall(r"(?i)\*\*(?:ZIP )?SHA-256\*\*\s*\x60([0-9a-f]{64})\x60", page.read_text(encoding="utf-8"))
        if len(digest) != 1 or digest[0].lower() != hashes.get(filename) or filename in players:
            raise ValueError(f"Missing, duplicate or inconsistent checksum for {filename}")
        players[filename] = url
    if not players or players.keys() != hashes.keys():
        raise ValueError("The manifest must list exactly the current player ZIPs")
    if set(players.values()) != {link for link in guide_links if link.startswith(f"{RELEASES}/download/")}:
        raise ValueError("The guide index contains an extra player download")
    print(f"{len(players)} player downloads agree across the READMEs, manifest, guide index and roadmap.")
    return [(url, hashes[filename]) for filename, url in players.items()]


def verify_download(entry):
    url, expected = entry
    request = Request(url, headers={"User-Agent": "Operation-Vilakku-repository-check"})
    for attempt in range(3):
        try:
            with urlopen(request, timeout=30) as response:
                actual = hashlib.file_digest(response, "sha256").hexdigest()
            if actual != expected:
                raise ValueError(f"SHA-256 mismatch for {url.rsplit('/', 1)[-1]}: got {actual}")
            return
        except HTTPError as error:
            if error.code not in (429, 500, 502, 503, 504) or attempt == 2:
                raise ValueError(f"HTTP {error.code} for {url}") from error
        except (URLError, OSError) as error:
            if attempt == 2:
                raise ValueError(f"Could not read {url}: {error}") from error
        time.sleep(2 ** attempt)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("check", choices=("links", "checksums"))
    parser.add_argument("--offline", action="store_true", help="Compare recorded values without downloading")
    args = parser.parse_args()
    try:
        if args.check == "links":
            check_links()
        else:
            inventory = release_inventory()
            if not args.offline:
                with ThreadPoolExecutor(max_workers=4) as pool:
                    for _ in pool.map(verify_download, inventory):
                        pass
                print(f"SHA-256 verified for all {len(inventory)} public player downloads.")
    except (ValueError, OSError) as error:
        print(f"Check failed: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
