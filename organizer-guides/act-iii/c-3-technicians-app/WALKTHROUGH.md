# C-3 The Technician’s App

**Spoiler warning.** This guide contains the answers for the fictional offline challenge. [Download the published player ZIP](https://github.com/JijoShibu/operation-vilakku/releases/download/c3-v1.0.0/C-3-technicians-app.zip).

Organizer copy. This guide contains the flag.

## 1. Open the case note

Extract the [player ZIP](https://github.com/JijoShibu/operation-vilakku/releases/download/c3-v1.0.0/C-3-technicians-app.zip), open `START-HERE.html` in a browser, and follow **Field release case note**.

Write down the four values from case note FR-18.

| Field | Value |
| --- | --- |
| Release | DP-284 |
| Version | 3.4.1 |
| Track | Kurinji |
| Status | Held |

The team captured the package at 05:45 IST. The 06:00 rollout was still on hold.

## 2. Unpack the Android file

An APK is an Android package with a ZIP file structure. Use a ZIP tool that opens APK files, or copy `technician.apk`, rename the copy to `technician.zip`, and extract that copy into its own folder. In Windows Explorer, enable **View → Show → File name extensions** if you cannot see the extensions.

You can also use PowerShell from the extracted player folder. These commands use a fresh output folder and keep the APK intact.

```powershell
$inspection = "technician-evidence-$([guid]::NewGuid().ToString('N').Substring(0, 8))"
Copy-Item -LiteralPath './technician.apk' -Destination "$inspection.zip"
Expand-Archive -LiteralPath "$inspection.zip" -DestinationPath $inspection
Get-ChildItem -LiteralPath "$inspection/assets/field-review" -Name
```

Open `assets/field-review` inside the extracted APK. It contains `reading-order.txt`, `build-register.csv`, and `card-words.csv`. Use a text editor. In a CSV, each line is a record, commas separate the fields, and the first line names the fields.

## 3. Match the build to a card

Read `reading-order.txt`, then open `build-register.csv`. Use an exact match on all four fields.

| Card | Check |
| --- | --- |
| FC-42 | Same release, version and track. Its status is cleared. |
| FC-39 | Earlier version 3.4.0. |
| **FC-47** | **DP-284, version 3.4.1, Kurinji, held.** |
| FC-53 | Track is Neelakurinji. |
| FC-61 | Release is DP-286. |

## 4. Put the words in slot order

In `card-words.csv`, keep the five rows that start with `FC-47,`. The second field gives the slot number.

| Slot | Word |
| ---: | --- |
| 1 | `apk` |
| 2 | `secrets` |
| 3 | `in` |
| 4 | `plain` |
| 5 | `sight` |

Join the words with underscores and wrap them in `flag{…}`.

**Flag:** `flag{apk_secrets_in_plain_sight}`

For the playtest, record **FC-47**, the four matching values, and how you extracted the APK.
