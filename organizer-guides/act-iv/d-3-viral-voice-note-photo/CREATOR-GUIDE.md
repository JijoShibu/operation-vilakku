# D-3 The Viral Voice-Note Photo · Creator’s guide

**Spoiler warning.** This guide contains the answers for the fictional offline challenge. [Download the published player ZIP](https://github.com/JijoShibu/operation-vilakku/releases/download/d3-v1.0.0/D-3-viral-voice-note-photo.zip).

The instructions describe a local rebuild. Reference scripts, templates, verifiers and run sheets named below are available in the original organizer source folder. They are not part of this documentation package. Recreate them from the described build steps or use the local sources. A locally generated archive can have a different filename or checksum from the published release. The original release remains the baseline.

Organizer copy. Keep the sources, verification output and answer with the event team.

## Build prerequisites

- **Build tools.** Python 3.12, Pillow 13.0.0 and a browser for the local evidence.
- **Inputs.** Keep the matching image and font inputs with the source bundle. Confirm the input revision with the maintainer before building.
- **Expected player output.** `D-3-viral-voice-note-photo.zip`. Extract it and open `START-HERE.html` offline. Use the [player README](../../../challenges/act-iv/d-3-viral-voice-note-photo/README.md) for the approved release and SHA-256.

See [build dependencies](../../../docs/build-dependencies.md) for source access and verification.

## Build inputs

- `build.py` creates the original illustration, the fixed case evidence, and the final ZIP.
- `brief.html` is the player brief and browser-based pixel reader. The same file becomes `START-HERE.html` in the ZIP.
- `verify.py` checks the ZIP payload and recovers the answer independently.
- Reference build used Python 3.12 and Pillow 13.0.0. Use a local environment with Pillow already installed. Only the organizer needs these tools.

## Recreate the challenge

1. Create a challenge folder with an `organizer-files` subfolder and place the three build inputs there. Run commands from the challenge folder.
2. Read the case brief. The clue is a fictional note for exhibit NZ-03 about filing a paper lamp sketch. The shrine has no real-world location and the brief uses no live accounts or services.
3. Review `draw_shrine()`. It paints a 960 × 620 RGB scene with a sky gradient, hill layers, palms, a two-tier roof, steps and lamps. A fixed random seed gives the art identical grain on rebuild. The source uses no external image, font or download.
4. Review the fixture in `build_photo()`. The exercise uses the smallest bit in the green channel, starting at the top-left pixel and moving in rows. Eight bits form one ASCII byte, highest-value bit first. A zero byte ends the text. The original flag for this challenge is `flag{pixels_carry_secrets}`.
5. Build the package and check it locally.

   ```powershell
   python ./organizer-files/build.py
   python ./organizer-files/verify.py
   ```

   To test a clean rebuild without overwriting the release, use `--output ./scratch` with **both** commands and compare the resulting SHA-256 hashes. The build writes the two source copies into `player-files` and puts the ZIP next to that folder.

6. Extract the ZIP into a new folder. Open `START-HERE.html` with the browser offline. Load `ambalam.png`, try red bit 0, then switch to green bit 0 and recover the note. For the optional independent replay, use the [walkthrough](WALKTHROUGH.md). Inspect the desktop and narrow layouts and check that the page wraps the preview.
7. Check the local organizer run sheet for the exact ZIP and PNG checksums. Share the ZIP only. If the event platform is used later, compare both checksums after downloading the attachment and run the solve again with that copy.

## Release settings

| Setting | Draft |
| --- | --- |
| Category | Forensics |
| Difficulty | Easy |
| Target time | 12–18 minutes, to be checked in a human blind playtest |
| Score | Dynamic, 300 down to 100 |
| Hints | 25, 50 and 75 points |
| Flag | `flag{pixels_carry_secrets}` |
| Flag comparison | Case-insensitive on the event platform, as specified in the playbook |
| Player attachment | `D-3-viral-voice-note-photo.zip` |

The ZIP includes exactly `START-HERE.html` and `ambalam.png`. Keep the original PNG bytes for distribution. A screenshot or a resized copy can lose the embedded note.
