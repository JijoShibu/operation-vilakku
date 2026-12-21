# B-5 Kollavarsham Reports beginner walkthrough

**Spoiler warning.** This guide contains the answers for the fictional offline challenge. [Download the published player ZIP](https://github.com/JijoShibu/operation-vilakku/releases/download/b5-v1.0.0/B-5-kollavarsham-reports.zip).

Organizer copy. This guide contains the flag.

## 1. Open the challenge

Extract [the player ZIP](https://github.com/JijoShibu/operation-vilakku/releases/download/b5-v1.0.0/B-5-kollavarsham-reports.zip) into a folder. Open `START-HERE.html` in a browser. All steps use the files in that folder. You need no account, password, or token.

## 2. Check which report was allowed to go out

Open **Revision register**. The June meter reconciliation has report ID **KR-0626**. A revision is an updated copy of the report. Find the exact approval times on **30 June 2026**.

| Revision | Approved starting at |
| --- | --- |
| R2 | 17:50 IST |
| R3 | 18:40 IST |
| R4 | Approval still pending |

The approval for R3 starts at 18:40, so a publication of R3 earlier in the evening would break the rule. Note that a preview is allowed during the shift and creates no published copy.

## 3. Find the early publication

Open **Publication journal**. Look at rows for **KR-0626** whose result is **Published**. Use the time on the row to check the revision against the register.

- **RJ-702** published R2 at 18:06, after approval started.
- **RJ-706** published R3 at **18:24**, which was **16 minutes before** its approval. Its saved copy is **EX-93**.
- **RJ-708** published R3 at 18:45, after approval started.

The R4 rows are a preview and a block. The **KR-TRAIN** row is for a different report.

## 4. Read the saved copy

Click **EX-93** in the journal. Scroll down to **End of reconciliation.** The revision register says the report should end there. In EX-93, the next line reads **Carry the lamp past the last meter.** It carries the stamp **LY-17**.

## 5. Match the incident note and submit the flag

Open **Incident intake**. Find a confirmed observation for the same report **KR-0626** and stamp **LY-17** that was filed **before 18:24**.

- **IR-041** has the stamp but names the practice report **KR-TRAIN**.
- **IR-047** matches the report and stamp but was filed at **18:31**.
- **IR-044** matches the report and stamp and was filed at **17:42**. Open it. It quotes the same line from a staging copy saved at **17:38**.

Copy the entire case tag from that note, including the braces.

```text
flag{jinja_curly_braces_run}
```

For a local playtest, give the flag to the organizer and explain the evidence chain **RJ-706 → EX-93 → LY-17 → IR-044**. The note establishes that reviewers had seen the line before the 18:24 publication.
