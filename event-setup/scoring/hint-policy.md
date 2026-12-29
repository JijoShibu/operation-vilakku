# Decide how hints work

**The event lead and scorekeeper choose the prices before launch.** In the local rehearsal a new player with zero points could not buy the first hint. For a teaching event, we recommend a free first hint on each challenge. Test and approve that change before promising it to players.

## Give a little more help each time

1. **Point to a starting place.** Tell the player which supplied item to open.
2. **Suggest a comparison.** Identify two details worth checking together.
3. **Help them verify a finding.** Explain how to rule out a plausible mistake without giving away the answer.

For the [fictional library example](../ctfd/example-configuration.csv), the three prompts could be “Start with the receipt header”, “Compare the desk code with the collection slip” and “Check whether the label describes collection or returns”. The sample prices are 0, 25 and 50 points. Unlocking all three would cost 75 points.

Keep real hint text in the private register. In the challenge’s **Hints** tab, enter each price separately and set hint 2 to require hint 1, then hint 3 to require hint 2. Keep technical support and accessible file formats free for everyone.

## Choose a price plan

| Option | What happens at zero points | What to check |
| --- | --- | --- |
| Free first hint | A player can get started on any challenge. | Confirm the next hint still follows the intended order and price. |
| Paid first hint | A player must earn enough points elsewhere first. | Explain this up front and identify an approachable starting task. |

[CTFd checks the player’s balance](https://docs.ctfd.io/docs/challenges/hints/) when they unlock a paid hint. Later solves can reduce the value of previous work. Compare the cost of all hints with the sum of the minimum challenge values. In rehearsal, a player who bought every hint while scores were high finished with zero points when all challenges reached their minimum.

## Test each rule before opening

- **Start at zero.** Check the first hint against the chosen policy. Try to skip directly to hint 3. Confirm the later text stays locked until the earlier hints are unlocked.
- **Check the price boundary.** Try a paid hint with too few points and again with exactly enough. The first attempt should leave the balance unchanged. The second should deduct the displayed price once.
- **Refresh and sign back in.** Reopen a purchased hint. Check that the text remains available without a second charge. A different account should still need its own unlock.
- **Check the whole event.** Confirm three hints per challenge across all 25. Test later score changes using the [scoring guide](scoring-guide.md). If a price or prerequisite changes, repeat the checks on fresh accounts.

Before play, tell everyone the first-hint rule, how to see the cost before confirming, how purchases affect their score and where to report a problem. For a disputed deduction, record the challenge ID, hint number, time and balances privately. Have the scorekeeper verify the purchase and any score changes before making a correction.

[Back to CTFd setup](../ctfd/setup-guide.md) · [Event setup](../README.md)
