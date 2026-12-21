# B-4 Partner Console walkthrough

**Spoiler warning.** This guide contains the answers for the fictional offline challenge. [Download the published player ZIP](https://github.com/JijoShibu/operation-vilakku/releases/download/b4-v1.0.0/B-4-partner-console.zip).

Organizer and teaching copy. Contains the answer.

## Before you begin

Use the [player ZIP](https://github.com/JijoShibu/operation-vilakku/releases/download/b4-v1.0.0/B-4-partner-console.zip). A browser. On a narrow screen, scroll the evidence tables sideways to see the last columns. With a keyboard, focus a table region and use the arrow keys.

**Access for every step:** Open the supplied files on your device. No username, password, or token is required. Use any search text and record references shown in the steps.

## Solve the challenge

1. Extract the ZIP and open `START-HERE.html`. Open **Console receipts**. Find statewide requests that actually sent a file. **PC-712**, **PC-714**, and **PC-717** qualify. PC-710 was blocked.
2. Open **Access register**. **SUB-24** normally has access to Kozhikode only. Its temporary Administrator approval **AP-611** ran from **19:00 to 19:30 IST**. **OPS-08** had standing Administrator access.
3. Compare the receipt times. PC-712 ran at 19:18, so it fell within the window. **PC-714** ran at **19:33**, after the approval ended, and sent **EX-74**. PC-717 belongs to OPS-08 and was allowed.
4. Open **Peak demand calendar**. Peak demand starts **1 July at 00:00 IST** and ends when recovery starts **5 July at 00:00 IST**. Open **Saved exports**, then **EX-74**.
5. Find the package with status **Staged** and a release within that window. **DP-284 v3.4.1** is scheduled for **1 July 2026 at 06:00 IST**. DP-268 is earlier, DP-277 is cancelled, and DP-293 begins at recovery.
6. Read the **Package note** under the queue. The note names Kurinji as the upstream maintainer. Copy the case tag shown there.

## Flag

`flag{jwt_none_means_nobody}`

Use the local organizer run sheet for blind playtests and the local organizer answer key for scoring and evidence notes.
