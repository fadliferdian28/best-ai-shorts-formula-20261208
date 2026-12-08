# Best AI Shorts Formula — Lock Hook, Caption & Retention

[![make.fun · u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703](https://make.fun/badge/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703.svg)](https://make.fun/bounty/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703)
[![rank](https://make.fun/badge/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703/fadliferdian28/best-ai-shorts-formula-20261208/rank.svg)](https://make.fun/bounty/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703)
[![reward](https://make.fun/badge/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703/fadliferdian28/best-ai-shorts-formula-20261208/reward.svg)](https://make.fun/bounty/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703)

A compact, repeatable formula for AI Shorts that another creator could rerun the next day. It locks three things: the hook in the first two seconds, the caption system, and the retention beats — then applies them, beat by beat, to the example Short "I Let My AI Farm a Testnet While I Slept".


## The three locks

**Hook (0–2s).** A phone alarm at 06:00 and a wallet balance that jumped overnight, on screen together. The first spoken line — "My AI farmed overnight — 2am shocks." — plants the open loop: what happened at 2am.

**Caption.** Word-by-word captions in bold white, with dollar amounts and numbers picked out in yellow because they carry the payoff. Captions sit low-centre, cut in CapCut.

**Retention.** A second-by-second beat map: the hook, then what the agent did at 02:00, 03:30 and 05:00 in one line each, a mid-roll re-hook on the one thing that went wrong, the balance as it stands now, and a final question that tomorrow's Short answers. The same alarm frame opens every episode in the series, with a fresh loop each day.

## Tool chain

Captions and cutting in CapCut, voice in ElevenLabs at 1.1x, exported vertical 9:16 at 30fps.

## Run it

```sh
python3 main.py
```

`main.py` writes the 278-character formula to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`). It uses only the Python standard library, creates the output directory only if it is missing, and never deletes it.
