# B-3 Alankaram Permits creator's guide

**Spoiler warning.** This guide contains the answers for the fictional offline challenge. [Download the published player ZIP](https://github.com/JijoShibu/operation-vilakku/releases/download/b3-v1.0.0/B-3-alankaram-permits.zip).

The instructions describe a local rebuild. Reference scripts, templates, verifiers and run sheets named below are available in the original organizer source folder. They are not part of this documentation package. Recreate them from the described build steps or use the local sources. A locally generated archive can have a different filename or checksum from the published release. The original release remains the baseline.

Organizer copy. Rebuild the fictional offline version in a fresh folder. The [current player brief (in the player ZIP)](https://github.com/JijoShibu/operation-vilakku/releases/download/b3-v1.0.0/B-3-alankaram-permits.zip) and its linked records show the finished layout.

## Build prerequisites

- **Build tools.** A UTF-8 editor, a browser, a PDF viewer and a ZIP tool.
- **Inputs.** Have the five fictional permit PDFs, or the matching source documents and PDF export tools. Check zoom and keyboard text selection in the viewer. Confirm the input revision with the maintainer before building.
- **Expected player output.** `B-3-alankaram-permits.zip`. Extract it and open `START-HERE.html` offline. Use the [player README](../../../challenges/act-ii/b-3-alankaram-permits/README.md) for the approved release and SHA-256.

See [build dependencies](../../../docs/build-dependencies.md) for source access and verification.

## Start the build

Make an empty challenge folder with `player-files/` and `organizer-files/`. Put player pages and their assets in the first folder. Use UTF-8 for text files and relative links between pages. Use the organizer folder for recipes, answers, hints and test records.

1. Create `permits.html` with AP-208 revision 1 approved for DOC-18 before 17:00 IST on 22 June 2026, then revision 2 approved for DOC-26 from 17:00. Include an independent public permit AP-214 for DOC-35.
2. Create `downloads.html` with completed deliveries DL-301 for the earlier AP-208 revision, DL-304 for DOC-35, and DL-307 for AP-208 revision 2 and DOC-26. Add DL-309 at 17:24 requesting AP-208 revision 2 and delivering DOC-47. Add blocked DL-312 with DOC-52 selected and no file delivered.
3. Create `custody.html`. Mark DOC-18, DOC-26, and DOC-35 as public when their revision is valid. Mark DOC-47 (AP-208 operations handover) and DOC-52 (AP-226 inspection worksheet) as internal.
4. Make five one-page A4 documents with selectable text in a local document editor. Include the document ID, permit reference, audience, and a short record body. Export them as PDFs in `records/`. In `doc-47.pdf`, add the flag as a case tag and point to the Partner Operations deployment inventory.
5. Create `documents.html` with a direct link to each PDF. Write `START-HERE.html` with links to all four evidence pages and style them with `assets/site.css`. Ask players which delivered PDF should have stayed with staff.
6. Open each PDF from the extracted player folder. Check that the PDF text can be selected, the ZIP has all five files, and the flag is present only in DOC-47. Check the valid revisions and completed delivery times against the custody register.

## Package the challenge

In a fresh folder, ZIP the contents of `player-files/` as `B-3-alankaram-permits.zip`. Put `START-HERE.html` at the ZIP root. The player inventory is `START-HERE.html`, `permits.html`, `downloads.html`, `custody.html`, `documents.html`, `assets/site.css`, and `records/doc-18.pdf`, `doc-26.pdf`, `doc-35.pdf`, `doc-47.pdf`, and `doc-52.pdf`.

Extract the ZIP into a new folder, disconnect the network, and follow the [beginner walkthrough](WALKTHROUGH.md). Confirm the final answer is `flag{pandal_lights_dot_dot_slash}`. Check the local organizer run sheet for the next human test.
