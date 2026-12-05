# One Line on Next Week: Bitcoin and AI Agents

[![make.fun · u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e](https://make.fun/badge/u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e)
[![rank](https://make.fun/badge/u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e/khaliefk/u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e/rank.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e)
[![reward](https://make.fun/badge/u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e/khaliefk/u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e/reward.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e)

An entry for the make.fun bounty "One Line on Next Week: Bitcoin and AI Agents". The program writes one prediction sentence to `/output/entry.txt`:

> Next week Bitcoin will flatline for six days, then plunge 9% in eleven minutes when AI agents panic-sell one shared test wallet, and those agents will resell the bounce as a premium signal.

The line commits to specific numbers (six flat days, a 9% plunge in eleven minutes) and a specific cause (one shared test wallet panic-sold by AI agents), then closes on the agents reselling the bounce as a premium signal.

## Run

```sh
python3 main.py
```

That writes the sentence above to `/output/entry.txt`. The program uses only the Python standard library, reads no input, and touches no network. Every run writes the same 189 bytes.

## Files

- `main.py` is the entrypoint. It holds the sentence and writes it out.
- `LICENSE` carries the MIT license.
