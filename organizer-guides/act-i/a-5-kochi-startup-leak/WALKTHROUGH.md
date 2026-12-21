# A-5 The Kochi Startup Leak walkthrough

**Spoiler warning.** This guide contains the answers for the fictional offline challenge. [Download the published player ZIP](https://github.com/JijoShibu/operation-vilakku/releases/download/a5-v1.0.0/A-5-kochi-startup-leak.zip).

Organizer and teaching copy. Contains the answer.

## Before you begin

Use the [player ZIP](https://github.com/JijoShibu/operation-vilakku/releases/download/a5-v1.0.0/A-5-kochi-startup-leak.zip). A browser with JavaScript enabled for the local certificate search.

**Access for every step:** Open the supplied files on your device. No username, password, or token is required. Use any search text and record references shown in the steps.

## Solve the challenge

1. Extract the ZIP and open `START-HERE.html`. Open the company site. Save the domain **vembanadlabs.example** and the service bulletin's closure time, **18 March 2026 at 18:00 IST**. The final transfer was scheduled after closure.
2. Open the evidence desk and choose **Certificate register**. In this exercise, a certificate record links a service name to a saved ID and observation time. Search for **vembanadlabs.example** in **Domain or hostname**.
3. Find **harbor-review.vembanadlabs.example** and choose **CT-2962**. It matches both the workspace and the 18:00 cutoff. CT-2047 is an earlier record for that workspace. CT-2702 belongs to the status service.
4. Open **Export register**. Choose **EX-184**, which matches CT-2962 and was collected at **18:20 IST**. EX-122 was collected before closure. EX-205 came from the status service.
5. In the preserved EX-184 folder, open **Release approval**. Arun Nambiar signed proposal **VL-PKN-06** on 7 March 2026 and the festival opens on 28 March. Read the approval tag as the flag.

## Flag

`flag{vembanad_git_left_open}`

Use the local organizer run sheet for blind playtests and the local organizer answer key for scoring and evidence notes.
