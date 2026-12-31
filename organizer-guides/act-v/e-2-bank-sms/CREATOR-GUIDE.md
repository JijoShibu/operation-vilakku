# E-2 The Bank SMS

**Spoiler warning.** This guide contains the answers for the fictional offline challenge. [Download the published player ZIP](https://github.com/JijoShibu/operation-vilakku/releases/download/e2-v1.0.0/E-2-bank-sms.zip).

The instructions describe a local rebuild. Reference scripts, templates, verifiers and run sheets named below are available in the original organizer source folder. They are not part of this documentation package. Recreate them from the described build steps or use the local sources. A locally generated archive can have a different filename or checksum from the published release. The original release remains the baseline.

**Organizer guide. Contains build inputs and spoilers.**

## Build prerequisites

- **Build tools.** Python 3 and a browser with JavaScript enabled for local pages.
- **Inputs.** Use the matching fictional bank evidence and text pages from the offline edition. Confirm the input revision with the maintainer before building.
- **Expected player output.** `E-2-bank-sms.zip`. Extract it and open `START-HERE.html` offline. Use the [player README](../../../challenges/act-v/e-2-bank-sms/README.md) for the approved release and SHA-256.

See [build dependencies](../../../docs/build-dependencies.md) for source access and verification.

## Create it from scratch

1. **Write an inert archive extract.** Create a fictional bank and a short account notice. Record the host, path and query fields as separate lines in `sms_blob.txt`. Use a defanged example host such as `emberbank[.]invalid`. Keep the notice free of clickable URLs, personal information or requests for credentials.
2. **Write the hidden note.** In an organizer-only `plaintext.txt`, write a short fictional ledger instruction tied to the household meter bundle. Use **LAMP-17** as its label and add the receipt `flag{layers_of_lazy_encoding}` on the final line. Keep the plaintext in the organizer folder.
3. **Apply three encodings.** First encode the UTF-8 bytes as Base64. Render the resulting Base64 bytes as pairs of hex characters. Finally encode that hex text as Base32 and retain any final `=` padding. Put the resulting string on its own line under `track:`. The build script performs these steps using Python's standard library.
4. **Check the learning path.** A player should be able to recognize the outer Base32 alphabet and its padding, then see hex pairs, then see mixed-case Base64. Decoding proceeds **Base32 → Hex → Base64**. Recheck the clues after changing the note because the resulting padding can change.
5. **Write the offline brief.** Use `brief.html` to explain the task, link to `sms_blob.txt`, and offer a decoder that processes one selected format at a time. The generic decoder should display its result as text and keep working with the network disconnected.
6. **Build the two-file ZIP.** From the E-2 folder, run the commands below with an installed Python 3 interpreter. The build generates `player-files/START-HERE.html`, `player-files/sms_blob.txt`, and the ZIP beside `player-files/`.

   ```powershell
   python ./organizer-files/build.py
   python ./organizer-files/verify.py
   ```

   Use `py` or `python3` if that is how Python is installed. To review a new build separately, run `build.py --out ./review` followed by `verify.py --pack-root ./review`.

7. **Replay from a clean extract.** Open the ZIP in a fresh folder. Check that there are exactly two files and that the exhibit link opens. Use the browser decoder to peel all three layers. Try invalid input and a wrong format. Compare the result with the full plaintext and check that the page works with a keyboard and a narrow window.
8. **Prepare a blind session.** Record the final ZIP hash in the local organizer run sheet. Hand the tester only the player ZIP. Record their decode order, ledger label, receipt, time and hint use. The target is **8–12 minutes**.
9. **Record the draft event settings.** Use Cryptography, dynamic scoring from 250 to 100, and hint costs of 25, 50 and 75. The playbook specifies case-insensitive flag matching. Test the event setting when the platform is ready.
