# Set up Operation Vilakku in CTFd

You need admin access to a private rehearsal instance, two ordinary test accounts and the event lead’s approved register. Ask for it through the team’s private channel. Keep completed worksheets, answers, hints, account details, backups and results outside the repository.

The local rehearsal used CTFd 3.8.9. Check the controls on your installed version before you enter all 25 challenges.

## 1. Prepare the worksheet

Save the [blank CSV](challenge-template.csv) in private storage. Open it as UTF-8 with a comma separator. Use the [fictional example](example-configuration.csv) to see how the columns fit together. These are planning sheets for manual entry. **Do not import them into CTFd.** The example has no real pack, checksum or answer.

| Columns | How to fill them |
| --- | --- |
| `challenge_id`, `title`, `category`, `difficulty`, `owner_role` | Use one row per challenge. Match the ID and title to the approved edition. Assign someone to resolve problems. |
| `player_brief`, `tools` | Write the task in player language. Check the [equipment list](../../docs/participant-requirements.md). |
| `release_tag`, `zip_name`, `sha256` | For the published edition, match the [release](../../docs/release-roadmap.md), exact asset name and all 64 hexadecimal characters in the [manifest](../../checksums/SHA256SUMS). |
| `flag_ref`, `case_rule` | Point to the private answer record. Record either `case-sensitive` or `case-insensitive`. Enter the actual answer only in the private platform. |
| `initial`, `minimum`, `decay` | Use the approved [dynamic scoring settings](../scoring/scoring-guide.md). |
| `hint_1_ref` through `hint_3_ref` and their `_cost` columns | Reference three private hints in order. Enter each price separately, including an explicit zero for a free hint. |
| `visibility`, `review_status` | Start with `hidden` and `draft`. Update visibility when it changes. Record `passed` or `blocked` after the organizer checks. |

## 2. Set the rules and clock

1. Set the event name to **Operation Vilakku** and select **User Mode** for individual play. Restrict rehearsal access to organizers and their test accounts. Use separate browser profiles for admin and player views.
2. Set registration, challenge visibility and scoreboard access. Confirm a signed-out visitor cannot enter the rehearsal. Confirm test players can sign in and cannot open admin pages.
3. Enter the start and end, then check the displayed times against the announced time zone. Decide whether submissions stay open overnight. If you plan a pause, rehearse it. A [scoreboard freeze](https://docs.ctfd.io/docs/settings/competition-times/) still allows submissions.
4. Add the opening from the [story script](../../docs/story-script.md), rules, schedule and support contact to the player pages. Keep later scenes for the facilitator. Announce scoring and [hint prices](../scoring/hint-policy.md) before opening.

## 3. Stage A-1

1. Follow the [A-1 player page](../../challenges/act-i/a-1-sadhya-snapshot/README.md) for the public edition. [Check the ZIP](../../docs/organizer-setup.md#check-the-player-files) before attaching it. For a private edition, use its matching pack and register throughout.
2. In **Admin Panel → Challenges → +**, choose dynamic scoring. Enter the ID and title together, category, player brief, required tools and approved point settings. Create the challenge and keep it **hidden**.
3. Under **Files**, attach only the verified player ZIP. Under **Flags**, add a [static flag](https://docs.ctfd.io/docs/flags/static/) using the approved answer and case rule. Check any approved alternatives separately. Never paste a worksheet reference into the answer field.
4. Under **Hints**, add each hint in order. Keep the preview spoiler-free and enter the actual clue in the unlocked content. In each later hint’s **Requirements**, select the previous hint. Leave the separate **challenge requirements** empty so players can choose any act. Save and reopen the entry to check the settings.
5. During the rehearsal window, confirm the hidden task is absent from a player’s list. Make it visible on the rehearsal instance. Follow the [CTFd challenge instructions](https://docs.ctfd.io/tutorials/challenges/creating-challenges/) if your controls differ.

## 4. Test what players receive

| Test | Expected result |
| --- | --- |
| Download through a player account, hash it again, extract it and disconnect. | The hash matches the approved edition. `START-HERE.html` and the evidence open offline. |
| Have the challenge owner replay the task from this download. | The supplied files support the approved answer. The brief contains no organizer notes. |
| Try a wrong answer, a shortened answer, the approved answer and a repeat. | Only the first valid submission earns credit. |
| Try a case variant from a fresh account before it solves the task. | The result matches the case rule. Use a fresh account for each additional accepted variant. |
| Use the [hint tests](../scoring/hint-policy.md) and [score checks](../scoring/scoring-guide.md). | Hint access, deductions and both players’ scores agree with the approved rules. |

Record the ID, version, tester, result and any correction privately. If a test fails, hide the affected task, tell its owner and repeat the failed check after the fix. Keep a failed row blocked until the retest passes.

## 5. Complete the roster and rehearse recovery

- Repeat the A-1 checks for A-2 through E-5. Count five entries each in OSINT, Web, Reverse Engineering, Forensics and Cryptography. Check for 25 unique IDs and 75 hints. Present the [five acts](../../docs/overview.md) in order while leaving all challenges independent.
- On the event host, rehearse simultaneous logins, downloads and submissions at the expected attendance. Check the room’s [player tools](../../docs/organizer-setup.md#prepare-the-room), including PDF zoom and keyboard selection for B-3. Try the offline backup files during a network interruption.
- In **Admin Panel → Config → Backup → Export**, save a [full CTFd export](https://docs.ctfd.io/docs/exports/ctfd-exports/) privately. Keep a separate copy of approved attachments. Record the version and export time.
- **A full import erases the destination’s data.** On an empty, isolated instance of the same version, use **Config → Backup → Import** with the [CTFd export](https://docs.ctfd.io/docs/imports/ctfd-imports/). Check the counts, visibility and standings against the snapshot. Repeat a download, hint and submission in the restored copy.
- Before launch, have the event lead review the results. Start from a clean event instance with the approved configuration, no test players, solves or hint charges. Verify the real clock and visibility, take a final private backup and get sign-off before opening access.

[Back to event setup](../README.md)
