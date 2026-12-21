# B-2 Janasevanam Kiosk walkthrough

**Spoiler warning.** This guide contains the answers for the fictional offline challenge. [Download the published player ZIP](https://github.com/JijoShibu/operation-vilakku/releases/download/b2-v1.0.0/B-2-janasevanam-kiosk.zip).

Organizer and teaching copy. Contains the answer.

## Before you begin

Use the [player ZIP](https://github.com/JijoShibu/operation-vilakku/releases/download/b2-v1.0.0/B-2-janasevanam-kiosk.zip). A browser.

**Access for every step:** Open the supplied files on your device. No username, password, or token is required. Use any search text and record references shown in the steps.

## Solve the challenge

1. Extract the ZIP and open `START-HERE.html`. Open **Migration register**. The old kiosk **JS-K04** retired on **14 June 2026 at 20:00 IST**. A supervised verification period ran until 20:30.
2. Open **Gateway events**. A session is the access granted after a sign-in attempt. Find the rows for **JS-K04** that granted an **Administrator** session after 20:00. **EV-110** and **EV-117** both match. EV-102 belongs to the replacement kiosk.
3. Open **Identity checks** and match the same event IDs. **EV-110** was approved. **EV-117** was rejected at **20:19 IST**, even though the gateway issued an Administrator session. That conflict is the finding.
4. Open **Case exhibits** and choose **EV-117**. Its **Review note** contains the case tag and points to the permit inventory.

## Flag

`flag{legacy_login_never_dies}`

Use the local organizer run sheet for blind playtests and the local organizer answer key for scoring and evidence notes.
