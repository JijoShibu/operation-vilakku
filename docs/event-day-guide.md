# Event-day operations

Use this guide for the two-day Operation Vilakku CTF. The [organizer setup guide](organizer-setup.md) also has a timetable and preparation notes for the 90-minute offline workshop.

Before the event, complete the [readiness checklist](../templates/event-readiness-checklist.md) and record the launch decision in the [final sign-off](../templates/final-sign-off.md). Copy the templates outside the repository. Keep completed forms, participant details, backups and the configuration register in private organizer storage.

## Assign roles

| Role | What to own |
| --- | --- |
| Event lead | Schedule, rules, launch decision, participant announcements and final results |
| Platform organizer | CTFd access, clock, challenge visibility, verified downloads, backups and recovery |
| Scorekeeper | Hint charges, dynamic scores, tie order, disputes and final standings |
| Help desk | Participant questions, accessible materials and the private incident log |

Name a backup for each role. A small team can combine roles. Ask a second organizer to check scoring corrections and the final standings before the event lead approves them. Agree on a staff channel, a participant announcement channel and a fallback contact method if either goes down.

## Before players arrive

1. Confirm the format, edition, roster, opening and closing times, time zone and overnight submission policy. For teaching with the public edition, explain when walkthroughs may be used. A contest that needs unseen answers needs a separately rehearsed private edition.
2. Review the readiness checklist with each owner. Verify the clean event instance, challenge visibility, player access and availability of the verified offline ZIPs. Have the platform organizer show where the last tested backup is stored and who can restore it.
3. Open the [player guide](participant-guide.md) and [device and software requirements](participant-requirements.md) from a player device. Put the schedule, rules, access instructions and support contact in one place.
4. Use an ordinary player session to check the opening screen, a download and the standings. Confirm that rehearsal accounts, solves and hint charges are absent from the event instance. Record any remaining issue and get the launch decision before opening.

## Open and run both days

| When | What to do |
| --- | --- |
| Day 1 opening | Read the opening briefing from the [story script](story-script.md). Explain access, allowed guide use, hint prices, scoring, deadlines and support. Open the approved roster at the agreed time and check it from a player session. |
| Day 1 play | Introduce Acts I and II. Let players work across the acts according to the published rules. Track reports and send the same updates to everyone. |
| Day 1 close | Announce the next start time and the overnight submission and scoreboard rules. Capture a private snapshot of standings and open incidents. Confirm the overnight settings in a player session. |
| Day 2 opening | Recheck access, clock and standings. Recap the story and introduce Acts III through V. State the submission deadline and any approved schedule change. |
| Final countdown | Give advance reminders using the announced time zone. If the scoreboard is frozen, explain that submissions still follow the submission window. |

During play, keep technical help free and consistent. Use the [hint policy](../event-setup/scoring/hint-policy.md) for clues and the [scoring guide](../event-setup/scoring/scoring-guide.md) for questions about points. Log decisions and their times privately.

## Respond to an incident

1. Open an [incident report](../templates/incident-report.md). Record the time and time zone, what players saw, who is affected, who owns the response and when staff will send the next update. Keep answers, credentials and personal details out of announcements.
2. Check the issue from a player session. If one asset fails, confirm the affected filename and checksum. Offer the same approved offline copy to affected players. If its integrity is uncertain, have the event lead decide whether to hide the challenge and announce the decision.
3. If the platform is down, use the fallback announcement channel. Tell players what is affected and give the next update time. The event lead decides whether to extend the deadline or pause competitive play. Record the outage window and apply the decision consistently.
4. If recovery is needed, follow the [backup and restore steps](../event-setup/ctfd/setup-guide.md#5-complete-the-roster-and-rehearse-recovery). Preserve the current state if possible. Restore to a separate instance first and compare submissions, hint charges, visibility and standings with the records. The event lead approves any cutover and how to handle activity after the backup.
5. For a score dispute, have the scorekeeper compare the submission time, solve counts, hint purchases, adjustments and tie rule with the published rules. Record the evidence privately. Have a second organizer check any proposed correction before applying it.
6. Close the incident after a player-view recheck. Record what changed, any remaining impact and the message sent to players.

## Close, reconcile and debrief

1. At the announced deadline, confirm from a player session that new submissions earn no credit. Confirm the scoreboard’s intended visibility. Export or capture the standings and supporting records privately.
2. Reconcile solves, hint charges, approved adjustments and ties. Resolve open scoring disputes before the event lead approves the results. Use the [final sign-off](../templates/final-sign-off.md) to record the decision and any follow-up.
3. Announce the approved results. Read the closing scene and ask players which piece of evidence changed their conclusion. Share only the materials approved for participants.
4. Close or restrict event access as planned. Store the final backup and incident records with the organizers. Assign a follow-up owner and due date for unresolved issues.

[Organizer setup](organizer-setup.md) · [CTFd event setup](../event-setup/README.md) · [Project home](../README.md)
