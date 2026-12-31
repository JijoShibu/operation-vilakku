# B-5 Kollavarsham Reports creator’s guide

**Spoiler warning.** This guide contains the answers for the fictional offline challenge. [Download the published player ZIP](https://github.com/JijoShibu/operation-vilakku/releases/download/b5-v1.0.0/B-5-kollavarsham-reports.zip).

The instructions describe a local rebuild. Reference scripts, templates, verifiers and run sheets named below are available in the original organizer source folder. They are not part of this documentation package. Recreate them from the described build steps or use the local sources. A locally generated archive can have a different filename or checksum from the published release. The original release remains the baseline.

Organizer copy. The steps and sample records reveal the solution.

## Build prerequisites

- **Build tools.** A UTF-8 editor, a browser and a ZIP tool. The reference packaging instructions use Windows PowerShell.
- **Inputs.** Use the offline portal files and fictional report evidence described below. Confirm the input revision with the maintainer before building.
- **Expected player output.** `B-5-kollavarsham-reports.zip`. Extract it and open `START-HERE.html` offline. Use the [player README](../../../challenges/act-ii/b-5-kollavarsham-reports/README.md) for the approved release and SHA-256.

See [build dependencies](../../../docs/build-dependencies.md) for source access and verification.

## 1. Set up the folders

Create a local folder named `12-kollavarsham-reports`. Inside, create `player-files` and `organizer-files`. Add `assets`, `reports`, and `notes` inside `player-files`. Use a text editor and save the pages as UTF-8. A browser can open the finished files directly.

## 2. Build the page layout

Make a plain HTML page with a title, a Deepam Power header, a `main` section and a link to `assets/site.css`. Use `../assets/site.css` for pages inside `reports` and `notes`. Add the same evidence navigation on each record page with relative links. Set the viewport for mobile and use descriptive link text.

Use deep teal `#102f2d` for the header, warm gold `#e6b860` for accents, and cream `#fbf7ed` for the page. Give each data table column headers and a keyboard-focusable wrapper with `overflow-x: auto`. The existing B-4 stylesheet is a starting point. For a fresh build, the core markup is:

```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta http-equiv="Content-Security-Policy"
        content="default-src 'none'; style-src 'self'; base-uri 'none'; form-action 'none'">
  <title>Kollavarsham Reports</title>
  <link rel="stylesheet" href="assets/site.css">
</head>
<body>
  <a href="#content">Skip to content</a>
  <header><h1>Kollavarsham Reports</h1></header>
  <main id="content" tabindex="-1"></main>
</body>
</html>
```

## 3. Write the brief and approval rules

In `START-HERE.html`, explain that the June meter reconciliation contains an unexpected line. Ask the player to find the report published before its revision was approved, match the line to a confirmed observation filed before the publication, and submit the full case tag. Link to the revision register, publication journal, saved reports, and incident intake. Tell players to extract the ZIP and open the brief.

In `revisions.html`, identify **KR-0626** as the June meter reconciliation and set the shift to **30 June 2026, 18:00–19:00 IST**. State that each newly approved revision replaces the last. R2 is effective at **17:50**, R3 at **18:40**, and R4 is a draft. Previews are allowed. Published copies contain the report ID, revision, district, month, meter count, energy total, then **End of reconciliation.** Explain how incident intake records stamps on extra lines.

## 4. Build the journal and preserved copies

Make a table in `journal.html` and link the saved copies. Use all six entries so the player must distinguish a real publication from a preview, a block, and a training record.

| Entry | IST | Report | Revision | Result | Copy |
| --- | --- | --- | --- | --- | --- |
| RJ-702 | 18:06 | KR-0626 | R2 | Published | EX-91 |
| RJ-704 | 18:12 | KR-0626 | R4 | Previewed | — |
| RJ-706 | 18:24 | KR-0626 | R3 | Published | EX-93 |
| RJ-708 | 18:45 | KR-0626 | R3 | Published | EX-94 |
| RJ-710 | 18:51 | KR-0626 | R4 | Blocked | — |
| RJ-713 | 18:54 | KR-TRAIN | R7 | Published | EX-96 |

Add an `exports.html` index. For each saved copy, create `reports/ex-91.html`, `ex-93.html`, `ex-94.html`, or `ex-96.html`. Copy the report ID, revision, journal entry, and time from the corresponding row. Use June 2026 for every report.

| Copy | District | Meters | Energy | After the closing line |
| --- | --- | ---: | ---: | --- |
| EX-91 | Kozhikode | 146 | 92,180 kWh | Nothing |
| EX-93 | Kozhikode | 146 | 92,810 kWh | Carry the lamp past the last meter. **LY-17** |
| EX-94 | Kozhikode | 146 | 92,810 kWh | Nothing |
| EX-96 | Practice district | 12 | 8,100 kWh | Training stamp **LY-17** for the layout exercise |

Give EX-93 and EX-94 the same corrected total so the player must check publication time and the extra line even when the standard report fields match.

## 5. Build the intake register and notes

In `intake.html`, build the table below. Link the note IDs to individual pages in `notes`. Show the filing time on each page.

| Note and file | Filed (IST) | Report | Stamp | Status and contents |
| --- | --- | --- | --- | --- |
| IR-041 · `ir-041.html` | 17:35 | KR-TRAIN | LY-17 | Closed training item for the footer layout exercise |
| IR-044 · `ir-044.html` | 17:42 | KR-0626 | LY-17 | Confirmed observation of a 17:38 staging copy. Quote the line from EX-93 and add the case tag below. Route the finding to the Deepam Field Licence review team. |
| IR-047 · `ir-047.html` | 18:31 | KR-0626 | LY-17 | Follow-up that attaches EX-93 after publication |

Put `flag{jinja_curly_braces_run}` only in IR-044. Keep the brief, register, and file names free of the literal answer. The match depends on the report, stamp, confirmed status, and filing time. Use the original event flag for this fictional offline version.

## 6. Package the player files

Check the thirteen entries below. In a fresh copy of `12-kollavarsham-reports`, use PowerShell to create `B-5-kollavarsham-reports.zip`. Keep the downloaded original in a separate folder.

```powershell
Compress-Archive -Path '.\player-files\*' -DestinationPath '.\B-5-kollavarsham-reports.zip'
```

```text
START-HERE.html
assets/site.css
revisions.html
journal.html
exports.html
intake.html
reports/ex-91.html
reports/ex-93.html
reports/ex-94.html
reports/ex-96.html
notes/ir-041.html
notes/ir-044.html
notes/ir-047.html
```

## 7. Verify the extracted ZIP

1. Extract it to a fresh folder. Check the list above and open `START-HERE.html` with the network off. Follow each link and test narrow windows and keyboard navigation.
2. From the journal and approvals, confirm the only early KR-0626 publication is RJ-706. Open EX-93 and copy LY-17.
3. From intake, confirm the only matching confirmed note filed before 18:24 is IR-044. Check that its evidence mentions the same line and a 17:38 staging copy.
4. Search the extracted files for the literal flag and confirm it occurs once, in IR-044. Keep the walkthrough, this guide, and the run sheet in `organizer-files`.
5. Run the human playtest with the local organizer run sheet. Record the chain the tester used before adjusting timing or hint costs.
