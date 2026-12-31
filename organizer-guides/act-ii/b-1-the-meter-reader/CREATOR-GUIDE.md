# B-1 The Meter Reader creator's guide

**Spoiler warning.** This guide contains the answers for the fictional offline challenge. [Download the published player ZIP](https://github.com/JijoShibu/operation-vilakku/releases/download/b1-v1.0.0/B-1-the-meter-reader.zip).

The instructions describe a local rebuild. Reference scripts, templates, verifiers and run sheets named below are available in the original organizer source folder. They are not part of this documentation package. Recreate them from the described build steps or use the local sources. A locally generated archive can have a different filename or checksum from the published release. The original release remains the baseline.

Organizer copy. Rebuild the fictional offline version in a fresh folder. The [current player brief (in the player ZIP)](https://github.com/JijoShibu/operation-vilakku/releases/download/b1-v1.0.0/B-1-the-meter-reader.zip) and its linked records show the finished layout.

## Build prerequisites

- **Build tools.** A UTF-8 editor, a browser for local HTML and a ZIP tool.
- **Inputs.** Use the reference evidence pages and scripts for the offline meter portal. Confirm the input revision with the maintainer before building.
- **Expected player output.** `B-1-the-meter-reader.zip`. Extract it and open `START-HERE.html` offline. Use the [player README](../../../challenges/act-ii/b-1-the-meter-reader/README.md) for the approved release and SHA-256.

See [build dependencies](../../../docs/build-dependencies.md) for source access and verification.

## Start the build

Make an empty challenge folder with `player-files/` and `organizer-files/`. Put player pages and their assets in the first folder. Use UTF-8 for text files and relative links between pages. Use the organizer folder for recipes, answers, hints and test records.

1. Create `assignments.html` for June 2026. Give T-17 account 0000123 only, T-24 accounts 0000316 and 0000447, and T-31 account 0000528. State that assignments apply for the full period with no exceptions.
2. Create `audit.html` with separate **Records returned** and **Requests denied** fields. Add MR-201 for T-17 reading 0000123 400 times and MR-205 for T-17 reading 0000447 400 times. Add MR-203 for T-31 with 400 denied requests and zero records returned on 0000447.
3. Add normal comparison rows. Use MR-202 for T-24 on 0000447 with 26 returned, MR-204 for T-24 on 0000316 with 61 returned, and MR-206 for T-31 on 0000528 with 88 returned. Set denied counts to zero for those rows.
4. Create `archive.html` with one link per account. Write four saved meter record pages under `records/`. Keep the account numbers as text to preserve the leading zeros. Give 0000447 a field note with the matching case number and flag.
5. Write `START-HERE.html`, link to the three evidence pages, and apply `assets/site.css`. Ask players to find a successful read outside the assignment and submit its case tag.
6. Check every successful read against the assignments. Confirm that MR-205 is the only unauthorized return and that 0000447 is the only record with the flag.

## Package the challenge

In a fresh folder, ZIP the contents of `player-files/` as `B-1-the-meter-reader.zip`. Put `START-HERE.html` at the ZIP root. The player inventory is `START-HERE.html`, `audit.html`, `assignments.html`, `archive.html`, `assets/site.css`, and `records/01.html` through `records/04.html`.

Extract the ZIP into a new folder, disconnect the network, and follow the [beginner walkthrough](WALKTHROUGH.md). Confirm the final answer is `flag{idor_meter_0000447}`. Check the local organizer run sheet for the next human test.
