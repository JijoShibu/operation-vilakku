# A-3 Vanished Backwater Booking creator's guide

**Spoiler warning.** This guide contains the answers for the fictional offline challenge. [Download the published player ZIP](https://github.com/JijoShibu/operation-vilakku/releases/download/a3-v1.0.0/A-3-vanished-backwater-booking.zip).

The instructions describe a local rebuild. Reference scripts, templates, verifiers and run sheets named below are available in the original organizer source folder. They are not part of this documentation package. Recreate them from the described build steps or use the local sources. A locally generated archive can have a different filename or checksum from the published release. The original release remains the baseline.

Organizer copy. Rebuild the fictional offline version in a fresh folder. The [current player brief (in the player ZIP)](https://github.com/JijoShibu/operation-vilakku/releases/download/a3-v1.0.0/A-3-vanished-backwater-booking.zip) and its linked records show the finished layout.

## Build prerequisites

- **Build tools.** A UTF-8 editor, a browser for local HTML and a ZIP tool.
- **Inputs.** Use the offline booking pages and saved captures from the reference build. Confirm the input revision with the maintainer before building.
- **Expected player output.** `A-3-vanished-backwater-booking.zip`. Extract it and open `START-HERE.html` offline. Use the [player README](../../../challenges/act-i/a-3-vanished-backwater-booking/README.md) for the approved release and SHA-256.

See [build dependencies](../../../docs/build-dependencies.md) for source access and verification.

## Start the build

Make an empty challenge folder with `player-files/` and `organizer-files/`. Put player pages and their assets in the first folder. Use UTF-8 for text files and relative links between pages. Use the organizer folder for recipes, answers, hints and test records.

1. Create a fictional houseboat company at the reserved example name `puzha-lantern.example`. Use that address as text in the records. Store the site as local pages in `current/`.
2. Build the home and packages pages. Add a footer link to `refund-policy.html` on both. Make the current refund page show a removal notice dated 13 March 2026 and print the original `/refund-policy` address.
3. Write four offline captures. Give the refund path three dates in UTC. Use 4 March at 10:00 for routine terms, 11 March at 14:20 for the refund notice, and 14 March at 08:00 for the removal notice. Add a 9 March at 09:00 capture of `/packages` as a control.
4. In the 11 March capture, name booking PL-260302-17, captain Nilan, and booking contact `@vellattam_theurgy`. Make it a four-night whole-boat booking from 2 to 6 March 2026 with six unnamed passengers. Put the flag in the promo code.
5. Build `archive.html` with one result per capture and `data-path` values matching the saved paths. In `assets/archive.js`, parse paths and full addresses locally, limit results to the fictional site, and reveal exact path matches. Add `assets/site.css` and link to the current site and archive from the brief.
6. Test the full address and the short path. Verify that both list three refund captures, the packages search lists one, and a different domain returns no results.

## Package the challenge

In a fresh folder, ZIP the contents of `player-files/` as `A-3-vanished-backwater-booking.zip`. Put `START-HERE.html` at the ZIP root. The player inventory is `START-HERE.html`, `archive.html`, `assets/archive.js`, `assets/site.css`, the three `current/` pages, and the four `captures/` pages.

Extract the ZIP into a new folder, disconnect the network, and follow the [beginner walkthrough](WALKTHROUGH.md). Confirm the final answer is `flag{kettuvallam_refund_2026}`. Check the local organizer run sheet for the next human test.
