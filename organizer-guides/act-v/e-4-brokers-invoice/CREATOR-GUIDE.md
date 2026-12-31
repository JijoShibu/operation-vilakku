# E-4 The Broker’s Invoice

**Spoiler warning.** This guide contains the answers for the fictional offline challenge. [Download the published player ZIP](https://github.com/JijoShibu/operation-vilakku/releases/download/e4-v1.0.0/E-4-brokers-invoice.zip).

The instructions describe a local rebuild. Reference scripts, templates, verifiers and run sheets named below are available in the original organizer source folder. They are not part of this documentation package. Recreate them from the described build steps or use the local sources. A locally generated archive can have a different filename or checksum from the published release. The original release remains the baseline.

**Organizer guide. Contains build inputs and spoilers.**

This offline adaptation keeps the buyer reveal, the order band and the original flag from the build playbook, pages 55–56. Players review a saved training register with small-number multiplication, then match two fields to a recovered invoice. All entries are fictional.

## Build prerequisites

- **Build tools.** Python 3, a browser and a ZIP tool.
- **Inputs.** Use the source bundle for the published offline edition and its fictional invoice evidence. Confirm the input revision with the maintainer before building.
- **Expected player output.** `E-4-brokers-invoice.zip`. Extract it and open `START-HERE.html` offline. Use the [player README](../../../challenges/act-v/e-4-brokers-invoice/README.md) for the approved release and SHA-256.

See [build dependencies](../../../docs/build-dependencies.md) for source access and verification.

## Create it from scratch

1. **Choose a handoff.** Write down batch **LAMP-17**, desk **Buyer**, status **Cleared**, and freeze **21:25 IST**. Choose **61** and **53** as the sample primes and multiply them to get **3233**. Use the product on the brief and the pair in the register.
2. **Create the register.** In `recovery-register.txt`, enter run **R-57** at **21:22 IST**, with the handoff details, primes, invoice reference **INV-214** and tray seal **S-19**. Write five similar records. Change one condition in each so that there is one reason to reject each record. Include a different batch, a Seller run, a pair with a different product, a Pending run and a later run.
3. **Create the invoice tray.** In `invoice-tray.txt`, make an entry with reference **INV-214** and seal **S-19**. Write **Nireeksha Analytics** as the buyer and **Tens of thousands of household meter profiles** as the order band. Set receipt lines A and B to **Small primes** and **big mistake**. Add a copy that shares the reference and a separate copy that shares the seal. Give each copy a distinct buyer and receipt. Use one field per line and a blank line between records in both text files.
4. **Write the offline brief.** In `brief.html`, give players the handoff details and the comparison rule. Link both text files using their relative names. Explain the receipt order and flag format. Use the brief to ask for the buyer, order band and run during a workshop or playtest. Keep the selected run, seal and exact flag in the organizer notes.
5. **Build the ZIP.** Keep the three source files beside `build.py` and `verify.py` in `organizer-files/`. Run the commands below from the E-4 folder with Python 3. The builder writes a ZIP and matching copies in `player-files/`.

   ```powershell
   python ./organizer-files/build.py
   python ./organizer-files/verify.py
   ```

   Use `py` or `python3` if that is how Python is installed. To rebuild in a review folder, pass `--out ./review` to the builder and `--pack-root ./review` to the verifier. No packages are required.

6. **Check the puzzle from a clean extraction.** Open the brief and its two links offline. Solve with a calculator and text search. Confirm that each register check removes a plausible alternative, and that the invoice reference and seal together select exactly one entry. Check the literal flag is absent from the ZIP. Compare a second build’s SHA-256 with the first.
7. **Prepare a human blind test.** Give the tester only the ZIP and use the local organizer run sheet. The initial target for the adapted puzzle is **12–18 minutes**. Record how the tester handled the cutoff, multiplication and repeated labels. Refresh the run sheet’s hashes after any change.
8. **Record draft event settings.** Use Cryptography with dynamic scoring **500 to 300** and hint costs **50 / 75 / 100** from the playbook. Recheck scoring after a human blind test because the solve method changed. The intended flag setting is case-insensitive. Verify it and the ZIP attachment during event-platform validation.
