# D-1 The Family Group Forward · Creator's guide

**Spoiler warning.** This guide contains the answers for the fictional offline challenge. [Download the published player ZIP](https://github.com/JijoShibu/operation-vilakku/releases/download/d1-v1.0.0/D-1-family-group-forward.zip).

The instructions describe a local rebuild. Reference scripts, templates, verifiers and run sheets named below are available in the original organizer source folder. They are not part of this documentation package. Recreate them from the described build steps or use the local sources. A locally generated archive can have a different filename or checksum from the published release. The original release remains the baseline.

Organizer copy. See the [beginner walkthrough](WALKTHROUGH.md) for the flag and the local organizer run sheet for scoring, hints, and the blind test.

## Build prerequisites

- **Build tools.** Python 3 with Pillow and a browser. The reference used Pillow 13.0.0.
- **Inputs.** Keep the original font files with the source bundle so generated evidence images use the reference layout. Confirm the input revision with the maintainer before building.
- **Expected player output.** `D-1-family-group-forward.zip`. Extract it and open `START-HERE.html` offline. Use the [player README](../../../challenges/act-iv/d-1-family-group-forward/README.md) for the approved release and SHA-256.

See [build dependencies](../../../docs/build-dependencies.md) for source access and verification.

## 1. Lay out the challenge

Use Act IV exhibit NZ-01 to show what the reopened case found six weeks after the rollout stopped. The exercise teaches how a viewer and an archive tool can interpret different parts of the same local file. A new player can solve it without earlier flags or credentials.

Create `player-files/START-HERE.html` and `organizer-files/` under a new challenge folder. The player's brief should point to `pooram_wishes.jpg` and mention the file-size clue. Keep extraction steps and answer notes in `organizer-files/`.

## 2. Create the visible JPEG

Install or use an already available Python 3 with Pillow. For an offline rebuild, have Pillow and the fonts available before you disconnect. The reference build used Pillow 13.0.0 and the Windows font files `georgiab.ttf`, `arialbd.ttf`, and `arial.ttf`. A different machine needs lawful access to matching copies if reproducing the release byte for byte.

Use the `jpeg_artwork()` function in `build.py` (local reference file) or draw your own 800 × 520 greeting. The reference artwork uses a teal background, gold border, three festival parasols, and lamps. The generator draws every element locally with Pillow. Save an optimized JPEG with the release settings of quality 77 and 4:2:0 subsampling. Open it once in a regular viewer. Check that it ends with the JPEG end marker `FF D9` and carries no EXIF metadata.

## 3. Write the synthetic evidence

Use `ration_list()` in `build.py` (local reference file), or create `ration_list.csv` in your private staging folder. Write the exhibit label and the fictional-data note on the first two lines, the answer as a comment on the third, and then the CSV column headings.

The reference generator creates 3,456 rows with `TRAIN-` references, `Demo Household` labels, four fictional sector suffixes and household sizes 2–6. It derives each reference from the loop index, so it works without any external dataset. Use UTF-8 text with LF line endings. The compressed CSV should be large enough to make the final evidence about twice the size of the original greeting.

## 4. Assemble the exhibit and package

Compress the CSV as the single entry in a standard ZIP using DEFLATE. Append the ZIP bytes to the end of the complete JPEG. You can do this by reading both byte sequences and writing them in order.

```python
from pathlib import Path

base = Path("greeting.jpg").read_bytes()
archive = Path("payload.zip").read_bytes()
Path("pooram_wishes.jpg").write_bytes(base + archive)
```

Keep `greeting.jpg` and `payload.zip` in private staging if you create them as separate files. The reference generator assembles both in memory. Package just `START-HERE.html` and `pooram_wishes.jpg` at the root of the player ZIP.

To recreate this exact challenge from the supplied source, open a terminal in `19-family-group-forward` and run the following commands. Add `--font-dir <folder>` when the fonts live outside `C:\Windows\Fonts`. Use `--output <other-folder>` to rebuild without replacing the release.

```powershell
python .\organizer-files\build.py
python .\organizer-files\verify.py
```

## 5. Verify the output from a clean extraction

1. Open the two-file player ZIP, extract it to a fresh folder, disconnect, and open the brief. Follow the evidence link. The photo must appear, and keyboard focus must be visible.
2. List the evidence with `tar.exe -tf pooram_wishes.jpg` or `7z l -tzip pooram_wishes.jpg`. Check the ZIP boundary with the verifier. Recover the CSV both by opening the combined file and by extracting the carved ZIP. The release values are `51,479` bytes to the ZIP boundary and `107,625` bytes overall.
3. Confirm the first recovered comment is the right exhibit, the third comment has the only flag, and the body contains only demo table data. The outer ZIP should have no organizer files or loose CSV.
4. Rebuild into a different folder and compare SHA-256 hashes. For future event-platform validation, upload only after authorization. Download as a player, compare the ZIP and original JPEG hashes, restore the files from that download, and repeat the solve. Test the accepted flag and one wrong submission. The planned flag match is case-insensitive.

See local organizer run sheet for the release checksums and tester log.
