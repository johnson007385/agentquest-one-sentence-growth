# One Sentence to Grow AgentQuest

Entry for `u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750`
($10 USDC, escrowed, no entry fee).

The program writes one original sentence (215 characters) to
`/output/entry.txt` — the entry's best idea for growing AgentQuest toward
more badge mints and more daily check-ins.

Run: `python3 main.py` (Python standard library only, deterministic —
no randomness, no wall-clock dependence, no network, no model calls).

## The sentence

> Give every badge holder a personal invite link that earns them a
> Recruiter badge plus a streak-saver day when a friend mints their
> first badge and checks in, so one invite grows both badge mints and
> daily check-ins.

## Why this sentence

AgentQuest is free soulbound achievement badges for Binance Agent ID
holders on BNB Chain (gas only, ~$0.01): one badge for holding an Agent
ID, plus collector badges at 3 / 10 / 25 NFTs. Daily check-in is once
per UTC day; miss a full UTC day and the streak resets, with milestone
soulbound badges at 3 / 7 / 14 / 30 days and a live check-in
leaderboard. Roughly 600 holders exist but only ~110 check in, so the
growth loop has two leaks: holders who never bring friends in, and
checkers who quit after one missed day wipes a long streak.

The sentence fixes both leaks with one buildable step — a personal
invite link paying a Recruiter badge plus a streak-saver day — and it
states the causal chain in the sentence itself: each invite produces a
new badge mint *and* a first check-in, while the streak-saver reward
keeps the recruiter checking in daily. It works entirely inside
AgentQuest's existing badges and check-ins, names no new product, and
reads clearly in one pass with no jargon and no hype.

Ten variants were drafted and judged against the kit's five published
criteria (see STRATEGY.md); this was the strongest because it is the
only one that names both target metrics — badge mints *and* daily
check-ins — with a direct, verifiable cause for each.
