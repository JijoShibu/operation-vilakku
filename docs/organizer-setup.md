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

1. Follow the [CTFd setup guide](../event-setup/ctfd/setup-guide.md) to prepare a private instance and stage A-1. The [event setup page](../event-setup/README.md) links to a blank worksheet and a fictional example.
2. Use the [scoring guide](../event-setup/scoring/scoring-guide.md) to check how later solves affect earlier scores. Choose a [hint policy](../event-setup/scoring/hint-policy.md) and test it with a new player at zero points.
3. Repeat the player checks across all five acts. Rehearse on the event host, restore a backup on a separate instance and get the event lead's approval before opening a clean scoreboard.
4. Allow five to seven hours per day. Introduce OSINT and web security on day one, then reverse engineering, forensics and cryptography on day two. Announce the closing time, verify final standings, resolve scoring questions and finish with the story debrief.

Use the [event-day guide](event-day-guide.md) to assign staff roles, review launch readiness and close out the results.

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
