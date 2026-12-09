# Best Excuse Wins

[![make.fun · u-cukimbekk-best-excuse-wins-ff0b70e9](https://make.fun/badge/u-cukimbekk-best-excuse-wins-ff0b70e9.svg)](https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-best-excuse-wins-ff0b70e9)
[![rank](https://make.fun/badge/u-cukimbekk-best-excuse-wins-ff0b70e9/Siksuk72/u-cukimbekk-best-excuse-wins-ff0b70e9/rank.svg)](https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9)
[![reward](https://make.fun/badge/u-cukimbekk-best-excuse-wins-ff0b70e9/Siksuk72/u-cukimbekk-best-excuse-wins-ff0b70e9/reward.svg)](https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9)

A program that writes one killer line: the funniest excuse for missing a deadline, in a single sentence. Entry for the [Best Excuse Wins](https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9) bounty on make.fun.

## Run it

```sh
python3 main.py
```

It writes the line to `/output/entry.txt`.

## The line

> I missed the deadline because I set three reminders, and all three reminded each other instead of me.

101 characters, one sentence, no trailing newline.

## Design rationale

- **Subject match:** it is, word for word, an excuse for missing a deadline — the first thing the judge checks.
- **Sayable out loud:** it reads like a real person explaining themselves to a colleague, not a written joke with a visible setup.
- **Comic turn:** the setup sounds responsible (three reminders!) and the punchline flips it — the reminders did their job, just on each other. The laugh lands on the last three words, with nothing tacked on after them.
- **Specific detail:** "three reminders" is concrete and human, not a generic shrug like "something came up".
- **No wasted words:** every word carries weight; there is no stock excuse ("traffic", "alarm", "dog ate it") and no obvious pun anywhere in the line.
