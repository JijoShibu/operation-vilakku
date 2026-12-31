# D-2 The Akshaya Centre Log · Creator’s guide

**Spoiler warning.** This guide contains the answers for the fictional offline challenge. [Download the published player ZIP](https://github.com/JijoShibu/operation-vilakku/releases/download/d2-v1.0.0/D-2-akshaya-centre-log.zip).

The instructions describe a local rebuild. Reference scripts, templates, verifiers and run sheets named below are available in the original organizer source folder. They are not part of this documentation package. Recreate them from the described build steps or use the local sources. A locally generated archive can have a different filename or checksum from the published release. The original release remains the baseline.

Organizer copy. See the [walkthrough](WALKTHROUGH.md) for the answer and the local organizer run sheet for hints, scoring, and checksums.

## Build prerequisites

- **Build tools.** Python 3, a browser and a text editor for the exported logs.
- **Inputs.** Use the reference log and evidence inputs from the organizer's source bundle. Confirm the input revision with the maintainer before building.
- **Expected player output.** `D-2-akshaya-centre-log.zip`. Extract it and open `START-HERE.html` offline. Use the [player README](../../../challenges/act-iv/d-2-akshaya-centre-log/README.md) for the approved release and SHA-256.

See [build dependencies](../../../docs/build-dependencies.md) for source access and verification.

## 1. Set up the challenge

Use Act IV exhibit NZ-02 to show a records export through a fictional e-service counter after the discovery in D-1. Give players the counter hours, time zone, log field meanings, and flag-format rule. Make it playable on its own.

Create `player-files/START-HERE.html` and `organizer-files/` under the challenge directory. Keep the generator, verification script, and answer in `organizer-files/`. The reference build needs Python 3 and its standard library. It starts no server.

## 2. Define the log format

Use one request per ASCII line with LF line endings. Write a documentation-range IP, two dashes, the local timestamp in brackets, the quoted request, the HTTP status, the response byte count, a quoted dash for the unused referrer, and the quoted user agent. End with `sid=... ref=...`.

A routine receipt line can look like this.

```text
192.0.2.40 - - [2026-06-01T10:20:00+05:30] "GET /desk/receipt HTTP/1.1" 200 3714 "-" "CounterBrowser/124.0" sid=S-200000 ref=DESK-81000
```

Keep the request protocol, field positions, and time-zone format consistent. The ninth space-separated field must remain the response byte count for the walkthrough’s Linux command. Use only invented client labels and session references. Leave personal details and response bodies out of the file.

## 3. Generate routine visits

In `build.py` (local reference file), `routine_entries()` creates 17 visits per day for 71 days starting on 1 June 2026. Give each visit four entries with the same IP, user agent, and session label. Put the activity between 09:00 and 18:00 IST. Rotate among renewals, water and electricity bills, and certificate requests. Include routine rejected form posts. Seed the random generator so a rebuild can recreate the released log.

## 4. Add decoys and the review session

Use `decoys()` to add two large public downloads during counter hours, a small after-hours status check, and four failed requests to retired paths. Put one public file above the target in the size ranking.

Use `review_session()` to add four entries with one session label and one unusual client label. At 02:14 IST on 18 July, record an ordinary history request, a denied attempt to export a household summary, a successful 2,849,276-byte response from the same path, and a second history request. Put the answer receipt only on the successful export. The brief tells players how to turn any receipt into the submission format. Storing the answer as a receipt keeps a literal search for `flag{` from skipping the log analysis.

## 5. Sort, build, and package

Merge the routine entries, decoys, and target session. Sort by local timestamp and write `access.log`. Package the log and the brief at the ZIP root. Keep an exhibit download in the HTML that points to the local file.

From the challenge folder, run these commands. Use `python3` or `py -3` for the launcher installed on your computer.

Use a fresh `review-build` folder for this check. The local build may use a test filename. The published player ZIP is `D-2-akshaya-centre-log.zip`.

```powershell
python .\organizer-files\build.py
python .\organizer-files\verify.py
python .\organizer-files\build.py --output .\review-build
$zips = @(Get-ChildItem -LiteralPath ./review-build -File -Filter '*.zip')
if ($zips.Count -ne 1) { throw 'Expected one player ZIP in review-build.' }
python ./organizer-files/verify.py $zips[0].FullName
```

## 6. Check the release candidate

1. Extract the candidate ZIP to a clean folder and disconnect. Open the brief and follow the log link. Check any displayed or downloaded copy against the original log.
2. Follow the walkthrough on both Windows and Linux. The size filter should show three candidates, with just one after hours. The session should show a denial followed by successful delivery.
3. Confirm that the ZIP holds only `START-HERE.html` and `access.log`. Compare the reference and independent-build hashes. The reference log is 4,839 lines, 654,464 bytes.
4. Run a human blind playtest and record how the tester narrows the log. During event-platform validation, compare checksums after downloading as a player and try the correct flag and one incorrect submission. The planned flag match is case-insensitive.
