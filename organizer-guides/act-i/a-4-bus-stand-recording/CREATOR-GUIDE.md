# A-4 Bus Stand Recording creator's guide

**Spoiler warning.** This guide contains the answers for the fictional offline challenge. [Download the published player ZIP](https://github.com/JijoShibu/operation-vilakku/releases/download/a4-v1.0.0/A-4-bus-stand-recording.zip).

The instructions describe a local rebuild. Reference scripts, templates, verifiers and run sheets named below are available in the original organizer source folder. They are not part of this documentation package. Recreate them from the described build steps or use the local sources. A locally generated archive can have a different filename or checksum from the published release. The original release remains the baseline.

Organizer copy. Rebuild the fictional offline version in a fresh folder. The [current player brief (in the player ZIP)](https://github.com/JijoShibu/operation-vilakku/releases/download/a4-v1.0.0/A-4-bus-stand-recording.zip) and its linked records show the finished layout.

## Build prerequisites

- **Build tools.** Python 3 with Pillow, a browser, and an offline WAV viewer with a spectrogram display.
- **Inputs.** Keep the reference audio, timetable inputs and font files with the organizer's source bundle. Confirm the input revision with the maintainer before building.
- **Expected player output.** `A-4-bus-stand-recording.zip`. Extract it and open `START-HERE.html` offline. Use the [player README](../../../challenges/act-i/a-4-bus-stand-recording/README.md) for the approved release and SHA-256.

See [build dependencies](../../../docs/build-dependencies.md) for source access and verification.

## Start the build

Make an empty challenge folder with `player-files/` and `organizer-files/`. Put player pages and their assets in the first folder. Use UTF-8 for text files and relative links between pages. Use the organizer folder for recipes, answers, hints and test records.

1. Make a folder for `player-files/`, a `player-files/timetable/` subfolder, and a separate `organizer-files/`. Use Python, Pillow, and NumPy for the audio. The original organizer source folder contains the reference generator `generate_challenge.py`.
2. Draw `5B` as white letters on a black image. Convert image height to frequency from 7 to 15 kHz. Use columns to move through time and use pixel brightness for the strength of each tone. Center the text in the audio so it is visible around 3–9 seconds.
3. Mix those tones with synthetic road noise, a diesel rumble, and occasional horns. Save a 12-second mono WAV at 44,100 samples per second using 16-bit PCM. Avoid lossy compression so the high frequencies remain clear.
4. Create a local timetable with ten rows and a browser filter. Give route 5B the origin Kottayam and terminus Alappuzha. Include plausible other routes with distinct numbers. Match route numbers and place names. Add an empty element with `role="status"` below the search field and set its text to `No matching routes` when zero rows match. Clear the message when a row matches or the player clears the search field. An empty search should show all ten rows.
5. Write the spoiler-free brief under the title **Bus Stand Recording** with links to `busstand.wav` and `timetable/index.html`. Explain the flag pattern using placeholders. Leave the route, last stop, preview, and verification scripts in the organizer material.
6. Run the local verifier on the generated WAV. Inspect the preview and confirm that an independent timetable search gives Alappuzha. Check the exact WAV again after packaging.

From the challenge folder, run the reference generator and verifier with the dependencies in `requirements.txt` (local reference file) already available.

```powershell
python organizer-files/build/generate_challenge.py --text 5B --seed 5 --outdir organizer-files/dist
Copy-Item -LiteralPath 'organizer-files/dist/busstand.wav' -Destination 'player-files/busstand.wav'
python organizer-files/testkit/verify.py player-files/busstand.wav --spectrogram organizer-files/dist/busstand_spectro.png
```

Run these in a fresh build copy. A different font or library version can change the waveform bytes. Verify the rebuilt sound and spectrogram before using it.

## Package the challenge

In a fresh folder, ZIP the contents of `player-files/` as `A-4-bus-stand-recording.zip`. Put `START-HERE.html` at the ZIP root. The player inventory is `START-HERE.html`, `busstand.wav`, and `timetable/index.html`.

Extract the ZIP into a new folder, disconnect the network, and follow the [beginner walkthrough](WALKTHROUGH.md). Confirm the final answer is `flag{route_5b_alappuzha}`. Check the local organizer run sheet for the next human test.
