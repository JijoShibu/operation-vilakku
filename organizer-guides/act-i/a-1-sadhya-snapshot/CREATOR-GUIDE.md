# A-1 Sadhya Snapshot creator's guide

**Spoiler warning.** This guide contains the answers for the fictional offline challenge. [Download the published player ZIP](https://github.com/JijoShibu/operation-vilakku/releases/download/a1-v1.0.0/A-1-sadhya-snapshot.zip).

The instructions describe a local rebuild. Reference scripts, templates, verifiers and run sheets named below are available in the original organizer source folder. They are not part of this documentation package. Recreate them from the described build steps or use the local sources. A locally generated archive can have a different filename or checksum from the published release. The original release remains the baseline.

Organizer copy. Rebuild the fictional offline version in a fresh folder. The [current player brief (in the player ZIP)](https://github.com/JijoShibu/operation-vilakku/releases/download/a1-v1.0.0/A-1-sadhya-snapshot.zip) and its linked records show the finished layout.

## Build prerequisites

- **Build tools.** Python 3, Pillow, and a browser that can open local HTML.
- **Inputs.** For the reference photo, use the supplied source image and photo builder in the matching private bundle. Confirm the input revision with the maintainer before building.
- **Expected player output.** `A-1-sadhya-snapshot.zip`. Extract it and open `START-HERE.html` offline. Use the [player README](../../../challenges/act-i/a-1-sadhya-snapshot/README.md) for the approved release and SHA-256.

See [build dependencies](../../../docs/build-dependencies.md) for source access and verification.

## Start the build

Make an empty challenge folder with `player-files/` and `organizer-files/`. Put player pages and their assets in the first folder. Use UTF-8 for text files and relative links between pages. Use the organizer folder for recipes, answers, hints and test records.

1. Create an empty challenge folder with `player-files/` and `organizer-files/`. The player needs one local JPEG, a directory of fictional eateries, and a short brief.
2. Draw a sadhya meal on a banana leaf. The included `build_photo.py` (local reference file) draws it at 1440 × 1000 using Python, Pillow, and NumPy. An original illustration also works. Save as `sadya.jpg` and use only fictional case metadata.
3. Add north latitude 8° 30′ 26.64″ and east longitude 76° 58′ 22.80″ to the JPEG's EXIF GPS fields. Those values convert to 8.5074 N and 76.9730 E. Save an image description that mentions East Fort. Leave the venue name out of the JPEG.
4. Create `east-fort-directory.html` with six fictional entries. Assign the exact GPS pair to Ariya Nivaas Sadhya. Give at least one other entry the same latitude with different longitude and another the same longitude with different latitude.
5. Create `START-HERE.html` with a link to `sadya.jpg` and the directory. Ask for the fictional eatery and give the lowercase, underscore flag format. Keep the GPS clue for the organizer hint ladder.
6. Read the built JPEG with a local metadata reader. Check that only one entry matches both values. Keep the original JPEG when making the ZIP so the metadata survives.

To generate the photo from the reference source, run this from the challenge folder with Pillow and NumPy already installed.

```powershell
python organizer-files/build_photo.py --output player-files/sadya.jpg
```

## Package the challenge

In a fresh folder, ZIP the contents of `player-files/` as `A-1-sadhya-snapshot.zip`. Put `START-HERE.html` at the ZIP root. The player inventory is `START-HERE.html`, `sadya.jpg`, and `east-fort-directory.html`.

Extract the ZIP into a new folder, disconnect the network, and follow the [beginner walkthrough](WALKTHROUGH.md). Confirm the final answer is `flag{ariya_nivaas_sadhya}`. Check the local organizer run sheet for the next human test.
