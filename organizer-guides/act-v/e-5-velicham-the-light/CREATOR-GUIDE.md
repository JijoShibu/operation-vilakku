# E-5 Velicham — The Light

**Spoiler warning.** This guide contains the answers for the fictional offline challenge. [Download the published player ZIP](https://github.com/JijoShibu/operation-vilakku/releases/download/e5-v1.0.0/E-5-velicham-the-light.zip).

The instructions describe a local rebuild. Reference scripts, templates, verifiers and run sheets named below are available in the original organizer source folder. They are not part of this documentation package. Recreate them from the described build steps or use the local sources. A locally generated archive can have a different filename or checksum from the published release. The original release remains the baseline.

**Organizer guide. Contains build inputs and spoilers.**

This offline adaptation follows the ending in the build playbook, pages 57–58, and keeps its original flag. The solve uses a review of repeated key settings and reconstruction of fictional saved evidence. The fictional buyer follows E-4. The finale works as a standalone challenge.

## Build prerequisites

- **Build tools.** Python 3, a browser and a ZIP tool.
- **Inputs.** Use the source bundle for the published offline edition and its fictional event records. Confirm the input revision with the maintainer before building.
- **Expected player output.** `E-5-velicham-the-light.zip`. Extract it and open `START-HERE.html` offline. Use the [player README](../../../challenges/act-v/e-5-velicham-the-light/README.md) for the approved release and SHA-256.

See [build dependencies](../../../docs/build-dependencies.md) for source access and verification.

## Create it from scratch

1. **Write the closing message.** Confirm **40,000 profiles** and name **Nireeksha Analytics** as the buyer of the household meter bundle. End with the way everyday bills, photos and meter readings were packaged and sold. Divide the message into three short statements. Divide the receipt into **Your life**, **was the**, and **product**.
2. **Set the archive rules.** Use batch **LAMP-17** and a freeze at **22:15 IST**, with all entries from one handoff day. Give each entry a record ID, time, batch, event, status, key label and starting counter. The labels in this puzzle identify a fixed key for the period of the evidence. Use **Sent** and **Acknowledged** as transmitted statuses.
3. **Create the matching pair and its decoys.** In `channel-register.txt`, write **VL-308** as an acknowledged delivery at **22:11**, and **VL-302** as a pricing entry sent at **21:46**, both using key label **K-31** and counter **072**. Add an older acknowledged delivery, a different event, a pending delivery, a delivery from another batch and a delivery after the freeze. Add earlier entries that match only one key setting, or that use both settings but have the wrong batch or Draft status. Add a later entry with both settings so solvers have to check the time. Use a blank line between records and one field per line.
4. **Create the reconstruction slips.** In `recovered-slips.txt`, label each record with `Delivery ID`, `Earlier ID`, `Strip`, `Message fragment` and `Receipt fragment`. Attach the correct fragments to **VL-308 / VL-302**, label them **1 of 3** through **3 of 3**, and file them out of order. Add complete alternative sets that each share one of the IDs with the correct set. Give each alternative a plausible summary and its own receipt words.
5. **Write the offline brief.** In `brief.html`, explain the scope, timing rule, two repeated settings, strip order and flag format. Link the two text files by name. Use the brief to ask for the IDs, buyer and count in a workshop or playtest. Keep the combined receipt and exact flag in the organizer notes.
6. **Build and verify.** Keep the three evidence source files and both scripts under `organizer-files/`. Run these commands from the E-5 folder with Python 3. The builder writes the spoiler-free ZIP and identical copies in `player-files/`.

   ```powershell
   python ./organizer-files/build.py
   python ./organizer-files/verify.py
   ```

   Use `py` or `python3` if that is how Python is installed. For a rebuild in a separate folder, use `--out ./review` and `--pack-root ./review`. No extra packages are required.

7. **Replay the case and prepare the blind test.** From a clean extraction, open the brief and both files offline. Verify that both slips IDs matter, the right three slips restore the whole message, and the literal flag is absent. Confirm that a repeat build matches the ZIP hash. Use the local organizer run sheet and set a provisional solve window of **15–25 minutes**.
8. **Record draft event settings.** The playbook lists Cryptography, dynamic scoring **500 to 300**, hint costs **50 / 75 / 100**, and case-insensitive flag matching. Review the scoring after a human blind test of the adapted solve. Check the ZIP attachment and flag setting during event-platform validation.
