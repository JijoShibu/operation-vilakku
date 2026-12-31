# A-5 The Kochi Startup Leak creator's guide

**Spoiler warning.** This guide contains the answers for the fictional offline challenge. [Download the published player ZIP](https://github.com/JijoShibu/operation-vilakku/releases/download/a5-v1.0.0/A-5-kochi-startup-leak.zip).

The instructions describe a local rebuild. Reference scripts, templates, verifiers and run sheets named below are available in the original organizer source folder. They are not part of this documentation package. Recreate them from the described build steps or use the local sources. A locally generated archive can have a different filename or checksum from the published release. The original release remains the baseline.

Organizer copy. Rebuild the fictional offline version in a fresh folder. The [current player brief (in the player ZIP)](https://github.com/JijoShibu/operation-vilakku/releases/download/a5-v1.0.0/A-5-kochi-startup-leak.zip) and its linked records show the finished layout.

## Build prerequisites

- **Build tools.** A UTF-8 editor, a browser for local HTML and a ZIP tool.
- **Inputs.** Use the saved fictional evidence with the matching local pages, including the certificate-search view. Confirm the input revision with the maintainer before building.
- **Expected player output.** `A-5-kochi-startup-leak.zip`. Extract it and open `START-HERE.html` offline. Use the [player README](../../../challenges/act-i/a-5-kochi-startup-leak/README.md) for the approved release and SHA-256.

See [build dependencies](../../../docs/build-dependencies.md) for source access and verification.

## Start the build

Make an empty challenge folder with `player-files/` and `organizer-files/`. Put player pages and their assets in the first folder. Use UTF-8 for text files and relative links between pages. Use the organizer folder for recipes, answers, hints and test records.

1. Create `company.html` for fictional Vembanad Labs and use `vembanadlabs.example` as the company domain. Write a bulletin closing the client review workspace on 18 March 2026 at 18:00 IST, with a final transfer afterward.
2. Create `certificates.html` as a saved register. Include CT-2962 for `harbor-review.vembanadlabs.example` last seen at closing, CT-2047 for the earlier review record, and CT-2702 for the status service at closing. Add the company, support, and two similar-looking domains as controls.
3. Add a search form and `assets/register.js`. Store each hostname in a `data-host` field. After validating a hostname and trimming spaces, show rows where the name matches or ends with a dot followed by the requested domain. Use only the records on the page.
4. Build `exports.html` with links to four preserved HTML exports. Include EX-184 for CT-2962 at 18:20, EX-122 for CT-2962 at 16:10, an earlier review export, and EX-205 for CT-2702. Give each file a collection time and certificate number.
5. Write EX-184 with the `@vellattam_theurgy` draft bio, a 14-month calendar, ten note revisions, proposal VL-PKN-06, and the release approval. Set approval to 7 March 2026 and the festival opening to 28 March. Put the original flag under the approval.
6. Link the company and `evidence.html` from `START-HERE.html`. Add the certificate and export links to the evidence desk with `assets/site.css`. Test the company domain, exact workspace name, and a lookalike domain. Verify the workspace, time, and export together point to one answer.

## Package the challenge

In a fresh folder, ZIP the contents of `player-files/` as `A-5-kochi-startup-leak.zip`. Put `START-HERE.html` at the ZIP root. The player inventory is `START-HERE.html`, `company.html`, `evidence.html`, `certificates.html`, `exports.html`, `assets/site.css`, `assets/register.js`, and `records/01.html` through `records/04.html`.

Extract the ZIP into a new folder, disconnect the network, and follow the [beginner walkthrough](WALKTHROUGH.md). Confirm the final answer is `flag{vembanad_git_left_open}`. Check the local organizer run sheet for the next human test.
