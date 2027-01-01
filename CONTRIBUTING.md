# Contributing to Operation Vilakku

Read the [reuse terms](REUSE.md) before bringing in existing material. Include the source and any required credit for material you have permission to contribute.

## Report a problem

Include the challenge ID, release tag, filename, what you tried and what you expected to happen. For a display problem, include your browser and operating system. A report such as “B-3, Windows, Edge, the second PDF opens but I can’t select text with the keyboard” gives the maintainer a way to reproduce it.

Keep public reports spoiler-free. Send private event data, answers or screenshots that reveal evidence to the event lead through the agreed private channel.

## Choose the right place

| Change | Location |
| --- | --- |
| Player instructions, direct ZIP link and SHA-256 | `challenges/<act>/<challenge>/README.md` |
| Public teaching materials with spoilers | `organizer-guides/<act>/<challenge>/WALKTHROUGH.md` and `CREATOR-GUIDE.md` |
| Links to both teaching guides and the player ZIP | `organizer-guides/README.md` |
| Release page for each challenge in story order | [Release roadmap](docs/release-roadmap.md) |
| Equipment, software or accessibility changes | [Participant requirements](docs/participant-requirements.md) |
| CTFd setup, scoring, hint rules and fictional worksheets | [Event setup](event-setup/README.md) |
| Checksums for the current player ZIPs | [SHA-256 manifest](checksums/SHA256SUMS) |
| Standalone player ZIP | **Assets** on the challenge’s GitHub release |

Use the same folder names on both sides. For example, the [A-1 player page](challenges/act-i/a-1-sadhya-snapshot/README.md) uses `act-i/a-1-sadhya-snapshot/`. Preserve existing paths so saved links keep working.

## Make a change

1. **Describe the change.** Use the [challenge creation template](templates/challenge-creation.md) to agree on the ID, act, title, learning goal and fictional evidence with the maintainer. Explain how someone can play offline and which tools they need.
2. **Start a branch from current `main`.** Give it a short name such as `docs/b3-pdf-help`. For a wording fix, edit the affected pages and check their links. A documentation fix alone needs no new player release.
3. **For a changed pack, work privately first.** Follow [organizer setup](docs/organizer-setup.md) to request any source bundle you need. Keep build tools, handoff kits, private flags, the CTFd register, accounts, backups and test results in private storage.
4. **Check both audiences.** Read the player brief without the solution. Then have an organizer repeat the exercise with the final evidence and review both teaching guides. Keep solutions in the approved spoiler area. Update the requirements if a tool or accessible alternative changes.
5. **Open a pull request into `main`.** Review the file list before pushing. Include the ID, what changed, how you tested it and any release links that will become available at publication. Add changes that affect players or organizers under [Unreleased in the changelog](CHANGELOG.md#unreleased). Use relative links for repository pages and check capitalization.

For a player update, use the [release checklist](templates/release-checklist.md) with the maintainer. A local playtest ZIP can contain different instructions from the public edition. Compare the extracted files and test the final release copy before calculating its checksum.

## Run the repository checks

Use Python 3.11 or newer and Git. From the repository root, run:

```sh
python3 scripts/check_repository.py links
python3 scripts/check_repository.py checksums
```

On Windows, replace `python3` with `py -3`. Stage new pages so the link checker can find them in Git's index. The link check covers relative file and directory paths in tracked Markdown, including creator guides and walkthroughs. It also checks section links within and between Markdown pages. Copy section links from rendered GitHub headings and use the exact filename capitalization. The checksum check matches the manifest, player READMEs, guide index and roadmap, then downloads and hashes each public player ZIP. Use `checksums --offline` to check the recorded values without downloading.

GitHub Actions runs both checks on pull requests to `main` and after merges. For a new ZIP, prepare the release at the reviewed commit before merging a PR that switches the public links. The download must be public for the checksum check to pass.

[Back to Operation Vilakku](README.md)
