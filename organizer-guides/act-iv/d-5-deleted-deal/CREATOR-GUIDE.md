# D-5 The Deleted Deal · Creator’s guide

**Spoiler warning.** This guide contains the answers for the fictional offline challenge. [Download the published player ZIP](https://github.com/JijoShibu/operation-vilakku/releases/download/d5-v1.0.0/D-5-deleted-deal.zip).

The instructions describe a local rebuild. Reference scripts, templates, verifiers and run sheets named below are available in the original organizer source folder. They are not part of this documentation package. Recreate them from the described build steps or use the local sources. A locally generated archive can have a different filename or checksum from the published release. The original release remains the baseline.

**Organizer copy. The build source and verifier contain the flag.**

D-5 is the last case in Act IV. It connects D-4’s outbound batch **NZ04-005** to an agreed price and an encrypted channel that leads into Act V. The evidence is a new SQLite database populated with invented chat records. It requires Python 3 with the standard **sqlite3** module to build.

## Build prerequisites

- **Build tools.** Python 3 with its standard SQLite module, a browser and a ZIP tool that opens nested archives.
- **Inputs.** Use the matching source bundle and keep the exported evidence together when packaging. Confirm the input revision with the maintainer before building.
- **Expected player output.** `D-5-deleted-deal.zip`. Extract it and open `START-HERE.html` offline. Use the [player README](../../../challenges/act-iv/d-5-deleted-deal/README.md) for the approved release and SHA-256.

See [build dependencies](../../../docs/build-dependencies.md) for source access and verification.

## 1. Set up the sources and output

1. Create a challenge folder with an **organizer-files** subfolder.
2. Put `build.py` (local reference file), `verify.py` (local reference file) and the `brief.html` (local reference file) in **organizer-files**. The build script contains the complete schema and fixture data.
3. Run the build into a scratch folder when comparing releases. The output includes **player-files** and the player ZIP.

Use a fresh `scratch-build` folder for this check. The local build may use a test filename. The published player ZIP is `D-5-deleted-deal.zip`.

```powershell
python ./organizer-files/build.py --out ./scratch-build
$zips = @(Get-ChildItem -LiteralPath ./scratch-build -File -Filter '*.zip')
if ($zips.Count -ne 1) { throw 'Expected one player ZIP in scratch-build.' }
python ./organizer-files/verify.py $zips[0].FullName
```

Omit **--out** to build in the challenge folder. A rebuild can produce different WAL salts, checksums and ZIP hashes. Keep the published package and update its organizer run sheet if you replace it. The delivered package was built and verified with SQLite 3.53.1.

## 2. Build the baseline database

1. Make a fresh temporary folder and connect to a new **messages.db** with Python’s SQLite module.
2. Before creating tables, set the page size to **4096** and enable **WAL** mode. Set **wal_autocheckpoint=0** so SQLite keeps the pending page history. Set **secure_delete=OFF** on this fixture connection so text can remain on the page after a delete. Enable foreign-key checks.
3. Create **contacts**, **conversations**, and **messages** with the **SCHEMA** in **build.py**. Use integers for IDs and plain text for fictional aliases, timestamps and chat bodies. All timestamps in the chat use IST.
4. Insert the five contacts, the four conversations, and the 24 baseline messages. Message **220** establishes the link to batch **NZ04-005**.
5. Commit the baseline, then run **PRAGMA wal_checkpoint(TRUNCATE)**. This writes the baseline to **messages.db** and starts the WAL history for the exercise from an empty log.

## 3. Create and capture the deleted record

1. Insert the seven **RECENT** rows in one transaction. Put the handoff in message **232** with the batch ID, fictional buyer, meeting, price, channel, and **`flag{deleted_row_not_gone}`** at the end. The surrounding rows include two benign deleted notes and four messages that stay in the current view.
2. Commit the insertion. Execute **DELETE FROM messages WHERE id IN (231, 232, 233)** and commit again. This gives the messages table page an earlier committed version and a later committed version.
3. While the writer is still open, copy the bytes of **messages.db** and **messages.db-wal**. SQLite can checkpoint on close, so use the capture location in **build.py**. The temporary index file **messages.db-shm** is recreated by SQLite when needed on a writable working copy.
4. The expected release layout is two committed WAL frames for page 6. The older page references row 232. The newer page has no live cell for that row, but a freeblock on it still contains its text. If fixture edits change the page layout, rerun the verifier and check the offsets and counts in the walkthrough. Keep enough of the older intact row and the two benign deletions for the investigation.

## 4. Package and validate

1. Put **messages.db** and **messages.db-wal** side by side at the root of **chat_app_data.zip**. Put that archive and **START-HERE.html** at the root of the outer player ZIP.
2. Run **verify.py** against that exact player ZIP. It tests both archives, compares full and first-commit snapshots through SQLite, and confirms that the recovered text in the current page is in a freeblock. It prints hashes for the ZIP and evidence.
3. Extract the outer ZIP with a normal archive utility. Open the brief locally and confirm the browser reader can recover the handoff without a connection. Replay the CLI command in the walkthrough against the extracted WAL.
4. Give a fresh tester only the outer ZIP and use the local organizer run sheet. Check whether their response explains the recovered meeting and price.
5. When event-platform validation is authorized, use the playbook’s draft dynamic score of **500 initial, 300 minimum**. Set the flag to case-insensitive and the hint costs to **50, 75, and 100**. Download the attachment back, compare its SHA-256 and open both archive layers before marking the release ready.
