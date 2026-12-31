# B-4 Partner Console creator's guide

**Spoiler warning.** This guide contains the answers for the fictional offline challenge. [Download the published player ZIP](https://github.com/JijoShibu/operation-vilakku/releases/download/b4-v1.0.0/B-4-partner-console.zip).

The instructions describe a local rebuild. Reference scripts, templates, verifiers and run sheets named below are available in the original organizer source folder. They are not part of this documentation package. Recreate them from the described build steps or use the local sources. A locally generated archive can have a different filename or checksum from the published release. The original release remains the baseline.

Organizer copy. Rebuild the fictional offline version in a fresh folder. The [current player brief (in the player ZIP)](https://github.com/JijoShibu/operation-vilakku/releases/download/b4-v1.0.0/B-4-partner-console.zip) and its linked records show the finished layout.

## Build prerequisites

- **Build tools.** A UTF-8 editor, a browser for local HTML and JavaScript, and a ZIP tool.
- **Inputs.** Use the source pages and fictional console evidence from the offline build. Confirm the input revision with the maintainer before building.
- **Expected player output.** `B-4-partner-console.zip`. Extract it and open `START-HERE.html` offline. Use the [player README](../../../challenges/act-ii/b-4-partner-console/README.md) for the approved release and SHA-256.

See [build dependencies](../../../docs/build-dependencies.md) for source access and verification.

## Start the build

Make an empty challenge folder with `player-files/` and `organizer-files/`. Put player pages and their assets in the first folder. Use UTF-8 for text files and relative links between pages. Use the organizer folder for recipes, answers, hints and test records.

1. Create `access.html` for 26 June 2026 in IST. State that only administrators get statewide maps. Give SUB-21 its Thrissur district and SUB-24 its Kozhikode district. Give OPS-08 standing Administrator access. Add AP-611 for SUB-24 from 19:00 to 19:30 and AP-614 for SUB-21 from 20:00 to 20:15.
2. Write `receipts.html` with five saved records. Use PC-710 (SUB-21, 19:12, statewide, blocked), PC-712 (SUB-24, 19:18, EX-72), PC-714 (SUB-24, 19:33, EX-74), PC-717 (OPS-08, 19:41, EX-77), and PC-718 (SUB-24, 19:46, EX-78). Mark PC-712, PC-714, and PC-717 as statewide deliveries. Make EX-78 a permitted district delivery.
3. Create `calendar.html` with preparation on 30 June, peak demand from 1 July at 00:00 to 5 July at 00:00, and recovery from 5 to 7 July 2026. State when each window starts and ends.
4. Write the saved maps in `maps/` and link them from `exports.html`. For EX-74 include staged DP-268 at 30 June 23:30, cancelled DP-277 at 2 July 02:00, staged DP-284 v3.4.1 at 1 July 06:00, and staged DP-293 at 5 July 00:00. Use **In review** for DP-284 in EX-72 and **On hold** in EX-77 and EX-78.
5. Under DP-284 in EX-74, add the case tag and a note that Kurinji maintains the signed upstream Field Licence component. Keep the no-audit finding as the story link to C-1.
6. Write the player brief and local styles. Use real table header cells and place wide tables in labelled, keyboard-focusable regions. Test on a narrow screen without network access. Check that receipt plus approval time selects only EX-74 and that status plus peak window selects only DP-284.

## Package the challenge

In a fresh folder, ZIP the contents of `player-files/` as `B-4-partner-console.zip`. Put `START-HERE.html` at the ZIP root. The player inventory is `START-HERE.html`, `access.html`, `receipts.html`, `exports.html`, `calendar.html`, `assets/site.css`, and the four `maps/ex-*.html` files.

Extract the ZIP into a new folder, disconnect the network, and follow the [beginner walkthrough](WALKTHROUGH.md). Confirm the final answer is `flag{jwt_none_means_nobody}`. Check the local organizer run sheet for the next human test.
