# E-1 The Poetry Circle, Again

**Spoiler warning.** This guide contains the answers for the fictional offline challenge. [Download the published player ZIP](https://github.com/JijoShibu/operation-vilakku/releases/download/e1-v1.0.0/E-1-poetry-circle-again.zip).

The instructions describe a local rebuild. Reference scripts, templates, verifiers and run sheets named below are available in the original organizer source folder. They are not part of this documentation package. Recreate them from the described build steps or use the local sources. A locally generated archive can have a different filename or checksum from the published release. The original release remains the baseline.

**Organizer guide. Contains build inputs and spoilers.**

## Build prerequisites

- **Build tools.** Python 3 and a browser with JavaScript enabled for local pages.
- **Inputs.** Use the reference text and browser assets from the matching source bundle. Confirm the input revision with the maintainer before building.
- **Expected player output.** `E-1-poetry-circle-again.zip`. Extract it and open `START-HERE.html` offline. Use the [player README](../../../challenges/act-v/e-1-poetry-circle-again/README.md) for the approved release and SHA-256.

See [build dependencies](../../../docs/build-dependencies.md) for source access and verification.

## Create it from scratch

1. **Give the puzzle one job.** The player should read a short Vigenère message and find what the buyer expects to receive. Use the fictional Lantern Verse channel as the link to the first intercept and the Act IV handoff. Write the brief so a player can start here without playing any earlier challenge.
2. **Create the date evidence.** Write a fictional archive card with three Kollavarsham dates for different events. Mark **7 Kanni 1201** as the channel’s founding night and write an in-character note saying to use the founding date’s month exactly as written. The two other entries add choices with clear labels. No calendar conversion is needed.
3. **Write the plaintext.** Create an organizer-only `plaintext.txt` using ASCII. Write four short lines that mention the delivery and give one detail the tester can explain. Put `flag{kollavarsham_key_found}` on a separate last line. This build names the household meter bundle and keeps the rest of the finale for later challenges.
4. **Encrypt the entire file.** Set `KEY = "KANNI"` in `build.py`. Use standard Vigenère with A = 0 through Z = 25. For each plaintext letter, add the current key letter’s number and take the result modulo 26. Keep the original case, punctuation and spacing. Advance the repeating key only when a letter is encrypted. Apply the same rule to the letters inside the flag.
5. **Write the player page.** In `brief.html`, explain the objective, include the archive card, and link to the adjacent `verse.txt`. Put the optional decoder below the evidence. It should accept any alphabetic keyword, run in the browser, and show decoded text without checking a built-in answer. Keep styles and scripts in the HTML file.
6. **Package the two files.** Run these commands from the E-1 challenge folder with an available Python 3 executable. The build copies the brief to `player-files/START-HERE.html`, generates `player-files/verse.txt`, and writes the ZIP beside `player-files/`. The command takes no network dependencies.

   ```powershell
   python ./organizer-files/build.py
   python ./organizer-files/verify.py
   ```

   If your installed interpreter is named `py` or `python3`, substitute that command. To test changes in a separate folder, run `build.py --out ./review` and `verify.py --pack-root ./review`.

7. **Replay from the ZIP.** Extract it into a fresh folder and open the brief offline. Try the two other months, then the founding month. Check that the correct output contains the delivery detail and exact flag, and that the wrong keys produce no clear solution. Compare the whole decoded output with `plaintext.txt`. Check the brief at a narrow width and test the decoder using a keyboard.
8. **Prepare the blind session.** Compare the ZIP hash with the local organizer run sheet. Give the tester only the ZIP, record hint use and solve time, and check their explanation against the [walkthrough](WALKTHROUGH.md). The target is 10–15 minutes. With the self-contained clue and optional decoder, testers may finish sooner.
9. **Record the draft event settings.** Use the Cryptography category, dynamic scoring from 250 to 100, and hint costs of 25, 50 and 75. The playbook calls for case-insensitive flag matching. Event-platform validation is a separate pending step.

## Edit and rebuild

- If you change the founding month, update the archive card, the build key, the verifier’s expected key and decoys, and the organizer guides together.
- If you change the verse, verify the flag and delivery detail again. Update the walkthrough and the expected delivery line in the verifier if needed.
- Record the new file hashes and redo the blind-playtest preflight after any rebuild intended for players.
