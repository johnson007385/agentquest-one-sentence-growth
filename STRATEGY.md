# Strategy — One Sentence to Grow AgentQuest

## Research first (from the kit + public sources, 8 Dec 2026)

AgentQuest (zainumq.github.io/agentquest) is a set of free soulbound
achievement badges for Binance Agent ID holders on BNB Chain, gas only
(~$0.01): one badge for holding an Agent ID, three collector badges for
holding 3 / 10 / 25 NFTs from a list of 30 Agent ID collections. Daily
check-in: once per UTC day; miss a full UTC day and the streak resets
(total check-in days never reset). Milestone soulbound badges at streaks
of 3 / 7 / 14 / 30 days. A check-in leaderboard (top 20 by total
check-in days) is live. Check-in days share a 3,000,000 $KONG streak
pool, split pro-rata at the graduation snapshot. Scale at research
time: ~1,223 badges held by ~607 holders, but only ~111 holders check
in (~464 check-in days banked). The sponsor is pushing toward 1,000
unique holders before the Binance Agent ID Hackathon scoring closes
9 Dec 2026.

Two leaks follow from those facts: (a) most holders never recruit —
nothing rewards bringing a friend in; (b) checkers quit after one
missed UTC day wipes a long streak, because the streak is the whole
retention mechanic and losing it feels like starting over.

## The metric and the tie-break (from competition.yaml / RULES.txt)

- Gate: `/output/entry.txt` must be UTF-8 text, 1–240 characters, not
  only whitespace. Invalid entries are never judged and take no prize.
- Judge: an AI model compares two sentences at a time, both orders,
  margin 1–5, no ties. Criteria, most important first:
  1. one sentence with a clear idea for growing AgentQuest toward more
     badge mints and more daily check-ins;
  2. names a step someone could build or run soon (e.g. a change to
     the badge or the check-in flow);
  3. says how the idea brings more badge mints or daily check-ins,
     with a cause that holds up;
  4. works with AgentQuest's profiles, badges and check-ins rather
     than replacing them;
  5. lands on one reading, no jargon, no hype.
  A single idea carried through beats a list of small ones; length for
  its own sake does not count.
- Ranking: Bradley–Terry win rate over the final heat (3 Swiss rounds
  + top-8 playoff). Exact tie goes to the entry that took more playoff
  games between the tied entries, then to the smaller text (fewer
  bytes), then to the earlier receipt — so the sentence is kept tight
  (215 chars) as well as strong.
- Prizes: 1st $4, 2nd $2, 3rd–6th $1 each. Blind rounds: R1 cutoff
  9 Dec 2026 06:49:40 UTC.

## The 10 variants tried (all one sentence, all inside the 240-char gate)

| # | Idea | Chars | Verdict |
|---|------|-------|---------|
| V1 | Monthly streak-saver day stops one missed UTC day wiping a long streak | 183 | Strong on check-ins only; says nothing about mints. Runner-up. |
| V2 | Personal invite link minting a Recruiter badge per friend's first badge | 180 | Strong on mints only; says nothing about check-ins. |
| V3 | **Invite link earning a Recruiter badge PLUS a streak-saver day when a friend mints their first badge and checks in** | **215** | **CHOSEN — only variant naming both metrics with a direct cause for each.** |
| V4 | Day One badge on a holder's first check-in, converting idle holders | 178 | Good cause, but check-ins only; "hundreds" claim is factual (~496 holders never checked in) yet the reward is one-off. |
| V5 | Weekly check-in race, top 10 streaks split a small KONG bonus | 147 | Needs new funding (bonus pool) — weaker on "build or run soon". |
| V6 | One-time streak-freeze token at the 7-day milestone | 173 | Strictly weaker than V1: one-time only, only at day 7. |
| V7 | Opt-in daily reminder one hour before the UTC day ends | 156 | Buildable step is fuzzy (wallet-only product, no contact channel); forgetting is only one cause of misses. |
| V8 | One-hour grace period after UTC midnight | 160 | Helps only edge cases near midnight — weakest cause. |
| V9 | Shareable streak card on every profile | 156 | Cause depends on holders voluntarily posting — indirect. |
| V10 | Live countdown to 1,000 holders + badge for the 1,000th minter | 169 | Time-bound (goal ends 9 Dec), mints only, "race" framing borders on hype. |

## Why V3 wins head-to-head

Against V1 (streak-saver) and V2 (referral): V3 matches them on
criteria 1, 2, 4 and 5, and beats both on criterion 3, because it is
the only variant whose stated cause covers *both* target metrics — the
judge's question is which idea "would most plausibly win AgentQuest
more badge mints and more daily check-ins", and V3 answers the whole
question while V1/V2 answer half of it.

Against V4–V10: V3's mechanism is a single buildable step (invite link
+ two existing-style rewards), its causal chain is direct rather than
hoped-for (each invite *produces* a mint and a check-in; the reward
*keeps* the recruiter checking in), it needs no new funding, no new
contact channel and no new product, and it stays readable in one pass.
No judge-addressed text was added: the sentence wins on the criteria,
and extra framing would only dilute it.
