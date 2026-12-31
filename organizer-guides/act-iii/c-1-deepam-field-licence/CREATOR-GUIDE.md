# C-1 Deepam Field Licence creator’s guide

**Spoiler warning.** This guide contains the answers for the fictional offline challenge. [Download the published player ZIP](https://github.com/JijoShibu/operation-vilakku/releases/download/c1-v1.0.0/C-1-deepam-field-licence.zip).

The instructions describe a local rebuild. Reference scripts, templates, verifiers and run sheets named below are available in the original organizer source folder. They are not part of this documentation package. Recreate them from the described build steps or use the local sources. A locally generated archive can have a different filename or checksum from the published release. The original release remains the baseline.

Organizer copy. Contains the rebuild steps, key, flag and build source references.

## Build prerequisites

- **Build tools.** An x86-64 Linux environment, GCC, binutils and Python 3. The browser is used for the local player brief.
- **Inputs.** Use the source bundle that matches the release tag and run the build from the working folder specified below. Confirm the input revision with the maintainer before building.
- **Expected player output.** `C-1-deepam-field-licence.zip`. Extract it and open `START-HERE.html` offline. Use the [player README](../../../challenges/act-iii/c-1-deepam-field-licence/README.md) for the approved release and SHA-256.

See [build dependencies](../../../docs/build-dependencies.md) for source access and verification.

## 1. Define the challenge

- **Lesson** · Read a named function in a small ELF binary, interpret a comparison, then validate the result locally.
- **Story** · Start Act III with bench sample `FL-06`, tied to Deepam Power’s held Field Licence package `DP-284 v3.4.1`. The release review slip leaves the district open for the analyst to determine.
- **Answer** · The exact key is `DP-TVM-6248`. The flag is `flag{TVM_district_key_ok}`. The sample’s district code is `TVM` for Thiruvananthapuram.
- **Suggested settings** · Easy, Reverse Engineering, 15–20 minutes, dynamic 250 to 100 points, three hints priced at 25, 50 and 75. The event playbook calls for case-insensitive flag scoring. The local checker matches the licence key exactly.

## 2. Create the folder structure

Create the following layout. `fieldtool` and the ZIP will be created by the build.

```text
14-deepam-field-licence/
├── player-files/
│   ├── START-HERE.html
│   ├── release-slip.html
│   └── assets/site.css
└── organizer-files/
    ├── src/fieldtool.c
    ├── src/start.S
    ├── build.sh
    └── verify.py
```

Use x86-64 Linux or x86-64 WSL for the build. Prepare GCC, GNU binutils, Bash and Python 3 before an offline event. Ghidra is optional for rebuilding and is the intended graphical solve tool. The [walkthrough](WALKTHROUGH.md) also documents the available binutils route.

## 3. Write the checker

1. Create `fieldtool.c` (local reference file). In `main`, require exactly one argument. Missing or extra arguments print the usage and return exit code `2`. An invalid key prints `Licence rejected.` on standard error and returns `1`.
2. Put the comparisons in a named `check_key` function. Require 11 characters. Match the prefix `DP-` at offset 0 and `TVM` at offset 3. Require a hyphen at offset 6. Parse the four ASCII digits at offset 7 and compare the number to `6248`. Comparing separate parts keeps the complete key out of the `strings` output.
3. In the success branch, print `Licence accepted.` followed by the decoded flag and return `0`. Store each flag byte, including its final newline, XORed with `0x5a`. Reverse that operation into a fixed-length buffer before writing it to the terminal. This makes the flag a reward for inspecting the logic instead of a plaintext string in the artifact. To regenerate the byte values, use the short Python command below and replace the `encoded` array with the result.
4. Create `start.S` (local reference file) to pass Linux’s initial `argc` and `argv` to `main` and exit with its result. The checker uses the x86-64 Linux `write` call for standard output or standard error and `exit` to finish. It opens no files and uses no shared libraries or network calls.

```bash
python3 -c 'print(", ".join(f"0x{byte ^ 0x5a:02x}" for byte in b"flag{TVM_district_key_ok}\n"))'
```

## 4. Write the player material

1. Create [START-HERE.html (in the player ZIP)](https://github.com/JijoShibu/operation-vilakku/releases/download/c1-v1.0.0/C-1-deepam-field-licence.zip). Describe the held update and ask players to extract a licence key, run the local checker, submit the flag and name the district. Include the architecture and shell setup steps.
2. Create `release-slip.html` (in the player ZIP). List `FL-06`, package `DP-284 v3.4.1`, maintainer `Kurinji`, hold status, and the planned release of 1 July 2026 at 06:00 IST. Leave the sample district pending. Include the six district abbreviations and their names. Preserve the distinction between the bench sample and the earlier queue’s planned sites.
3. Copy the local `assets/site.css` from the matching published player pack into `player-files/assets/site.css`. Link the two pages with relative URLs. Keep the key, flag, source and solutions in organizer files.

## 5. Compile and package

From `14-deepam-field-licence/` in an x86-64 Linux terminal, run the supplied `build.sh` (local reference file).

```bash
bash organizer-files/build.sh
```

The script compiles the C and assembly at `-O0`, preserves symbols and links a standalone ELF. It copies the binary into `player-files` and creates the ZIP from a four-file list. The archive gives the ELF execute permission on Linux and lists `START-HERE.html` at its root. If an extractor drops execute permission, `chmod +x ./fieldtool` restores it. Toolchain versions can change the binary’s addresses or hash on rebuild.

## 6. Verify before sharing

Run these checks in a clean build folder with just one C-1 ZIP. The wildcard also matches the local test filename.

```bash
python3 organizer-files/verify.py
sha256sum C-1-deepam-field-licence*.zip
```

For the published ZIP `C-1-deepam-field-licence.zip`, run `sha256sum C-1-deepam-field-licence.zip` in your download folder. Compare the result with the [player README](../../../challenges/act-iii/c-1-deepam-field-licence/README.md). A rebuild can have a different hash.

The `verify.py` (local reference file) checks the ZIP against the player folder, checks ELF64 and x86-64 headers and named functions, checks for plaintext spoilers, and runs 13 CLI scenarios on a clean extraction. Independently inspect `check_key` using the [walkthrough](WALKTHROUGH.md), play the solve once from the ZIP, and open both HTML pages in a browser with networking disabled. Check that the slip link, return link, styling and keyboard focus work at both desktop and narrow widths.

If you edit the puzzle, update the key comparisons, encoded flag, district reference, verifier, walkthrough, hints and checksum together. Give a fresh tester only the player ZIP and record the result on the local organizer run sheet. Validate scoring and the download separately on the event platform when that work is scheduled.
