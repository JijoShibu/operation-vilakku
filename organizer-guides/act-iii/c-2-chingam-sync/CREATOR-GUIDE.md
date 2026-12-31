# C-2 Chingam Sync creator’s guide

**Spoiler warning.** This guide contains the answers for the fictional offline challenge. [Download the published player ZIP](https://github.com/JijoShibu/operation-vilakku/releases/download/c2-v1.0.0/C-2-chingam-sync.zip).

The instructions describe a local rebuild. Reference scripts, templates, verifiers and run sheets named below are available in the original organizer source folder. They are not part of this documentation package. Recreate them from the described build steps or use the local sources. A locally generated archive can have a different filename or checksum from the published release. The original release remains the baseline.

Organizer copy. Includes the intended answer and references to the local build sources.

## Build prerequisites

- **Build tools.** CPython 3.10 and a browser for the local pages. The reference used CPython 3.10.11.
- **Inputs.** Use the source bundle matching the release tag, including the reference build and verification scripts. Confirm the input revision with the maintainer before building.
- **Expected player output.** `C-2-chingam-sync.zip`. Extract it and open `START-HERE.html` offline. Use the [player README](../../../challenges/act-iii/c-2-chingam-sync/README.md) for the approved release and SHA-256.

See [build dependencies](../../../docs/build-dependencies.md) for source access and verification.

## 1. Define the lesson and story

- **Lesson** · Use Python bytecode to reconstruct a value assembled from pieces, then use an issue and replay journal to show that it stayed in use past a planned replacement.
- **Story** · The Deepam Power team reviewing the held Field Licence update archived its monthly sync checker as fixture `CHS-19`. Its training receipt marker is the flag. The checker compares it locally and prints a result.
- **Answer** · `flag{pyc_token_never_rotated}`. Issue record `CS-101` and late accepted replay `CS-314` reference the same fixture and seal `SEAL-07`.
- **Suggested event settings** · Easy Reverse Engineering, 15–20 minutes, dynamic 300 to 100 points, with hint costs 25, 50 and 75. The playbook specifies case-insensitive event flag scoring. The local training fixture compares the marker exactly.

## 2. Prepare the folders and Python

Create the structure below. The build creates `sync-journal.html`, `chingam_sync.pyc` and the ZIP. Use CPython 3.10 for the build and Python checks. The shipped artifact was generated with CPython 3.10.11. The tools used by the build come from Python’s standard library.

```text
15-chingam-sync/
├── player-files/
│   ├── START-HERE.html
│   └── assets/site.css
└── organizer-files/
    ├── build.py
    ├── verify.py
    └── src/
        ├── chingam_sync.py
        └── sync-journal.template.html
```

## 3. Write the training fixture

1. Create `chingam_sync.py` (local reference file). In a named function `make_marker`, store `(rotated, pyc, never, token)` as four strings in a tuple.
2. Select them with indexes `1`, `3`, `2`, `0`, in that order. Join with an underscore. Put `flag` in a named variable and join it with the opening brace, body and closing brace. Keeping the parts and operations separate gives players visible bytecode instructions and avoids storing the complete marker as a literal.
3. Write `main` to take one argument and compare it to `make_marker()`. Print a message for the training fixture and return `0` for an exact match. Print a rejection and return `1` for an incorrect value. Print usage and return `2` for missing or extra arguments. Use only terminal input through the argument list and console output. There is no login, API, service or connection.

## 4. Write the local evidence

1. Make [START-HERE.html (in the player ZIP)](https://github.com/JijoShibu/operation-vilakku/releases/download/c2-v1.0.0/C-2-chingam-sync.zip) the entry page. Explain the review of the held update and ask players to submit the reconstructed receipt marker and cite the two relevant journal entries. State the bytecode version and the browser-only route.
2. Copy the `assets/site.css` from the matching published player pack into `player-files/assets/site.css`.
3. Create the `sync-journal.template.html` (local reference file). Describe the attachment `chingam_sync.pyc` and fixture `CHS-19`. A seal ID identifies one unchanged marker value. Add the following records and give all times in IST.

| Record | Date and time | Fixture | Seal | Outcome |
| --- | --- | --- | --- | --- |
| `CS-101` | 12 Jan 2025, 09:00 | `CHS-19` | `SEAL-07` | First issue recorded |
| `CS-204` | 1 Apr 2026, 00:00 | `CHS-19` | `SEAL-07` | Scheduled window closed without replacement |
| `CS-309` | 29 Jun 2026, 10:10 | `CHS-22` | `SEAL-12` | Replay accepted for another fixture |
| `CS-312` | 29 Jun 2026, 10:25 | `CHS-19` | `SEAL-07` | Archive opened without a replay |
| `CS-314` | 29 Jun 2026, 10:40 | `CHS-19` | `SEAL-07` | Replay accepted |

4. Put one `<!-- SAVED_BYTECODE_LISTING -->` slot in the journal’s expandable section. Use the compiler’s actual disassembly of `make_marker` there. This keeps the browser path available even where CPython 3.10 is unavailable. The listing contains the puzzle instructions without the assembled answer.

## 5. Compile and package

From `15-chingam-sync/`, run the `build.py` (local reference file) and `verify.py` (local reference file) with CPython 3.10. On Windows, use `py -3.10` if the launcher lists it, or invoke the installed 3.10 executable directly.

```bash
python3.10 organizer-files/build.py
python3.10 organizer-files/verify.py
```

On Windows, use the Python launcher to run CPython 3.10 from the challenge folder.

```powershell
py -3.10 .\organizer-files\build.py
py -3.10 .\organizer-files\verify.py
```

The build compiles the source with a hash-based `.pyc` header. It uses a relative filename in the compiled metadata so the author’s local path is omitted. It reads the named function from the compiled code, inserts its disassembly into the journal and creates a ZIP with `START-HERE.html`, `sync-journal.html`, `assets/site.css` and `chingam_sync.pyc`. Keep the source, organizer guides and verification scripts outside the ZIP.

## 6. Verify before sharing

1. Run the verifier on the final ZIP. It checks the file list, CRCs, the CPython version header, the match between the saved listing and the artifact, and eight command-line cases on a clean extraction.
2. Rebuild in a fresh folder with the same sources and Python. Compare the ZIP and `.pyc` checksums. Record the SHA-256 of the ZIP in the local organizer run sheet. A different Python or compression-library build can change archive bytes.
3. Open both pages with networking disabled. Use keyboard navigation to open the saved listing, and check the journal and listing at a narrow width. Confirm that the intended records and marker can be found from only the player ZIP.
4. Run a fresh blind test using the local organizer run sheet. Record whether the player used direct bytecode inspection or the saved listing. Validate the download and flag scoring separately when preparing the event platform.
