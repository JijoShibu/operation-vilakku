# A-2 The Theyyam Handle creator's guide

**Spoiler warning.** This guide contains the answers for the fictional offline challenge. [Download the published player ZIP](https://github.com/JijoShibu/operation-vilakku/releases/download/a2-v1.0.0/A-2-theyyam-handle.zip).

The instructions describe a local rebuild. Reference scripts, templates, verifiers and run sheets named below are available in the original organizer source folder. They are not part of this documentation package. Recreate them from the described build steps or use the local sources. A locally generated archive can have a different filename or checksum from the published release. The original release remains the baseline.

Organizer copy. Rebuild the fictional offline version in a fresh folder. The [current player brief (in the player ZIP)](https://github.com/JijoShibu/operation-vilakku/releases/download/a2-v1.0.0/A-2-theyyam-handle.zip) and its linked records show the finished layout.

## Build prerequisites

- **Build tools.** A UTF-8 editor, a browser for local HTML and a ZIP tool.
- **Inputs.** Use the fictional profile, archived feed and other saved pages from the reference build. Confirm the input revision with the maintainer before building.
- **Expected player output.** `A-2-theyyam-handle.zip`. Extract it and open `START-HERE.html` offline. Use the [player README](../../../challenges/act-i/a-2-theyyam-handle/README.md) for the approved release and SHA-256.

See [build dependencies](../../../docs/build-dependencies.md) for source access and verification.

## Start the build

Make an empty challenge folder with `player-files/` and `organizer-files/`. Put player pages and their assets in the first folder. Use UTF-8 for text files and relative links between pages. Use the organizer folder for recipes, answers, hints and test records.

1. Create a brief (`START-HERE.html`) that gives the witness clue and fictional handle `@vellattam_theurgy`. Link to `archive.html` inside the folder.
2. Create a Frame Reels capture and a Patch Desk capture for the exact handle. Date their account creation 6 January and 11 January 2025. Add two lookalike captures for `vellattam_theurgy_archive` and `vellattam_studio` with different bios.
3. Create a Link Folio page dated 16 January 2025. Link to it from the Patch Desk profile under **Field notes on Link Folio**. Make **For those who followed the whole dance** a pinned link to a sixth capture, the saved Slip Note. Put the flag in that note.
4. In `archive.html`, list the two real profile matches and two lookalikes with relative links to their captures. Set a `data-handle` field on each item and hide results until a search. Reach Link Folio and Slip Note through the record links.
5. In `assets/archive.js`, handle form submission without navigating. Trim the query, remove a leading `@`, and lowercase it. Prefer exact matches when present. Otherwise show partial matches. Show a result count or an empty message as text.
6. Add readable styles in `assets/archive.css`. Test a blank search, the full handle, and a partial name. Follow the profile trail offline and check that the exact flag appears only in Slip Note.

## Package the challenge

In a fresh folder, ZIP the contents of `player-files/` as `A-2-theyyam-handle.zip`. Put `START-HERE.html` at the ZIP root. The player inventory is `START-HERE.html`, `archive.html`, `assets/archive.css`, `assets/archive.js`, and `records/01.html` through `records/06.html`.

Extract the ZIP into a new folder, disconnect the network, and follow the [beginner walkthrough](WALKTHROUGH.md). Confirm the final answer is `flag{theyyam_never_dies}`. Check the local organizer run sheet for the next human test.
