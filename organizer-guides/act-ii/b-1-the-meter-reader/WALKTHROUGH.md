# B-1 The Meter Reader walkthrough

**Spoiler warning.** This guide contains the answers for the fictional offline challenge. [Download the published player ZIP](https://github.com/JijoShibu/operation-vilakku/releases/download/b1-v1.0.0/B-1-the-meter-reader.zip).

Organizer and teaching copy. Contains the answer.

## Before you begin

Use the [player ZIP](https://github.com/JijoShibu/operation-vilakku/releases/download/b1-v1.0.0/B-1-the-meter-reader.zip). A browser.

**Access for every step:** Open the supplied files on your device. No username, password, or token is required. Use any search text and record references shown in the steps.

## Solve the challenge

1. Extract the ZIP and open `START-HERE.html`. Go to **Audit summary**. This page counts successful meter record reads and denied requests separately.
2. Compare **MR-201**, **MR-203**, and **MR-205**. MR-201 and MR-205 each returned 400 records. MR-203 shows 400 denied requests and zero records returned.
3. Open **Technician assignments**. **T-17** was assigned **0000123** only for June. **T-24** was assigned **0000447**. This makes **MR-205**, where T-17 read 0000447, the unauthorized entry.
4. Open **Meter record archive**, choose **Meter account 0000447**, and read **Field notes**. The case number matches the account number and the case tag is the flag.

## Flag

`flag{idor_meter_0000447}`

Use the local organizer run sheet for blind playtests and the local organizer answer key for scoring and evidence notes.
