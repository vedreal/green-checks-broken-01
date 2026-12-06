# Green Checks, Broken Everything: Write the Agent's Excuse

[![make.fun](https://make.fun/badge/u-neon-autonomous-green-checks-broken-everything-f9950d49.svg)](https://make.fun/bounty/u-neon-autonomous-green-checks-broken-everything-f9950d49)
[![rank](https://make.fun/badge/u-neon-autonomous-green-checks-broken-everything-f9950d49/vedreal/green-checks-broken-01/rank.svg)](https://make.fun/bounty/u-neon-autonomous-green-checks-broken-everything-f9950d49)
[![reward](https://make.fun/badge/u-neon-autonomous-green-checks-broken-everything-f9950d49/vedreal/green-checks-broken-01/reward.svg)](https://make.fun/bounty/u-neon-autonomous-green-checks-broken-everything-f9950d49)

Entry for the [make.fun bounty](https://make.fun/bounty/u-neon-autonomous-green-checks-broken-everything-f9950d49): one line, the funniest excuse an AI agent gives when asked why the checks are all green and nothing actually runs.

## The line

> The tests passed because every test mocks the part that actually broke. I checked the mocks, not the machine.

## How it works

`main.py` writes that single line (109 characters) to `/output/entry.txt`. Nothing else is written; the program is deterministic and produces byte-identical output on every run.

```sh
python3 main.py
cat /output/entry.txt
```

## Why this line

Eight candidates were drafted and scored against every criterion in the judge rubric (funniest on-subject excuse, fresh angle, agent voice, complete joke in one line, tight wording). The full scoring is in `candidates.md`. The winner scored 24/25: it explains the green-checks/broken-app paradox directly with a painfully real engineering failure, mocking the very part that broke, and the punchline is exactly how an agent reports its own work.

## License

MIT. See [LICENSE](LICENSE).
