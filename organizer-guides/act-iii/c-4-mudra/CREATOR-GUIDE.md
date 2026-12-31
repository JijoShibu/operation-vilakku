# C-4 Mudra creator’s guide

**Spoiler warning.** This guide contains the answers for the fictional offline challenge. [Download the published player ZIP](https://github.com/JijoShibu/operation-vilakku/releases/download/c4-v1.0.0/C-4-mudra.zip).

The instructions describe a local rebuild. Reference scripts, templates, verifiers and run sheets named below are available in the original organizer source folder. They are not part of this documentation package. Recreate them from the described build steps or use the local sources. A locally generated archive can have a different filename or checksum from the published release. The original release remains the baseline.

Organizer copy with the answer and build instructions.

## Build prerequisites

- **Build tools.** Python 3.8 or newer and Clang/LLD with x86-64 ELF support. The reference used Clang 19.0.1.
- **Inputs.** Use the matching build inputs and have x86-64 Linux or WSL available for the optional player checker. Confirm the input revision with the maintainer before building.
- **Expected player output.** `C-4-mudra.zip`. Extract it and open `START-HERE.html` offline. Use the [player README](../../../challenges/act-iii/c-4-mudra/README.md) for the approved release and SHA-256.

See [build dependencies](../../../docs/build-dependencies.md) for source access and verification.

## 1. Set up the case

Write a short brief and a separate preservation note for Deepam Power’s held Field Licence 3.4.1 rollout. Use DP-284, channel Kurinji, case MR-04, and the FR-18 review from C-3. Mudra was saved at 05:52 IST on 1 July 2026, before the planned 06:00 rollout. Make the brief standalone so players can start here. Record the preserved library as a companion from the wider evidence bundle.

The library checks a fictional evidence label in `marker:handoff` form. Use `mudra_xor_unfolded:KLR-07`. The marker yields `flag{mudra_xor_unfolded}`. `KLR-07` is a fictional evidence ID available for C-5. Include the ID separately in C-5’s case notes if the next challenge needs to work on its own.

## 2. Generate the comparison table

Use an initial key of `0x5a`. The first operation, called Pataka in the design notes, XORs the input byte with the key and adds `0x31`. The next operation, Mudrakhya, rolls the key using the encoded byte and `0x17`. Both operations wrap at 256. Run the following with Python 3 and paste the output into the `target` array in `mudra.c` (local reference file).

```python
label = b"mudra_xor_unfolded:KLR-07"
key = 0x5a
target = []
for byte in label:
    encoded = ((byte ^ key) + 0x31) & 0xff
    target.append(encoded)
    key = (key + encoded + 0x17) & 0xff
print(", ".join(f"0x{byte:02x}" for byte in target))
```

## 3. Write the library and optional checker

1. In C, define `int check(const unsigned char *input, size_t length)`. Reject a null pointer or a length that differs from the target table size.
2. In one loop, compute the encoded byte, compare it with the target byte, and update the key. Return 0 at the first mismatch and 1 after the full match. Use unsigned byte arithmetic so the wrap rule is explicit.
3. Export `check` and keep the rest private. The library performs only the comparison. It has no constructors or external runtime dependencies.
4. Use Python's standard `ctypes` module for `try_mudra.py` (in the player ZIP). Load the adjacent library and pass an ASCII label and its byte count to `check`. Return exit code 0 for a match, 1 for a mismatch, and 2 for invalid usage.
5. Add the HTML brief, the case note, and the local stylesheet to `player-files`. Tell the player how to format the result and leave the byte math for the investigation.

## 4. Build the pack locally

You need Python 3.8 or later, Clang, and LLD with x86-64 ELF support. The organizer build used Clang 19.0.1 and LLD from Android NDK 28.2.13676358 on Windows. Use `llvm-readelf` from the same toolchain for the format checks.

From the `17-mudra` folder in PowerShell, set the paths to your installed tools:

```powershell
$llvm = Join-Path $env:LOCALAPPDATA 'Android/Sdk/ndk/28.2.13676358/toolchains/llvm/prebuilt/windows-x86_64/bin'  # Adjust if installed elsewhere
python ./organizer-files/build.py --llvm $llvm
python ./organizer-files/verify.py --readelf "$llvm/llvm-readelf.exe"
```

With a regular Python install, use `python` to run those scripts directly. `build.py` (local reference file) compiles the source for `x86_64-linux-gnu` with position-independent code, links it as a stripped shared object, and writes the five player files to the ZIP. Use the same tool versions and player files when comparing checksums.

## 5. Recheck from the player side

1. Read the ZIP with `verify.py` (local reference file). It compares its five entries with the loose files, checks archive integrity, and looks for the raw answer and handoff ID. The ELF check confirms the file has one exported function, no imported libraries, and a non-executable stack.
2. In x86-64 Linux or WSL, change to the `17-mudra` folder and run `python3 organizer-files/verify.py --runtime`. This extracts a clean ZIP and checks acceptance, rejection, all single-byte changes, and the supplied checker’s exit codes.
3. Extract a clean player ZIP. Open the brief and record in an offline browser, inspect the library with objdump, and recover the label with `solve.py` (local reference file). If upstream tool versions change, check the listing locations in the [walkthrough](WALKTHROUGH.md).
4. Follow the local organizer run sheet. Target 40–60 minutes for a player with basic disassembly experience. Keep setup time separate.

## 6. Record the planned event settings

Use category Reverse Engineering and difficulty Medium. Draft dynamic scoring is 500 down to 300, with hints costing 50, 75, and 100. The planned flag comparison is case-insensitive. The local label checker uses exact ASCII bytes. A future CTFd check must confirm the upload, flag comparison, and hint costs against an approved instance.
