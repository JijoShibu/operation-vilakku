# E-3 The Command Key

**Organizer guide. Contains build inputs and spoilers.**

## Create it from scratch

1. **Write the fictional record.** Create an organizer-only ASCII file named `plaintext.txt`. Start it with `[handoff]` on the first line. Add short fields for the channel, household meter bundle, ledger label and drop address. Use the fictional case label **LAMP-17** and an inert value such as `ledger-drop[.]invalid`. Put `flag{xor_is_not_encryption}` in the receipt field.
2. **Choose one XOR byte.** This version uses `A7` in hex. Apply it to each plaintext byte. For example, the opening bracket `5B` becomes `FC`. Write the result as binary to `config.bin`. The build script does this with the Python standard library.
3. **Make the clue fair.** In `brief.html`, tell players that the archive format starts with `[handoff]` and give the ASCII value of its first byte. This gives them a known byte to pair with the first stored byte. Keep the answer byte and full handoff record in the organizer files.
4. **Provide an offline solve path.** Link the brief to `config.bin` and include an optional byte reader. The reader should show the first bytes of any selected local file, accept a user-supplied key byte, and display text without checking a built-in answer. The binary is an evidence file only. The archive needs no executable payload or network service.
5. **Build the player ZIP.** Run these commands from the E-3 folder with an installed Python 3 interpreter. The build puts only **START-HERE.html** and **config.bin** in the ZIP and writes identical copies under `player-files/`.

   ```powershell
   python ./organizer-files/build.py
   python ./organizer-files/verify.py
   ```

   Use `py` or `python3` if that is how Python is installed. To use a separate review folder, run `build.py --out ./review` followed by `verify.py --pack-root ./review`.

6. **Verify both solve paths.** Extract the ZIP into a fresh folder and use the browser to preview the bytes and apply the recovered key offline. Also run the 256-key loop from the [walkthrough](WALKTHROUGH.md). Both paths should recover the same record, and only one key should produce the expected header. Test an empty input and a wrong key, and check the narrow layout.
7. **Prepare the blind test.** Record the ZIP hash on the [run sheet](BLIND-PLAYTEST.md). Share only the ZIP and ask the tester how they found the key and what the record says. The intended time is **8–12 minutes**.
8. **Record the draft event settings.** Use the Cryptography category, dynamic scoring from 300 to 100, and hint costs of 25, 50 and 75. The playbook specifies case-insensitive flag matching. Check the event platform separately when it is ready.

If you change the key, update the walkthrough and rebuild. If you change the record’s opening, update the brief and the verifier’s expected header. Verify the full recovered text and refresh the hashes for the exact ZIP you hand to testers.
