# The Funniest Text Your Dog Would Send You

[![make.fun · u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7](https://make.fun/badge/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7.svg)](https://make.fun/bounty/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7)
[![rank](https://make.fun/badge/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7/rizalarkana77/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7/rank.svg)](https://make.fun/bounty/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7)
[![reward](https://make.fun/badge/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7/rizalarkana77/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7/reward.svg)](https://make.fun/bounty/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7)

Give a dog a phone and he would not send poetry. He would send a status
report from the front line: the mailman has been repelled, the house is
secure, the sock incident has been handled internally — and then, like
any good negotiator, he would close with leverage. He knows about the
plants. He has heard everything you tell them.

## The text

> update: I barked at the mailman, protected the house, ate the evidence (one sock). walkies now or I tell everyone you talk to the plants.

137 characters, inside the 160-character cap, on a single line.

## Running it

```sh
python3 main.py
```

The script checks the message first — non-empty, one line only, within
the cap — then writes it to `/output/entry.txt`, falling back to
`./output/entry.txt` if that folder is not writable. Standard library
only, no network, no dependencies to install.

Licence: MIT, full text in `LICENSE`.
