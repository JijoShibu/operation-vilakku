# Organizer setup

For a **two-day CTF**, prepare all 25 player ZIPs and a private CTFd scoreboard. For a **90-minute workshop**, prepare five short activities and run them offline. Both formats use the same [opening briefing](story-script.md). Save the act recaps and ending for the discussion.

The public walkthroughs include flags. For teaching, tell players when they may consult the guides and ask them to explain which evidence supports each answer. If the competition depends on unseen answers, prepare a private edition with fresh evidence and matching flags. Rehearse that edition before opening registration.

## Check the player files

1. Open the [release roadmap](release-roadmap.md). Under **Assets** on each release, download the ZIP named after the challenge. A repository clone contains the documentation. The player packs come from the releases.
2. Compare the ZIP’s SHA-256 with the value in its [player README](../challenges/). For example, open the [A-1 instructions](../challenges/act-i/a-1-sadhya-snapshot/README.md) and run one of these commands in the download folder.

   | Platform | Command |
   | --- | --- |
   | Windows PowerShell | `Get-FileHash -Algorithm SHA256 .\A-1-sadhya-snapshot.zip` |
   | Linux | `sha256sum A-1-sadhya-snapshot.zip` |
   | macOS | `shasum -a 256 A-1-sadhya-snapshot.zip` |

   For a batch check, place the downloaded ZIPs and the [SHA-256 manifest](../checksums/SHA256SUMS) in the same folder. Run `sha256sum -c SHA256SUMS` on Linux or `shasum -a 256 -c SHA256SUMS` on macOS. Download all 25 ZIPs for a full check.

3. Match all 64 characters, ignoring letter case. If they differ, check the release tag and download again. Hold back any file that still differs and tell the event lead.
4. Extract each ZIP into its own folder. Open `START-HERE.html` offline and follow its evidence links on a player laptop. Keep an offline copy of each verified ZIP and its checksum for the help desk.

## Prepare the room

Send the [participant guide](participant-guide.md), [equipment and software requirements](participant-requirements.md), schedule, rules and support contact in advance. Tell players which tools the venue supplies. Test local file access with the same permissions players will have.

| Challenge | What to check before the session |
| --- | --- |
| A-4 | Bring an offline audio tool that can display a WAV as a spectrogram. Check that every timetable column is reachable on a narrow screen. |
| B-3 | Open the permit PDFs. Test zoom and keyboard text selection. |
| C-1 | Provide an isolated x86-64 Linux environment or x86-64 Linux under Windows Subsystem for Linux (WSL). |
| C-2 and C-4 | Check the browser materials. The optional checkers use CPython 3.10 for C-2 and Python 3 on x86-64 Linux or WSL for C-4. |
| C-3 | Check that the ZIP tool opens the supplied APK and a text editor can read the extracted files. |
| C-5 | Provide an offline disassembler and hex viewer. Running the optional tool needs x86-64 Linux or WSL. |
| D-2 through D-5 | Check the log in a text editor, the image and capture viewers in the browser, and extraction of the nested ZIP. |
| E-1 and E-2 | Test the included browser tools with the network disconnected. |

## Run the two-day scoreboard

The local CTFd rehearsal passed for all 25 challenges with 22 simulated players. **Event-host validation is pending.** Assign an event lead, scorekeeper and support contact before the rehearsal.

1. **Prepare a private test instance.** Use individual accounts. Set the time zone, start and finish times, registration rules and scoreboard visibility. Create a test player and a separate organizer account. Keep the challenges hidden during setup.
2. **Stage A-1 first.** Ask the event lead for the approved configuration register through the team’s private channel. Match the challenge ID, release tag, filename and checksum. Enter the title, category and player brief, attach the verified ZIP, then configure the approved answer, case rules, initial and minimum points, decay and three hints in order.
3. **Try it as a player.** Confirm that a hidden challenge stays hidden. Make it visible in rehearsal, download it and repeat the checksum check. Try an incorrect answer, the approved answer and a duplicate. Only the first correct submission should earn points. Use a second account to check hint order, charges and score changes.
4. **Check the first hint at zero points.** In the local rehearsal, new players could only buy a hint after scoring. Decide whether the opening hint should be free. Test the chosen rule and explain it to players before the event.
5. **Repeat for the remaining challenges.** Check five entries in each category from the [event overview](overview.md). Keep challenges independently available. Deliver the story briefings in sequence so players can choose their own starting point.
6. **Rehearse on the event host.** Have several accounts sign in at once. Check downloads, standings, tie order, the scoreboard freeze and the submission deadline. Restore a private backup on a separate test instance and verify a download and submission there. Record any problems and retest fixes before the event lead signs off.
7. **Open with a clean scoreboard.** Allow five to seven hours per day. Introduce OSINT and web security on day one, then reverse engineering, forensics and cryptography on day two. Announce the closing time, verify final standings, resolve scoring questions and finish with the story debrief.

## Run the 90-minute workshop

Prepare one short activity sheet per row below for each group of two or three. Use selected evidence from the verified packs so groups can finish within the time available. Prepare large-print or text alternatives and rehearse once without internet access. A scoreboard is optional.

| Minutes | Activity | What to hand out or ask |
| --- | --- | --- |
| 0–10 | Opening | Read the briefing. Ask groups to record one finding and one supporting detail per activity. |
| 10–24 | A-4 · Bus Stand Recording | Prepared spectrogram and timetable |
| 24–37 | B-5 · Kollavarsham Reports | Selected offline report records |
| 37–49 | C-1 · Deepam Field Licence | Annotated software excerpt for discussion |
| 49–62 | D-2 · The Akshaya Centre Log | A readable log extract |
| 62–77 | E-2 · The Bank SMS | The message and a printed decoding card |
| 77–90 | Debrief | Ask which detail changed each group’s conclusion. Read the closing scene. |

## When you need to rebuild a pack

You can run the published exercises directly from the verified ZIPs. Some creator guides refer to scripts in `organizer-files/`. Ask the event lead or repository maintainer privately for the matching source bundle. Include the challenge ID, release tag and the filenames listed in the guide.

Use the [build dependencies guide](build-dependencies.md) to identify the tools and versions to check with the maintainer. Confirm the working folder before running a build. Build in a clean folder, check the player files, and record the new version and checksum before repeating the player tests. Keep source bundles, the configuration register, account details, backups and results in private organizer storage.

For changes to the public edition, follow the [contribution guide](../CONTRIBUTING.md). Use the [release checklist](../templates/release-checklist.md) to compare the final ZIP with the published download before distributing it to players.

[Back to Operation Vilakku](../README.md)
