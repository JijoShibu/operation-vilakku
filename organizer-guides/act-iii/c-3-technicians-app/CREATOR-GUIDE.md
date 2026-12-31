# Create C-3 The Technician’s App

**Spoiler warning.** This guide contains the answers for the fictional offline challenge. [Download the published player ZIP](https://github.com/JijoShibu/operation-vilakku/releases/download/c3-v1.0.0/C-3-technicians-app.zip).

The instructions describe a local rebuild. Reference scripts, templates, verifiers and run sheets named below are available in the original organizer source folder. They are not part of this documentation package. Recreate them from the described build steps or use the local sources. A locally generated archive can have a different filename or checksum from the published release. The original release remains the baseline.

Organizer copy. This guide includes the answer and references to the local build files.

## Build prerequisites

- **Build tools.** Python 3.10 or newer, Android SDK Build-Tools 36.0.0 and Android SDK Platform 36 for the Windows reference build.
- **Inputs.** Use the matching source bundle and have a ZIP tool and text editor available to inspect the extracted player pack. Confirm the input revision with the maintainer before building.
- **Expected player output.** `C-3-technicians-app.zip`. Extract it and open `START-HERE.html` offline. Use the [player README](../../../challenges/act-iii/c-3-technicians-app/README.md) for the approved release and SHA-256.

See [build dependencies](../../../docs/build-dependencies.md) for source access and verification.

## 1. Set up the case

Create a challenge folder with `player-files/` and `organizer-files/`. Inside `organizer-files/`, create `src/apk-assets/field-review/`. Inside `player-files/`, create `assets/` for the local stylesheet.

Write a case note for captured release **DP-284**, version **3.4.1**, track **Kurinji**, status **Held**. Use note **FR-18**, captured at **05:45 IST on 1 July 2026**, with a planned **06:00 IST** rollout. This follows the Field Licence and Chingam Sync reviews. Players receive all four values in this case, so it works on its own.

Create [START-HERE.html (in the player ZIP)](https://github.com/JijoShibu/operation-vilakku/releases/download/c3-v1.0.0/C-3-technicians-app.zip) with the goal, two evidence items and APK extraction steps. Create `case-note.html` (in the player ZIP) with the release details and a link back. Use `assets/site.css` (in the player ZIP) for the shared local Deepam Power styles.

## 2. Write the fictional cards

1. Create `build-register.csv` (local reference file) with columns `release,version,track,status,card`. Assign `FC-47` to `DP-284,3.4.1,Kurinji,held`.
2. Add one comparison row that differs on each of the four selectors. Use `FC-42` for the cleared review, `FC-39` for version 3.4.0, `FC-53` for track Neelakurinji, and `FC-61` for release DP-286. Each row has its own card.
3. Create `card-words.csv` (local reference file) with columns `card,slot,word`. Give every card five unique slots numbered 1 to 5. For `FC-47` assign `apk`, `secrets`, `in`, `plain`, `sight` in that order. Mix the row order so the slot numbers matter.
4. Create `reading-order.txt` (local reference file). Explain how the four fields select a card and how to order the five words, insert underscores, and add the flag wrapper. The completed flag is `flag{apk_secrets_in_plain_sight}`. Keep the completed answer in the organizer files.

## 3. Add the Android manifest

Create `AndroidManifest.xml` (local reference file) in `organizer-files/src/`. Set the package to `example.deepam.technician`, version code to `341`, version name to `3.4.1`, minimum Android API level to `23` and target level to `36`. Give the application the label **Deepam Technician Evidence**, set `android:hasCode="false"` and `android:allowBackup="false"`, and leave the application element without components. Leave permissions out. The output is an unsigned Android evidence package for static analysis.

## 4. Build the APK and player ZIP locally

The Windows build uses Python 3.10 or newer, Android SDK Build-Tools **36.0.0**, and the Android SDK Platform **36**. The build runs with already installed tools. From the challenge folder, use the included `build.py` (local reference file) and point it at your Android SDK folder. For this workspace, the exact commands are:

```powershell
$sdk = Join-Path $env:LOCALAPPDATA 'Android/Sdk'  # Adjust if installed elsewhere
python ./organizer-files/build.py --sdk $sdk
if ($LASTEXITCODE -ne 0) { throw 'C-3 build failed.' }
python ./organizer-files/verify.py
if ($LASTEXITCODE -ne 0) { throw 'C-3 verification failed.' }
```

The build calls AAPT2 with the manifest and uses `-A` to copy the three evidence files under `assets/field-review/` in the APK. To rebuild just the APK by hand, run the following from the challenge folder:

```powershell
$sdk = Join-Path $env:LOCALAPPDATA 'Android/Sdk'  # Adjust if installed elsewhere
& "$sdk/build-tools/36.0.0/aapt2.exe" link -o player-files/technician.apk -I "$sdk/platforms/android-36/android.jar" --manifest organizer-files/src/AndroidManifest.xml -A organizer-files/src/apk-assets
```

The relative project paths let the Windows tool read the files from the current workspace. The Python builder packages these four files at the root of the ZIP.

- `START-HERE.html`
- `case-note.html`
- `assets/site.css`
- `technician.apk`

## 5. Verify and prepare the playtest

1. Run `verify.py` (local reference file). It checks the file lists and ZIP CRCs, the compiled manifest header, every card, the absence of a complete flag in the payload, and the final answer.
2. Extract the player ZIP in a fresh folder. Open the brief offline and follow the case-note link. Follow the ZIP extraction steps in the [walkthrough](WALKTHROUGH.md) to confirm the player path.
3. With the SDK available, run the following from the challenge folder to check the Android package metadata. Confirm the manifest values above and the absence of declared permissions or app components.

```powershell
$sdk = Join-Path $env:LOCALAPPDATA 'Android/Sdk'  # Adjust if installed elsewhere
& "$sdk/build-tools/36.0.0/aapt2.exe" dump xmltree --file AndroidManifest.xml player-files/technician.apk
```

4. Share only the player ZIP for a blind playtest. Use the local organizer run sheet to collect setup time, solve time, hint use and the evidence used to pick the card.

| Event setting | Value |
| --- | --- |
| Category | Reverse engineering, Android static analysis |
| Difficulty | Easy |
| First playtest target | 15–20 minutes |
| Draft dynamic score | 300 initial, 100 minimum |
| Draft hint costs | 25, 50, 75 |
