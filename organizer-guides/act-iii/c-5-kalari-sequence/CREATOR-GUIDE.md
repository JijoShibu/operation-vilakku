# C-5 The Kalari Sequence creator’s guide

**Spoiler warning.** This guide contains the answers for the fictional offline challenge. [Download the published player ZIP](https://github.com/JijoShibu/operation-vilakku/releases/download/c5-v1.0.0/C-5-kalari-sequence.zip).

The instructions describe a local rebuild. Reference scripts, templates, verifiers and run sheets named below are available in the original organizer source folder. They are not part of this documentation package. Recreate them from the described build steps or use the local sources. A locally generated archive can have a different filename or checksum from the published release. The original release remains the baseline.

Organizer copy with the build design and answer.

## Build prerequisites

- **Build tools.** Python 3.8 or newer and Clang/LLD with x86-64 ELF support. The reference used Clang 19.0.1.
- **Inputs.** Use the matching build inputs and have x86-64 Linux or WSL available to check the optional tool. Confirm the input revision with the maintainer before building.
- **Expected player output.** `C-5-kalari-sequence.zip`. Extract it and open `START-HERE.html` offline. Use the [player README](../../../challenges/act-iii/c-5-kalari-sequence/README.md) for the approved release and SHA-256.

See [build dependencies](../../../docs/build-dependencies.md) for source access and verification.

## 1. Set the case and choose the answers

Use preservation ID KLR-07, the evidence handoff from C-4 Mudra. Save the two Kalari files at 05:57 IST on 1 July 2026 under MR-04, before the held Deepam DP-284 rollout. Give players that context in the case note so they can begin here. Frame the result as verification of a fictional rehearsal.

Choose a 20-character sequence from A–Z and 0–9. This build uses `TR6Q8NP4W2X7K9HM5J3C` and awards `flag{kalari_vm_sequence_disarmed}`. Keep both values in organizer materials. Put only the expected input format in the player note.

## 2. Design the instruction format

Start the bytecode file with the four bytes `4b 4c 52 01`, or `KLR` followed by version 1. Use one byte for the opcode and one for its operand, except for the final one-byte FINISH.

| Opcode | Action | Operand |
| --- | --- | --- |
| `0x2d` STEP | Load a candidate byte into the accumulator. | Index 0–19 |
| `0x57` TURN | XOR the accumulator with a candidate byte. | Index 0–19 |
| `0x6b` ADVANCE | Add a byte, keeping the low eight bits. | Byte value |
| `0x91` CIRCLE | Rotate the eight-bit accumulator left. | Count 1–7 |
| `0xc4` HOLD | Compare the byte to the expected value and retain the result. | Expected value |
| `0xf2` FINISH | End after exactly 20 checks and at the end of the file. | None |

Use a permutation of indices 0 through 19. In `build.py` (local reference file) the first two are 7 and 14. For each index write a STEP, optionally a TURN, then ADVANCE, CIRCLE, and HOLD. Skip TURN for the first check. Each later TURN names the previous check’s index. That gives the player a known byte to use when reversing the next check. Work the arithmetic forward using the intended input to fill the HOLD operands.

For check number `i` starting at 0, use addition `(0x2b + 29*i) & 0xff` and rotation `(3*i + 2) % 7 + 1`. Write one FINISH byte after the 20 checks. This gives a 203-byte file. Each check assigns one new index uniquely because its addition and rotation can be undone and the previous candidate byte is already known.

## 3. Write a bounded interpreter

Use the reference `kalari.c` (local reference file) and `start.S` (local reference file) as a guide:

1. Validate one 20-character command-line argument. Reject other lengths and characters outside A–Z and 0–9.
2. Read the fixed filename `sequence.bin` from the current folder. Read at most 257 bytes and reject programs longer than 256 bytes. Check the header before reading any instruction.
3. For each opcode, read only its documented operands. Check input indices and rotation lengths. Keep one byte for the accumulator and track the count and result of comparisons. Reject unknown opcodes, missing operands, missing FINISH, and bytes after FINISH.
4. Return exit code 0 for a match, 1 for a mismatch, 2 for invalid usage, and 3 for a missing or invalid bytecode file.
5. To generate the flag mask, XOR each flag body byte with `sequence[i % 20]` and `(0x39 + 0x13*i) & 0xff`. Generate the mask header during the build. Undo those two XORs after a match and wrap the result in `flag{…}`. A player can also derive the flag from the files by reading the success loop.

The x86-64 Linux entry point uses the standard process arguments. The executable reads only the fixed local data file and writes its result to the terminal. The instruction set performs byte math on the supplied candidate and has no I/O or jumping operations.

## 4. Build the exact release

Use Python 3.8 or later and a local Clang/LLD toolchain with x86-64 ELF support. This pack was built on Windows with Clang 19.0.1 and LLD from Android NDK 28.2.13676358. From the `18-kalari-sequence` directory in PowerShell:

```powershell
$llvm = Join-Path $env:LOCALAPPDATA 'Android/Sdk/ndk/28.2.13676358/toolchains/llvm/prebuilt/windows-x86_64/bin'  # Adjust if installed elsewhere
python ./organizer-files/build.py --llvm $llvm
python ./organizer-files/verify.py --readelf "$llvm/llvm-readelf.exe"
```

With a regular Python installation, call `python` directly. The build generates the bytecode and mask, compiles and strips the static executable, and makes a deterministic ZIP of exactly five player files. Add the HTML brief, preservation note and local stylesheet before running the build. Keep the source, solver and organizer notes outside the player folder.

## 5. Validate and run the blind playtest

1. Read the ZIP with `verify.py` (local reference file) and check the pack contents, checksum, ELF format, and absence of the cleartext sequence and flag in bundled evidence.
2. On x86-64 Linux or WSL, run `python3 organizer-files/verify.py --runtime` from the case folder. The verifier extracts the ZIP to a temporary folder and tests the accept and reject paths.
3. Apply the [walkthrough](WALKTHROUGH.md) to a fresh extraction and check the result against `solve.py` (local reference file). Use `--listing` to show the mapped bytecode, and `--elf` for the static flag. Recheck the walkthrough’s addresses and flag mask file offset if the link layout changes.
4. Follow the local organizer run sheet. The planned solve time is 60–90 minutes for a player with prior disassembly experience.
5. For the event, set category Reverse Engineering and difficulty Medium. Draft dynamic scoring starts at 500 and falls to 300. Hint costs are 50, 75, and 100. The planned scoreboard flag comparison is case-insensitive. Confirm the settings on the event platform during validation.
