# B-2 Janasevanam Kiosk creator's guide

**Spoiler warning.** This guide contains the answers for the fictional offline challenge. [Download the published player ZIP](https://github.com/JijoShibu/operation-vilakku/releases/download/b2-v1.0.0/B-2-janasevanam-kiosk.zip).

The instructions describe a local rebuild. Reference scripts, templates, verifiers and run sheets named below are available in the original organizer source folder. They are not part of this documentation package. Recreate them from the described build steps or use the local sources. A locally generated archive can have a different filename or checksum from the published release. The original release remains the baseline.

Organizer copy. Rebuild the fictional offline version in a fresh folder. The [current player brief (in the player ZIP)](https://github.com/JijoShibu/operation-vilakku/releases/download/b2-v1.0.0/B-2-janasevanam-kiosk.zip) and its linked records show the finished layout.

## Build prerequisites

- **Build tools.** A UTF-8 editor, a browser with JavaScript enabled for the local files, and a ZIP tool.
- **Inputs.** Use the fictional kiosk records and local page assets from the reference build. Confirm the input revision with the maintainer before building.
- **Expected player output.** `B-2-janasevanam-kiosk.zip`. Extract it and open `START-HERE.html` offline. Use the [player README](../../../challenges/act-ii/b-2-janasevanam-kiosk/README.md) for the approved release and SHA-256.

See [build dependencies](../../../docs/build-dependencies.md) for source access and verification.

## Start the build

Make an empty challenge folder with `player-files/` and `organizer-files/`. Put player pages and their assets in the first folder. Use UTF-8 for text files and relative links between pages. Use the organizer folder for recipes, answers, hints and test records.

1. Create `migration.html`. Record JS-K04's retirement at 20:00 IST on 14 June 2026, replacement by DP-K10, and supervised verification for JS-K04 through 20:30.
2. Create `gateway.html`. Give EV-083 an Administrator session on JS-K04 at 19:54 and EV-102 the same role on DP-K10 at 20:12. Add approved comparison event EV-110 at 20:15 and the conflicting event EV-117 at 20:19, both with Administrator sessions on JS-K04.
3. Add denied comparison rows EV-091 on JS-K04 at 20:06 and EV-126 on JS-K08 at 20:23. Give both no session role.
4. Create `identity.html` using the same IDs. Record EV-110 as approved for supervised verification and EV-117 as rejected. Keep the normal successes approved and the denied cases rejected.
5. Create six saved exhibits in `records/` and link them by ID from `exhibits.html`. In the review note for EV-117, add the flag and a reference to the permits inventory. Give the other exhibits short notes consistent with their log outcomes.
6. Write the player brief and a shared stylesheet. Open the extracted build in a browser and join the records by event ID. Only one event should meet all conditions: retired terminal, post-retirement Administrator session, and rejected check.

## Package the challenge

In a fresh folder, ZIP the contents of `player-files/` as `B-2-janasevanam-kiosk.zip`. Put `START-HERE.html` at the ZIP root. The player inventory is `START-HERE.html`, `migration.html`, `gateway.html`, `identity.html`, `exhibits.html`, `assets/site.css`, and `records/01.html` through `records/06.html`.

Extract the ZIP into a new folder, disconnect the network, and follow the [beginner walkthrough](WALKTHROUGH.md). Confirm the final answer is `flag{legacy_login_never_dies}`. Check the local organizer run sheet for the next human test.
