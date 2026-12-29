#!/usr/bin/env python3
"""Check public navigation and verify the exact bytes of player downloads."""

import argparse
from concurrent.futures import ThreadPoolExecutor
import hashlib
from pathlib import Path
from posixpath import normpath
import re
import subprocess
import sys
import time
from urllib.error import HTTPError, URLError
from urllib.parse import unquote, urlsplit
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "checksums/SHA256SUMS"
RELEASES = "https://github.com/JijoShibu/operation-vilakku/releases"
LINK = re.compile(r"(?<!\\)\]\(\s*<?([^\s<>()]+)>?(?=\s|\))")
CODE = re.compile(r"(?ms)^\s*(?:`{3,}|~{3,}).*?^\s*(?:`{3,}|~{3,})[ \t]*$|`[^`\n]*`")


def links(path):
    # The navigation pages use inline Markdown links. Skip examples in code.
    return LINK.findall(CODE.sub("", path.read_text(encoding="utf-8")))


def check_links():
    pages = [
        *ROOT.glob("*.md"),
        *(ROOT / "docs").rglob("*.md"),
        *(ROOT / "challenges").rglob("*.md"),
        *(ROOT / "event-setup").rglob("*.md"),
        *(ROOT / "templates").rglob("*.md"),
        ROOT / "organizer-guides/README.md",
    ]
    tracked = subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT).decode("utf-8")
    files = [Path(path) for path in tracked.split("\0") if path]
    targets = {path.as_posix() for file in files for path in (file, *file.parents)}
    checked = 0
    for page in sorted(set(pages)):
        for target in links(page):
            url = urlsplit(target)
            if url.scheme or url.netloc or not url.path:
                continue
            folder = page.parent.relative_to(ROOT).as_posix()
            path = normpath(f"{folder}/{unquote(url.path)}")
            if url.path.startswith("/") or path not in targets:
                raise ValueError(f"{page.relative_to(ROOT)} has a broken or untracked link: {target}")
            checked += 1
    print(f"{checked} relative paths checked in {len(set(pages))} navigation pages.")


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
