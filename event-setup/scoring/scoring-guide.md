# Check the scoreboard

Use one account per player. The scorekeeper and event lead should agree on the curve, hint prices, tie rule and closing time before registration. Record those choices privately and explain them to players.

## How points change

A player earns credit once per challenge. Under [dynamic scoring](https://docs.ctfd.io/docs/custom-challenges/dynamic-value/), a popular challenge becomes worth fewer points for **everyone who solved it**, including the first solver. A hint already purchased keeps its original price.

For the rehearsed curve, select the function called `logarithmic` in [CTFd 3.8.9](https://github.com/CTFd/CTFd/blob/3.8.9/CTFd/plugins/challenges/decay.py). The name can be confusing. The calculation uses a squared term. Check the installed version with the example below.

| Setting | What to enter |
| --- | --- |
| Initial | Starting points for the first counted solve |
| Minimum | Lowest possible value, between zero and the initial value |
| Decay | A positive whole number of additional solves to reach the minimum on this curve |

Use the approved register for actual values. Review how many players you expect to solve each challenge. If most challenges reach their minimum early, try a larger decay in rehearsal and compare the standings before deciding.

## Work through one example

The [fictional worksheet](../ctfd/example-configuration.csv) starts at 300 points, has a minimum of 100 and uses decay 10. Count ordinary, visible players. Hidden accounts do not move the curve. The last column shows this task’s contribution to the score of someone who could already afford the second hint.

1. Subtract one from the number of counted solves. Use zero if nobody has solved it yet.
2. Divide that result by decay and square it. Multiply by the difference between initial and minimum.
3. Subtract that reduction from initial, round up to a whole point and stop at the minimum.

| Counted solves | Current value per solver | Net score after 25 points in hint charges |
| ---: | ---: | ---: |
| 1 | 300 | 275 |
| 2 | 298 | 273 |
| 6 | 250 | 225 |
| 11 | 100 | 75 |
| 12 | 100 | 75 |

At six solves the reduction is 200 × (5 ÷ 10)² = 50. An earlier solver now has 250 points before hint charges. For a full board, add the current values of all tasks each player solved, subtract their paid hints and account for any approved adjustments.

## Rehearse with ordinary accounts

1. On the private test instance, have one player solve a task. Check the initial value. Repeat the answer and try a wrong answer on another task. Neither should earn points.
2. Have a second player solve the same task. Refresh both views and compare the new value with your calculation. Add enough accounts to check the midpoint, the minimum and one solve beyond it.
3. Have one player unlock a paid hint they can afford. Refresh both views. Only the buyer should see that deduction. Repeat the [hint checks](hint-policy.md) after more solves.
4. Create a tie with two players who solved the same tasks at different times and spent the same amount. Compare their order with the announced tie rule. Resolve differences with the event lead before opening.
5. Set a short [freeze window](https://docs.ctfd.io/docs/settings/competition-times/). Submit a new correct answer during it. Confirm staff can find the submission while other players cannot see the new solve. Check the end time separately with a fresh submission that should earn no credit.
6. Remove the freeze and compare final standings from two player sessions with the scorekeeper’s private calculation. Save a private copy of the results. If totals disagree, hold the announcement and check solve counts, visibility, hint charges, adjustments and clock settings.

[Back to CTFd setup](../ctfd/setup-guide.md) · [Event setup](../README.md)
