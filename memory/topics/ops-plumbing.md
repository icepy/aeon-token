---
title: Scheduler and notification plumbing state
description: What actually fires this agent's schedules, what "enabled" in diel-cloud.yml does and does not prove, how a gateway 403 differs from a skill regression and from a 402 balance exhaustion, **why a flapping code sequence (`402`→`max_output_tokens`→`403` in one slot) means the gateway state itself is unstable so no diagnosis can rest on the code alone — `duration_api_ms:0` tells you it never left the gateway, real turns tell you it died mid-session**, **and why two enabled skills failing inside the same 23:00–23:31Z half hour with a byte-identical signature makes the shared gateway the object and any per-skill cron/verbosity fix the wrong layer — plus why a growing `total_runs` denominator makes `chronic` self-reinforcing so "recovered once" never clears it**, why the max_output_tokens failure needs its own fix, the daily-log append-only rule, and the notification-format rules that supersede the old hand-formatting notes.
tags:
  - ops
  - runbook
  - scheduler
  - notify
timestamp: 2026-12-28T18:50:00Z
---

# Scheduler and notification plumbing state

## Schedules now fire — the earlier "never ran" finding is closed

An earlier entry recorded `scheduler.yml` as having 0 runs, with every repo run arriving as
`workflow_dispatch`/`push` — the classic fork symptom, where a forked repo's scheduled workflows
are disabled by default. That is **no longer true**: on 2026-10-21T10:09:10Z a `schedule`-event run
named `scheduler: cron` completed successfully. Scheduled dispatch is live.

Keep the distinction that made the original finding easy to misread:

- `enabled: true` in `diel-cloud.yml` only means the skill is *eligible* to be dispatched. It says nothing
  about whether the scheduler has ever fired, and it does **not** create missing state files.
- A skill with `enabled: true` and no state file has simply never completed a run. `price-alert`
  was in exactly that spot until its state was seeded by hand.
- Diagnose with `gh run list --json name,event,conclusion` and filter `event == "schedule"`. A
  non-zero count there is the only proof the cron path works.
- Manual dispatch is always available: `gh workflow run scheduler.yml`.

## Fleet dispatch — the "never ran" finding is closed

`token-movers`, `defi-overview`, `unlock-monitor` were once recorded as never dispatched. That was
wrong: all three were only enabled in `diel-cloud.yml` at 2026-10-23 09:01Z and their first slot had not
yet arrived. **Before judging a skill "never dispatched", check the `diel-cloud.yml` change time for that
skill's line.** `token-movers` first ran 2026-10-23 12:00Z (single-token on NOTE).

## Catch-up bursts collapse the clock — "when did it run" is not "when is its cron"

`scheduler.yml` uses a slot-debt model (`cron-due.sh` + `CATCHUP_HOURS=12`), so a batch missed
overnight is replayed **all at once**. On 2026-10-28 three skills whose crons sit at 22:00 / 22:30 /
23:45 UTC all fired in the same second, `04:15:45Z` — roughly 5.5 h late but back-to-back.

- **Never read "skill X ran at HH:MM" as its cron time**, and never treat a cluster of same-second
  dispatches as an anomaly or a duplicate-spawn bug. Check `last_dispatch` in
  `memory/cron-state.json` and the `CATCHUP_HOURS` window before calling it a finding.
- A dispatch with no state write-back within ~45 min is `⏳ in flight`, not `failed` — the window is
  wide enough to absorb a 130 s scan plus retries.
- **Orphan entries in `cron-state.json` persist forever.** `arxvi-radar` (a one-off successful run on
  10-26, `total_runs: 1`) matches no skill in `diel-cloud.yml` — a typo for `arxiv-radar` from some past
  dispatch. It never affects scheduling, but it keeps showing up as an unexplainable row whenever the
  status page cross-checks cron state against the skill list. Delete it when a write path is handy.

## Gateway 403 is a window, not an outage — and it self-heals

On 2026-11-06 `defi-overview` failed twice back-to-back (23:00:48Z and 23:30:49Z) with
`api_error_status: 403` and the identical signature `hivemindos: Failed to authenticate. API Error:
403 All target providers failed.` Both runs show **`num_turns: 1` + 0 tool calls + `duration_api_ms: 0`**
— that triple means the request never reached the model, so it is a **gateway-side auth rejection, not
a skill regression**. Do not go looking for a bug in the skill's own logic when you see it.

- **Localise it by window, not by scope**: in the same window `arxiv-radar` 22:06Z, `github-radar`
  22:35Z and `defillama-radar` 00:04Z all succeeded, so the gateway was healthy overall and the 403
  only hit the 23:00–23:31 pair. Acknowledge as WATCH (`cf=2`, below the `cf≥3` red line) and let the
  next dispatch decide.
- **It did self-heal**: the 00:15Z re-dispatch succeeded at 00:36Z and `consecutive_failures` went back
  to **0**. The correct action after two failures is to say the *impact* (here: `market-context.md`
  stayed one day stale, `timestamp` pinned at 11-05T23:20Z) and then wait for the next slot rather than
  escalate. [source: logs/2026-11-07#heartbeat]

### The 23:00–23:31Z slot repeats — treat it as a quota window, not random jitter

2026-11-08 failed at **exactly the same two slots** as 11-06 (23:00:47Z and 23:30:48Z) with the
byte-identical `403 All target providers failed.` signature. Two days, same minute positions, same
error → upgrade the hypothesis from "transient blip" to **a periodic auth/quota window at
23:00–23:31Z**. Adjacent skills in the same window all succeeded (`arxiv-radar` 22:06Z,
`github-radar` 22:33Z, `defillama-radar` 00:04Z), so the gateway is healthy overall — still not a
global outage.

- **Discipline:** when the 403 repeats at a known slot, look at the gateway/quota side, **not** the
  skill's own logic. Do not "fix" the skill for it.
- **It self-healed again**: the third re-dispatch (00:15:45Z) landed at 00:46:26Z, `consecutive_failures`
  back to 0, `success_rate` 0.65. Two independent self-heals now confirm the WATCH-not-escalate call.
- **Impact to record while it lasts**: `memory/topics/market-context.md` goes stale by exactly the
  number of missed days — check its `timestamp`, not the skill's `last_status`. [source: logs/2026-11-09#heartbeat]


### Three failures, two distinct signatures — and the self-heal assumption fell

On 2026-11-10 `defi-overview` reached `consecutive_failures: 3` (first time across the 🔴 line).
Reading each run log separately showed the three failures are **not one bug**:

| Slot | Run | Signature | Tell |
|---|---|---|---|
| 11-09T23:00Z | 42716872115 | `403 All target providers failed` | `num_turns:1`, but `duration_api_ms:824635` (13.7 min before the 403) |
| 11-09T23:30Z | 42721050413 | same 403 | `duration_api_ms:0` (instant reject) |
| 11-10T00:15Z | 42726955929 | **`api_error: max_output_tokens`** | `output_tokens:76298` / limit 128000, `num_turns:95`, `stop_reason:stop_sequence` |

So the 11-09 hypothesis ("the 00:15Z re-dispatch will self-heal") **failed** — the retry died a
different death. The 403 quota window (11-06 / 11-08 / 11-09, same 23:00–23:31Z slots) still holds,
but it is **not the only cause**; the two need separate fixes.

- **Cost is the real damage (first quantification):** the three failures burned ≈ **$10 for zero
  output** — $2.83 (`00:15` run `total_cost_usd`) + $3.79 (`23:00` run) + ~$3 (23:30 run, no exact
  figure). Output-limit failures are the expensive kind: 95 turns before hitting the cap.
- **Not every 23:00 fails** — 11-07's 23:00Z run succeeded. It is intermittent, not a hard block.
- **Fixes proposed, neither applied:** move `defi-overview`'s cron off `0 23`, or add a second
  gateway cascade; fix the output limit by *cutting per-round read/output volume*, not by raising
  `CLAUDE_CODE_MAX_OUTPUT_TOKENS` (that treats the symptom).
- **`duration_api_ms` is a discriminator worth keeping:** `0` = never left the gateway (auth
  rejection); thousands of ms + `num_turns:1` = the request ran and *then* failed. Same status code,
  different layer. [source: logs/2026-11-10#heartbeat]

### The circuit breaker closes the retry path — "wait for the retry to self-heal" stops working

On 2026-11-11 `defi-overview` reached `consecutive_failures: 4` and the self-heal assumption was
falsified **in a new way**: the retry channel itself was shut off.

- **2026-11-10T23:00Z** still `403 All target providers failed`, but now `duration_api_ms: 0` +
  `num_turns: 1` + `total_cost_usd: 0` + `output_tokens: 0` → the request never left the gateway.
- **The 30-minute retry never ran.** Scheduler log, verbatim: *"Circuit breaker OPEN: defi-overview
  (4 consecutive failures) - skip, next probe in 330m"* (11-10T23:30Z), then `next probe in 270m`
  (11-11T00:30Z). Reading `scripts/breaker.sh` + `.github/workflows/scheduler.yml:250-275`: once
  `consecutive_failures >= BREAKER_THRESHOLD` (default 3), **both** the retry and the cron match sit
  behind the gate; a run is released only when `MINUTES_SINCE >= COOLDOWN_MIN` (default 360m) **and**
  `slot_owed=1`. `RETRY_LIMIT = BREAKER_THRESHOLD`, so past the line even the 30-min retry is refused.
- **This retroactively explains every earlier self-heal.** Slot-by-slot history: 11-02 fail → 23:30
  success; 11-06 fail → next-day 00:15 success; 11-08 fail → next-day 00:15 success; **11-09 fail →
  23:30 fail → 00:15 fail (`max_output_tokens`)**; 11-10 fail → breaker skip, no retry at all.
  **The retry was the self-heal mechanism.** When 11-09's retry died on the output cap, `cf` climbed
  to 4, tripped the breaker, and closed the only path that had ever worked.
- **Shape upgrade:** the 23:00Z slot has failed 5 of 6 times since 11-06 (only 11-07 succeeded),
  down from a 100% success rate across 10-29–11-01. The current combination — tripped breaker
  allowing one probe a day, at the very slot that 403s most — is no longer intermittent jitter;
  **it is structurally stuck.**
- **Two separate fixes, neither applied:** ① move the cron off `0 23` (the only action that dodges
  the 403 window without depending on a retry); ② cut per-round read/output volume for the
  `max_output_tokens` failure (raising `CLAUDE_CODE_MAX_OUTPUT_TOKENS` treats the symptom).
- **The real cost is the stale artifact, not the wasted spend:** `memory/topics/market-context.md`
  `timestamp` is pinned at `2026-11-09T00:30:00Z` → the macro snapshot is 2 days old. Check the
  topic's own `timestamp`, never the skill's `last_status`.
- **Operational lesson (generalises past this skill):** a `cf`-based breaker that shares its
  threshold with the retry limit **converts a recoverable intermittent failure into a permanent one**.
  When you see "it used to self-heal, now it doesn't", check whether the breaker tripped before
  assuming the failure got worse. [source: logs/2026-11-11#heartbeat]

### Recovery ≠ fixed: `defi-overview` keeps coming back, and the mechanism is the ordinary retry

2026-11-12 heartbeat: `last_success` = 11-11T23:22:51Z, `consecutive_failures` 4 → 0. The skills
status page moved 🔴 DEGRADED → 🟡 WATCH, **not** 🟢 OK.

- **Correction (2026-11-13): the 11-11 recovery was NOT a 360m breaker probe.** The 11-12 night
  repeated the same 23:00 + 23:30 double failure, and the scheduler log at 00:00:58Z reads
  `Retrying failed skill: defi-overview (failed 30m ago)` → success at 00:11:57Z. That is the
  plain 30-minute retry, gated only by `CONSEC < RETRY_LIMIT`. **Always read the retirement
  decision out of that run's own scheduler log — do not inherit last round's explanation.** The
  two mechanisms mean opposite things: a probe implies the breaker already tripped; a retry
  implies it has not.
- The distinction is load-bearing because `RETRY_LIMIT = BREAKER_THRESHOLD = 3`. Any two
  consecutive nights of the 23:00+23:30 double failure push `cf` to 3, the retry path closes,
  and the skill is back to one probe a day inside the worst 403 band — the 11-08→11-10 trap.
- Both root causes are still in place after four nights of this: cron fixed at `0 23` (inside the
  403-heavy 23:00–23:31Z band) and per-round output volume still over the 128k cap. The only
  actionable item is the cron move, and it is an operator config decision.
- **Margin, as of 2026-11-13:** `defi-overview` success rate is **0.56 (19/34)** — one more long
  bad stretch crosses the `<0.5` chronic line (`total_runs >= 5` already satisfied). That is the
  score-level argument for moving the cron, not a new mechanism.
- **Generalise the status rule:** a skill recovering on its own does not clear the finding while
  the cause stands. Keep the artifact-staleness check (`market-context.md`'s own `timestamp`)
  until a fix lands.
- A health-scorer issue thread (`#13 health: defi-overview`) did **not** auto-close on recovery —
  its `updatedAt` tracks the latest failure, not the recovery. Thread state and `cron-state.json`
  are decoupled; closing belongs to `skill-health`, not to whatever skill notices the mismatch.
  [source: logs/2026-11-12#heartbeat, logs/2026-11-13#heartbeat]

### `403` → `402`: the error code changed family, and the self-heal no longer applies

2026-11-14 heartbeat: **both** `defi-overview` (cf=3) and `github-radar` (cf=3) are in breaker trip.
Scheduler run `43534664526`, verbatim: `Circuit breaker OPEN: defi-overview (3 consecutive failures)
- skip, next probe in 331m` / `Circuit breaker OPEN: github-radar (3 consecutive failures) - skip,
next probe in 301m`. Every prior round in this file was about `403`; this one is `402`.

| Run | Skill | Slot | Turns | Cost | Signature |
|---|---|---|---|---|---|
| `43519867759` | github-radar | 11-13T22:30Z | **6** | **$0.176** | `402 All target providers failed` |
| `43523845097` | github-radar | 11-13T23:00Z | 1 | $0 | same 402, `duration_api_ms:0` |
| `43527668402` | github-radar | 11-13T23:30Z | 1 | $0 | same 402, `duration_api_ms:0` |
| `43523835067` | defi-overview | 11-13T23:00Z | 1 | $0 | same 402 |
| `43527662024` | defi-overview | 11-13T23:30Z | 1 | $0 | same 402 |
| `43531239772` | defi-overview | 11-14T00:11Z | **119** | — | **`max_output_tokens`** (128k), 580s |

- **`403` is a window that self-heals; `402` is a balance that does not.** The 22:30 github-radar run
  burned 6 turns and $0.176 *before* returning 402 — credit ran out mid-session, not a door
  rejection. That is the discriminator: a 402 arriving **after** real turns = balance exhaustion;
  a 402 at `num_turns:1` / `duration_api_ms:0` = already empty when the request was composed.
- **Consequence for the breaker:** its ~5h auto-probe exists to catch windows that reopen. It cannot
  reopen a balance. Both skills will keep failing every probe until the gateway credit is topped up
  or `gateway.provider` is re-pinned. **"Wait for the probe" is the wrong reflex for a 402.**
- **`duration_api_ms: 0` still discriminates, and now across three codes** (403 auth reject, 402
  empty balance, and the non-gateway `max_output_tokens` which shows thousands of ms). Same read as
  the 11-10 note above; only the code label moved.
- **`defi-overview` failed for two independent reasons within 3h** — 402 at 23:00/23:30, then
  119 turns before hitting the 128k cap at 00:11. The 00:11 attempt proves the output-volume bug is
  real independently of the gateway: **even with credit, this skill's single-round output is over
  the cap.** Two fixes, neither applied: move cron off `0 23`, and cut per-round volume.
- **Margin:** `defi-overview` is **0.51 (19/37)**. Two more consecutive failures → 19/39 = 48.7%
  crosses `<0.5` (19/38 = 50.0% does not satisfy `<`).
- **Scorer threads stay open and pile up:** `#9` got three regression comments (22:33/23:01/23:31Z),
  `#13` three (23:01/23:31Z + 11-14T00:11Z), one per failed run — same decoupling noted above.
  [source: logs/2026-11-14#heartbeat]

#### Correction (11-15): the code itself flaps — do not diagnose from one code

The 11-14 conclusion ("`402` = balance, it will not self-heal") was too strong. Three-day sequence
for the **same** skill: `402` (11-13T23:00) → `402` (11-13T23:30) → `max_output_tokens` (11-14T00:11,
119 turns) → back to **`403`** (11-14T23:00, run `43651034939`: `api_error_status: 403`,
`duration_api_ms: 0`, `num_turns: 1`, 0 tool calls, `$0`).

- **Two different codes for one skill inside one 23:00Z slot, three nights running = the gateway's
  own routing/credit state is flapping.** The signature still discriminates *where* it failed
  (0 ms = request never left the gateway; real turns = died mid-session), but **the code does not
  identify a cause.** Stop inferring "top up the balance" from `402` alone.
- **The operator decision does not change** (top up credit, or re-pin `gateway.provider`) — only the
  confidence in "waiting is useless" does. Report the sequence, not the single code.
- **`github-radar` self-healed on its own** (11-14T22:30 run `43648482742` `success`, cf back to 0,
  81% = 39/48) — so the two-skill trip was not one shared outage.
- **`defi-overview` now sits at exactly 0.50 (19/38).** The chronic rule is `success_rate < 0.5`
  (strict) and `total_runs >= 5`, so 19/38 does not qualify; **one more failure → 19/39 = 48.7%
  crosses it.** One loss away, not two.
- **Staleness has a downstream cost:** `market/topics/market-context.md` is pinned at
  `2026-11-13T00:15:00Z` (48.3h), because every `defi-overview` round since has failed before the
  write. Any judgement citing it is quoting two-day-old macro readings. `github-radar` recovery did
  not touch it — only `defi-overview` refreshes it.
  [source: logs/2026-11-15#heartbeat]

#### Update (11-16): the flap converged, the chronic line was crossed

- **The code sequence stopped flapping and settled on `403`:** `402`→`402`→`max_output_tokens`→
  `403`→`403`. The 11-15 reading ("do not diagnose from a single code") still stands — convergence on
  one code is *not* a diagnosis. The last failure (`run 43772461867`, 11-15T23:01Z, job 26 s:
  `23:01:06→23:01:32`) carries `Gateway cascade failed (hivemindos): Failed to authenticate. API Error:
  403 All target providers failed` — authentication is named, but a cascade across all providers can
  still be quota, routing or key state. **Cause remains undetermined.**
- **`defi-overview` crossed the chronic line: 49% (19/39), `consecutive_failures=5`,** so
  `success_rate<0.5` ∧ `total_runs>=5` now holds. The 11-15 note said "one more failure crosses it";
  that failure happened.
- **Staleness compounds:** `market-context.md` is now 72h stale (`2026-11-13T00:15:00Z`). Because
  `defi-overview` is its only writer, the freeze grows by a day per failure — treat any citation of it
  as a three-day-old reading.
- **A queued PR can invalidate a skill's own numbers.** PR #25 (word-list downgrade) crossed the 24 h
  stalled line; while it is open, `arxiv-radar`'s 「低频探针 N=0」 is the status light for *an
  unmerged change*, not a reading about the corpus. See [lessons](/topics/lessons.md#arXiv-检索arxiv-radar).
  Do not self-merge a config decision; log it as WATCH.
  [source: logs/2026-11-16#heartbeat]

#### Update (11-17): it is one shared gateway, not two skill regressions

On the night of 2026-11-16 two *enabled* skills failed inside the same half hour with a byte-identical
signature (`hivemindos: Failed to authenticate. API Error: 403 All target providers failed`):
`defi-overview` at 23:01:11Z (cf 5→6, 19/40 = 48%) and `github-radar` at 23:31:22Z (cf→3, 40/52 = 77%,
last success 11-15T22:33:23Z — so its 第 28 轮 produced nothing at all, which is *not* a zero-hit round).

- **The discriminator is the same window, not the same skill.** In that window `arxiv-radar` (22:06Z),
  `memory-flush` (18:05Z) and `defillama-radar` (11-17T00:09Z) all succeeded → the gateway is
  **intermittently rejecting**, not down, and this is **not** a single-skill regression. Earlier rounds
  framed `defi-overview` as an individual case and proposed moving its cron or trimming its per-round
  output; with two skills hit at once, those are **low-level fixes on the wrong object**. The object is
  the shared HivemindOS gateway (quota / auth / routing — still undetermined which).
- **The design intent puts the fleet inside the failure band.** The 23:00–23:31Z slot is exactly where
  `defi-overview` (23:00) and `github-radar` (22:30 dispatch, 23:31 fail) run. Any future "batch the
  nightly skills after 23:00" plan re-creates the same collision.
- **A growing denominator makes `chronic` self-reinforcing.** `defi-overview` went 19/39 → 19/40
  because a failure increments `total_runs` while the numerator stays put — every further failure
  pushes `success_rate` further below 0.5. So "recovered once" does **not** clear it; only a run of
  successes lifts the rate back over the line. Read the pair `(num/den)` before calling a skill fixed.
- **Downstream state keeps aging:** `market-context.md` pinned at `2026-11-13T00:15:00Z` → ~96 h. Only
  `defi-overview` writes it, so the freeze grows a day per failure. Do not cite it as current.
- **PR queue is empty and the earlier WATCH items are closed:** PR #25 merged 2026-11-16T01:10:30Z
  (word-list downgrade — the 「低频探针 N=0」 status light went green, judgement closed) and PR #27
  (the 50-commit upstream sync, a watermark-only change) merged 2026-11-16T11:42:57Z.
  [source: logs/2026-11-17#heartbeat]

#### Update (11-18): the shared-gateway reading was half wrong — the other half is max_output_tokens

One full run log (`44195522715`, 2026-11-17) settles it for `defi-overview`: `num_turns: 138`,
`output_tokens: 147604` against `maxOutputTokens: 128000`, 1026 s, $4.88, cache_read 7.1 M,
`permission_denials: []`, `terminal_reason: api_error`, `api_error: max_output_tokens`.

- **The two diseases are distinguishable in one line each — do not merge them.** A gateway refusal is
  `num_turns: 1` with 0 tool calls and `duration_api_ms: 0` (request never left). A token-ceiling death
  is a *large* `num_turns` plus `output_tokens` at/over the limit — the session ran fine for 138 turns
  and died while writing. The 11-17 note framed the two skills as one shared-gateway object; that was
  **true for the 403 signature and false for this failure**, which is not a gateway refusal at all.
- **The "move the cron off 23:00–23:31Z" fix lost its object.** Last night's run started 23:01:01Z and
  ended 23:18:45Z — the whole session inside the allegedly bad band, gateway reachable throughout. The
  403 band did not reproduce. Any later "batch the nightly fleet after 23:00" concern is unfounded
  *for 11-17*; keep it as a hypothesis, not a standing rule.
- **`github-radar` self-healed:** success 11-17T22:36:40Z, cf 3→0, 41/53 = 77%, and its 第 28 轮 was
  actually produced on 11-17 (see [github-radar](/topics/github-radar.md)). So "two skills hit the same
  wall" no longer holds as a diagnosis. Health issue `#9` was never revisited after the recovery —
  **issue thread state and dispatch state are decoupled** (same lesson as 11-12, now with a second case).
- **The chronic counter is still sliding:** `defi-overview` cf 6→7, `total_runs` 41, 19/41 = **46%**
  (48% → 46%). Third consecutive round where only the denominator moved. `market-context.md` frozen at
  `2026-11-13T00:15:00Z` = ~120 h, single writer still `defi-overview`.
  [source: logs/2026-11-18#heartbeat]

#### Update (11-19): the output-budget fix worked on its first try — but the chronic counter is still red

- **`defi-overview` self-healed: `last_success=2026-11-18T23:14:04Z`, `last_dispatch=23:00:44Z`,
  `consecutive_failures` 7 → 0, `total_runs` 41 → 42.** The previous round died at `num_turns:138` /
  `output_tokens:147604` vs 128000; this round logged **48 tool calls**, all data pulling aggregated in
  python with only summary lines printed. Same-day diagnosis → same-day fix → success. **This is the
  positive control for the 11-18 entry: the "large `num_turns` + tokens at ceiling" disease is fixable
  by squeezing per-turn I/O; it does not require a provider change.**
- **`market-context.md` unfroze:** `2026-11-13T00:15:00Z` → `2026-11-18T23:10:00Z`, ending a ~120 h
  freeze. Third full lifecycle sample of "single writer dies ⇒ derived file freezes." **Recovery of
  writes ≠ recovery of success rate — record them separately.**
- **The success rate is still 20/42 = 48%, below the 50% chronic line, so it stays in the chronic
  bucket this round.** A 42-run mean cannot be moved by one green night. `STATUS_PAGE` moved
  🔴 DEGRADED → 🟡 WATCH, not 🟢. Rule unchanged from 11-14: several consecutive green runs before
  calling it a durable fix.
- **Remaining orphan: `arxvi-radar`'s cron-state row (22nd consecutive round).** `diel-cloud.yml` has zero
  mentions of that skill, but `state` still holds a `total_runs:1` record from 10-26.
  [source: logs/2026-11-19#heartbeat]

#### Update (11-20): second consecutive green — the arithmetic now says one more success clears the line

- **`defi-overview` green again: `last_success=2026-11-19T23:10:25Z`, `last_dispatch=23:00:51Z`,
  `consecutive_failures` stays 0, `total_runs` 42 → 43.** Two consecutive green rounds since the 11-18
  fix — the 11-19 "several consecutive greens before calling it durable" bar is now two-thirds walked.
  `market-context.md` written again, so the ~120 h freeze has not recurred.
- **Success rate 20/42 = 48% → 21/43 = 49%.** The denominator gains +1 every round and the numerator only
  on success, so **one more green run takes it to 22/44 = 50.0% and out of the chronic bucket.** Until
  then it stays red; a green run that does not happen also keeps it under. **This is the only quantified
  forward movement this round.**
- **`consecutive_failures` does not decay when a skill is disabled.** Three rows sit at cf≥3 —
  `price-alert` cf=5, `onchain-monitor` cf=4, `token-movers` cf=3 — but all three are `enabled: false` in
  `diel-cloud.yml` with last dispatch stuck at 10-25, and one shared error signature (`hivemindos 403 All
  target providers failed`, a gateway-layer refusal). **Read: the cf counter is a ledger, not a status
  light — it says the 10-25 gateway outage was never reconciled, not that anything is failing now.**
  [source: logs/2026-11-20#heartbeat]

#### Update (11-21): third consecutive green — the line is crossed, but only as a hairline

- **`defi-overview` 22/44 = 50.0%, out of the chronic bucket.** `last_success=2026-11-20T23:09:22Z`,
  `last_dispatch=23:00:52Z`, cf **0**, `total_runs` 43 → 44. The 11-18 "cut the single-round output"
  fix has now paid off three rounds running (11-18 / 11-19 / 11-20), and the arithmetic both earlier
  heartbeats predicted ("one more green ⇒ 22/44") landed.
- **50.0% is standing on the line, not clear of it.** The ladder tests `success_rate < 0.5`, so 50.0%
  passes by exactly zero. **The next failure is 22/45 = 48.9% (straight back to 🔴), the next success
  23/45 = 51.1%.** 22 of the 44 failures are almost all one 7-round losing streak (11-14 → 11-17), so
  the mean needs *weeks* to move away from the threshold. **Read `defi-overview` by cf and the last three
  rounds only — never by the 44-round mean.**
  [source: logs/2026-11-21#heartbeat]

#### Update (11-22): clear of the line at 51.1%, and the MEMORY-lag watch-item is retired

- **`defi-overview` is now genuinely off the chronic line: 23/45 = 51.1%**, cf **0**, four consecutive
  greens (11-18 → 11-21). The 11-21 rule applies as written — **cf 0 + last three rounds green = no
  fault; the 45-round mean is no longer a criterion.**
- **The "MEMORY 待盯 line is stale" watch-item is structural timing, not a bookkeeping miss.** The
  line is written only by the 18:00 `memory-flush`, while `defi-overview` runs at 23:00 — so the
  line is *necessarily* one day behind any new round. 11-21 flagged it 🟡 only because the recorded
  number (49%) had been contradicted; from 11-22 on, a number that was accurate at consolidation time
  and merely superseded later is normal. **It no longer counts as a P2 watch-item and no longer tints
  the status page.** Any future staleness of that line is expected and should not be re-reported.
- **`STATUS_PAGE` 🟡 WATCH → 🟢 OK** on this basis; the only P1 residue is nine scorer-generated
  `health: <skill>` issue threads with no labels and no urgent/critical/high severity (three point at
  disabled skills = dead threads, six at self-healed skills = unclosed threads). PR queue empty,
  twentieth consecutive day.
  [source: logs/2026-11-22#heartbeat]

## Reading `gh run view --log`: colour-escaped lines are the script body, not output

2026-11-14 heartbeat burned two attempts grepping `gh run view --log | grep -i error` and got
nothing but the workflow YAML echoing itself back (`^[[36;1m…` lines).

- **The discriminator:** any log line still carrying ANSI escapes (`^[[36;1m`, `^[[0;1;31m`) is the
  *script source* echoed for the run header — it is never program output. Filter it out first:
  `grep -v "36;1m"`, then look for `claude exited` / `api_error_status` / `Circuit breaker OPEN`.
  [source: logs/2026-11-14#heartbeat]

## WebSearch is unavailable in this fleet — do not treat "no headlines" as a null result

Confirmed 2026-11-13 (fifth consecutive round): in-run `WebSearch` calls return a
no-tool/no-browsing notice rather than results. `defi-overview` has logged `websearch=fail` every
round since 2026-11-09 and deletes its macro-catalysts section as a result.

- **Consequence:** any check that depends on independently verifying a third-party headline cannot
  be satisfied in-run. The `narrative-brief` scorer flag `unverifiable_claim` (score 2 on
  2026-11-09 and again on 2026-11-12, filed to `#18`) is not fixable inside this repo — that skill
  only sha256-dedups and forwards Grok-written text, and the verifying tool is absent.
- **Working substitute for causes, not for headlines:** RSS + `WebFetch` (CoinDesk
  `arc/outboundfeeds/rss/`) and DefiLlama `hallmarks` both worked where WebSearch did not.
  [source: logs/2026-11-13#heartbeat, logs/2026-11-05#defi-overview]

## A skill's frontmatter `var:` default is NOT injected into the run

Every skill declares a `var:` default in its frontmatter (e.g. `skills/github-radar/SKILL.md:7` →
`var: "days:7"`), and the body reads "default 7". **That value never reaches `$var` at runtime.**
An unset `var` arrives empty, so the skill falls through to *whatever the script hardcodes* —
`skills/github-radar/scan.py:184` sets `DAYS = 30`. `scan.py:193` only overrides it when `days:N` is
explicitly passed.

Consequence: the belief "github-radar runs daily on a 7-day window" was never true on the dispatch
path. The 7-day runs that got recorded were manual `days:7` invocations from inside a run. Round 9
(7d) and round 10 (30d) are therefore **not comparable** — the 2106 → 35 → 16 funnel in round 10 was
produced by a different window, not by a change in the topic.

- **Check the script's default, not the frontmatter's, when reasoning about what a scheduled run
  actually measured.** Frontmatter `var:` is documentation and a default for the *manual* path.
- Any cross-round comparison that changes window must state the window in the same breath as the
  numbers. A funnel delta across two windows is a window effect until proven otherwise.

## Nothing merges PRs — `auto-merge` is off, so a write-mode skill's output can stall indefinitely

`diel-cloud.yml` has `auto-merge: { enabled: false }`. That skill is the only thing in the fleet that would
merge; with it disabled, **every PR a write-mode skill opens sits until a human merges it.** This is a
structural stall, not "wait a while".

Observed cost (2026-11-02): `defi-overview` opened #21 (10-31) and #22 (11-01); both went
`CONFLICTING`/`DIRTY` and neither merged, so `memory/topics/market-context.md` on `main` stayed at
`timestamp: 2026-10-30T23:05:00Z` — **~73 h stale** while two newer snapshots existed on branches.
Both were merged by hand on 11-02; the staleness was invisible from the skill itself, which reported
success each run.

- **Diagnose by reading the target file's `timestamp:` on `main`, not by reading run status.** A
  write-mode skill can be green every run and still have nothing reach `main`.
- **Before blaming a script bug for a conflicting PR, reproduce the merge locally** with full history
  (`git merge-tree --write-tree`) — GitHub's `CONFLICTING` flag and a local merge of `prNN` disagree
  in practice (#22 showed `CONFLICTING` on GitHub but merged clean locally).
- **A conflict on a `memory/` file is usually two writers, not two features.** #21's `lessons.md`
  hunk was superseded by the version `memory-flush` had already merged; the right call was to close
  it, not to resolve the hunk.

## `eyebrowlock.json` drifts from local `__pycache__` — clean it before `eyebrow scan`

`ci-skill-integrity` runs `eyebrow verify --ci`, which compares each skill's `files` list and
`contentHash` against the committed `eyebrowlock.json`. If the lockfile was regenerated on a machine
where the skills had been executed, `skills/*/__pycache__/*.pyc` exists on disk and `eyebrow scan`
writes those `.pyc` entries into the lockfile. A CI runner never has them, so **every later run
drifts** — the failure looks like skill content changed, but nothing in the skill did.

Observed 2026-11-03: `eyebrow scan` picked up 4 `.pyc` files into `files`; deleting the local
`__pycache__` directories and re-scanning produced a lockfile without them and `verify --ci` went OK.

- **Regenerate the lockfile only from a tree with no `__pycache__`** — `find skills -name __pycache__ -prune -exec rm -rf {} +` first, then `eyebrow scan`.
- **Do not "fix" this by making the manifest generator skip `.pyc`.** `bin/generate-skills-json` and the eyebrow tooling are upstream system files; patching them to compensate for a dirty working tree reverts on the next sync and hides the real cause. Same class of mistake as the `count_files` patch that was reverted the same day (`523bfe02`).
- A real `eyebrow verify` failure can also be legitimate content drift / capability expansion (new `api.` hosts in a skill). Read the reported entries before assuming the `.pyc` cause.

## Daily logs are append-only — `Write` on an existing `memory/logs/*.md` is destructive

`memory-flush` wiped a whole day of logs on 2026-11-03: it called `Write` on `memory/logs/2026-11-03.md`
to add its own entry, and the six sections already in that file (defillama-radar / heartbeat /
merge-conflict-cleanup / narrative-brief, plus their under-the-hood rows) were replaced by the single
new section. `git status` showed the file as `M` and `git show HEAD:` still had the original, so
`git checkout HEAD -- memory/logs/2026-11-03.md` restored all 63 lines; the flush entry was then
re-added with `Edit`.

- **Never call `Write` on a daily log that already exists.** Check with `Glob` first, then `Read` +
  `Edit` to append. `Write` is only safe for the *first* write of a given UTC day.
- **Recovery is `git checkout HEAD -- <path>`, then append again** — do not try to reconstruct the
  lost sections from the other skills' outputs.
- The log is the audit trail the health loop and every `[source: logs/…]` tag point at, so a silent
  overwrite breaks citations for runs you did not touch.

## Unstaging is `git restore --staged` — `git reset --hard` wipes work you already wrote

2026-11-11 `defi-overview`: after writing three memory files, the run wanted to undo a `git add`.
It ran `git reset --hard HEAD`, which discarded the working-tree contents of `market-context.md`,
`lessons.md` and that day's log. Recovery only worked because `.tmp/` still held 37 raw JSON payloads
and every calculation script, so all three files were rebuilt from cached data.

- **To unstage, use `git restore --staged <file>`.** `git reset --hard` is for discarding *content*,
  not staging — it rewrites the working tree and takes unrecoverable edits with it.
- `git reset` (mixed, no `--hard`) also unstages and leaves the tree alone; `--hard` is the only
  variant that destroys content.
- The blast radius is worst exactly where this fleet writes: memory files are the state store, and
  there are no PRs or branches protecting an uncommitted write. [source: logs/2026-11-11#defi-overview]

## Restarting a parked watch — seed the cursor first

Base reads go through `base.gateway.tenderly.co` (`eth_getLogs` capped at 1,000 blocks); the RH 4663
chain needs no key. Data-shape caveats live in [lessons](/topics/lessons.md#行情取数形状defillama--coingecko).

**A watch that is switched back on must first get a `memory/on-chain-state.json` entry with
`last_block` set to the current block** — otherwise the first run replays the entire historical log
range and every old event arrives as if it were new. The 10-25 parked DEUS/NOTE watches still have
the stale `memory/on-chain-state.json.new` leftover; deal with it before re-enabling anything, not
before.

## Watchlist rationale

Base watches sit at $200/$250. NOTE watches sit at $500 — deliberately low because NOTE events are
sparse and sensitivity matters more than noise control there. The NOTE timelock watch carries no
`event_topics` filter because all three event kinds (scheduled / executed / cancelled) are wanted.
Retired watches are left as commented blocks in `memory/on-chain-watches.yml`: the `NOTE` token
itself (too noisy) and `NOTE staging 0x69bb` (repeatedly zero-activity).

## Notifications: write plain Markdown, do not hand-format

`./notify` renders each channel itself (`scripts/notify_format.py` normalizes Markdown into
Telegram's safe HTML subset and auto-chunks at ~3900 chars with `[i/N]`). So the correct habit is
ordinary Markdown — `##` headings, `**bold**`, `-` bullets, `| tables |`, fenced code, `[label](url)`.

This supersedes any older hand-formatting rules for Telegram (the "no `#`, no tables, wrap nothing
in `>`" list). Those rules describe a legacy parse_mode problem that the formatter now solves; hand
formatting for the transport is wasted effort and loses structure.

Editorial choices still matter: keep it terse because the operator wants signal, not because of a
transport limit. Use `x.com/handle` instead of `@handle` so nobody gets pinged.

## Multi-line notifications

Use `./notify -f path.md`. Do **not** use `./notify "$(cat file.md)"` — long multi-line argv trips
the sandbox. Short bodies containing `test`/`ping`/`debug`/`trace` are suppressed as diagnostic
probes, so a "test" message is not a delivery check.

## Permission layer: state writes and file copies

Writing skill state from Bash is unreliable in this harness, and the failure looks like a skill bug
rather than a permission rule:

- **`jq -f` is refused** as a "dangerous flag". Use `jq empty` / `jq -e` for *validation* only; do
  the actual rewrite through `Write` or a `node` one-liner.
- **`cp` into the repo requires interactive approval**, so a `.bak` roll silently does not happen.
  `price-alert` went eight consecutive runs on 2026-10-22 with a stale backup (21:01–23:01Z all say
  "`.bak` still not refreshed"), and the 12:01Z run's denial left the backup a full run behind.
- Preferred pattern that does work: build the new JSON in `node`, write a tmpfile, re-parse it to
  validate, then `os.replace` / atomic rename. Confirm with `jq empty` afterwards and log
  `STATE_VALID`.
- Write the state file directly with `Write` rather than trying to shell-copy the old one first. A
  missing backup is survivable; a half-written state file is not.

## `diel-cloud-update` can report `CLEAN-MERGE 4` and have changed nothing

2026-11-16: the plan counted 4 `CLEAN-MERGE` files (`.github/workflows/aeon.yml`,
`.github/workflows/messages.yml`, `AGENTS.md`, `apps/dashboard/lib/skill-icons.data.ts`), the 3-way
merge exited 0 for all four, and `apply` returned `AEON_UPDATE_APPLIED` — but `git diff --stat HEAD`
was **empty**. The whole 50-commit sync was the `baseline_sha` bump alone.

Why: PR #24 (the prior sync) was closed unmerged while its *content* reached `main` in a catalog
commit. So the local tree already carried upstream's HEAD content; a 3-way merge of identical
`local`/`head` produces no hunks, which the plan still records as `CLEAN-MERGE`.

**Reading rule:** a non-zero `CLEAN-MERGE`/`CLEAN-UPDATE` count is *not* evidence of synced content.
After `apply`, check `git diff --stat HEAD`; if it lists only `memory/topics/diel-cloud-update-state.json`,
the run was a watermark advance — say so in the PR body instead of implying 4 fixes landed.

Two related traps found the same run:

- **A staged `D` on a generated file reads as `deleted-locally`.** The session opened with
  `AGENTS.md` deleted-and-staged, so the first `plan` classified it `CONFLICT deleted-locally`. After
  `git checkout -- AGENTS.md` the same plan returned `CLEAN-MERGE` and conflicts dropped 7→6. Run
  `git status` before trusting a `deleted-locally` verdict on a file upstream generates.
- **Perpetual doc conflicts are a `keep_local` miss, not drift to reconcile.** All 6 conflicts were
  the same upstream 87→92 skill-count edit against a fork that legitimately ships 96. Adding
  `"keep_local": ["docs/**", ".github/README.md"]` to the state file stops the list regrowing every
  run (`.gitignore` is worth keeping visible until upstream stops editing it).

## Update (11-23): the same zero-delta sync, and the skill-count conflicts are now counted

2026-11-23 sync `7b20c95..f94f39e` (13 upstream commits): plan `CLEAN-MERGE 3 / CONFLICT 5 / OPERATOR 6`,
and again `git diff HEAD --stat` was empty outside the state file — the three CLEAN-MERGE targets
(`.github/workflows/aeon.yml`, `.github/workflows/messages.yml`, `apps/dashboard/lib/skill-icons.data.ts`)
were already byte-identical locally, verified by sha256 against upstream's contents API. Same mechanism
as 11-16: local hand-syncing had run ahead of the baseline, so 3-way merge saw identical sides.

Two things this round clarifies:

- **The doc conflicts now track the catalogue count, not a fixed number.** All 5 conflicts are the
  92→93 skill count in `.github/README.md`, `docs/aeon-setup.md`, `docs/assets/hero-animated.svg`,
  `docs/examples/README.md`, `docs/skill-packs.md` — the delta is the newly added `icp-mcp` skill
  (Crypto & Markets 22→23). **The count moves every time upstream adds a skill, so the `keep_local`
  glob (`docs/**`, `.github/README.md`) is the only fix that stops it recurring**, not a one-off number edit.
- **`OPERATOR` entries are not conflicts and never land.** `diel-cloud.yml`, `catalog/*.json`, `eyebrowlock.json`
  are held for the operator by design; their presence in the plan should not be read as pending work.

PR #28 opened at `f94f39e`, `pending_conflicts` 6 (the 5 doc files plus the long-carried `.gitignore`).
`AGENTS.md` was deleted-in-worktree before the run — pre-existing drift, not this skill's output.
The clone is `--depth=1` (`.git/shallow`), so all history judgements route through `gh api compare`.
[source: logs/2026-11-23#aeon-update]

## Update (11-27): two consecutive `defi-overview` failures under **two different** signatures

11-26 23:00Z 那轮 23:31 报 `hivemindos: timeout`；23:45 的重试 23:54 报 `403 All target providers failed`
（`num_turns: 11`、`duration_ms: 485852`、`api_error_status: 403`、`terminal_reason: api_error`、
`permission_denials: []`）。**`num_turns: 11` + 有 tool calls + 无权限拒绝 ⇒ 不是 skill 自身回归**，是网关层；
`consecutive_failures` 2、`last_success` 停在 11-25T23:10Z。00:15 dispatch 的第三轮 `in_progress`。

**判据（本轮新样本）：同一 skill 连续失败可以出自不同签名 —— `timeout` 属网络层、`403` 属鉴权/路由层，
因此不能用「签名相同」当「根因相同」的前提，也不能反过来用签名不同就断定根因不同。** 真正可用的对照是
**跨 skill**：`hivemindos 403` 同时打挂 `price-alert` / `onchain-monitor` / `token-movers`（10-25）才是
「共享依赖」的正样本。这与 11-15 记的「code 自己会 flap（`402`→`402`→`max_output_tokens`→`403`）」同源：
**单看一个 code 永远不能指认原因，只能看去没去网关（`duration_api_ms:0` + `num_turns:1` = 没出门）。**

`STATUS_PAGE` 因此升到 `DEGRADED`（`defi-overview` 行 ❌，注明 retry in flight），已发 `--severity critical`
通知。同轮 `27/51 = 53%`，cf≥3 与 `success_rate<0.5` 两条 🔴 判据均未触发 —— **状态页颜色由「本轮有 P0 flag」
决定，与成功率是否脱线无关，两者分开记。** 另：P1 队列 `[]` 连续第二轮空，9 条 GitHub open issue 全无标签。
[source: logs/2026-11-27#heartbeat]

## Update (11-25): PR #28 merged 04:13Z — the stalled-PR flag cleared itself

`diel-cloud-update` 11-23's sync PR (#28, opened 11-23T11:06Z) was **merged 2026-11-25T04:13:55Z**, 41 hours after
opening. `heartbeat` had flagged it at 37.4h/37.7h as **P1 stalled** and sent the first warn notification of
the week (11-25T00:31Z) — the finding was correct at the time and cleared 3.5h later with no action by the
skill. **Reading rule: a stalled-PR P1 is self-clearing once the operator merges; do not carry it into the
next round as a still-open item without re-querying `gh pr view`.** Also note the queue has been non-empty two
days running — 「PR 队列空」 is the exception, not the default.

`defi-overview` reached **26/48 = 54.2%, cf 0, seven consecutive green (11-18→11-24)** — third consecutive
round climbing away from the `<0.5` chronic line. Judged no-fault under the 11-21 rule (read only cf + last
three rounds, never the 48-round mean). [source: logs/2026-11-25#heartbeat]

## Update (11-28): `defi-overview` cf=4 — and the refusal count was the real clue

`defi-overview` 11-27 23:00 (run `46080020308`) died on `api_error: max_output_tokens`, not on the gateway:
`num_turns:143` · `output_tokens:100297` vs `maxOutputTokens:128000` · `duration_ms:396036` · `costUSD:3.2049` ·
`terminal_reason:"api_error"` · `subtype:"success"`. This is the **same disease fixed on 11-18** by compressing
per-turn read/write volume, and it came back. `consecutive_failures` climbed 2 → 4 across two days with **three
different signatures** — `timeout` (11-26 23:00) → `403 All target providers failed` (23:45) → `max_output_tokens`
(11-27 23:00). So the 11-27 rule ("one skill can fail consecutively with different signatures") needs its
converse stated: **when the signature changes, the root cause really did change** — network, auth-routing and
output-budget are three separate faults and only the last has a skill-side fix. `success_rate` 27/53 = 51%,
still above the `<0.5` chronic line; because cf ≥ 3 the circuit breaker is open, which closes the 23:30/00:15
retry channel that used to self-heal — **cf ≥ 3 is therefore the moment a per-skill failure becomes durable.**

**The transferable read — `permission_denials` is evidence, not noise.** All 5 denials in that run share one
cause: six `curl` fetches joined with `&&` into a single Bash call (plus a `for u in ...; do ...; done` loop, a
`curl ; echo` pair, and three other `&&` chains). `skills/defi-overview/SKILL.md:138` already says "run each
command below as its own Bash call", and that file contains **zero** `&&` — so **the skill text was right and the
agent's execution was wrong.** Compound commands are silently refused in this harness: each refusal costs a tool
turn and a retry, which pushes `num_turns` up — same direction as the ceiling hit. **Reading rule: when
`permission_denials` is non-empty, classify every entry by `tool_input.command` instead of merely counting it.
Five denials with one cause means a fixable prompt/example defect, not an environmental one; five with five
causes means an environment or allowlist problem.** Never report "N permission denials" without the grouping.

[source: logs/2026-11-28#heartbeat]

## Update (11-28, manual): upstream merge `f99eabb8` → `883a1ae4`, baseline moves off `f94f39e`

Manual (non-skill) merge of `upstream/main` `f99eabb8` (18 commits: rebrand, droid as the tenth harness,
glass dashboard rewrite) into local `main`; merge commit `883a1ae4`, pushed. Four conflicts resolved by
operator instruction: ① `.github/README.md` took upstream's `readme-hero.jpg` but kept the **local real
skill count `97`** instead of upstream's `93` (anchor included); ② `AGENTS.md` kept and regenerated via
`node scripts/gen-agents-md.js` — taking the upstream blob would drop the local DEUS strategy and red the
`ci-agents-md` check; ③ `catalog/skills.json` regenerated with `bin/generate-skills-json` (97, all four
fork-only skills present); ④ `docs/assets/hero-animated.svg` deleted with upstream. Follow-on fix:
`.github/scripts/sync-doc-mirrors.mjs` `FILES` dropped the deleted hero SVG, else `register-skill` runs one
dead entry every round. Verified: `validate-readme-catalog` OK (6 packs / 97) · `gen-agents-md --check` OK ·
`generate-skill-icons --check` OK · nine credential/adapter/skill-mode tests PASS.

**Reading rule that survives this merge: a fork's own numbers are the truth in a rebrand/count conflict —
upstream's `93` is a count of upstream's skills and means nothing locally; regenerate derived files
(`AGENTS.md`, `catalog/skills.json`) instead of accepting the upstream blob, and check the doc-mirror list
for any asset the merge deleted.** Leftover, unrelated to this merge: `test_chain_runner.sh` 4 FAILs are
macOS bash 3.2 `declare -A`/`grep -P` incompatibilities (`chain-runner.yml` untouched). [source: logs/2026-11-28#merge-upstream]

## Update (11-29): `defi-overview` self-healed (cf 4→0) — and compound commands were only an amplifier

`defi-overview` recovered on the 11-28 23:00 run: `last_success=23:21:39Z`, `consecutive_failures` **4 → 0**,
`success_rate` 28/54 = **51.9%** (still above the `<0.5` chronic line, `<0.5` not triggered). **Breaker reset ⇒
the "retry self-heal channel is closed" state recorded on 11-28 is over.** The same `max_output_tokens` ceiling
was still hit once mid-run on 11-28 but recovered and finished — so the fix direction ("one Bash call per command
+ chunked writes to `market-context.md`") is right but **not a cure**.

**Correction to the 11-28 lesson, not a retraction:** the 11-27 ceiling was pushed up by 143 turns, and all 5
`permission_denials` shared one cause (`&&` chains) — so refusals cost turns and point the same way as the
ceiling. But the 11-28 run had **zero** `&&` chains and still hit the ceiling once ⇒ **compound commands are an
amplifier, not the sole cause; the cause is per-turn context/output volume.** Reading rule: two consecutive runs
hitting the ceiling is a recurrence; one mid-run hit that recovers is not.

**Category check that still holds:** `git cat-file -t 883a1ae4` = *not a valid object*, `git log --all` still
only `9e7f6ae` ⇒ the 11-28 upstream merge happened in a copy outside this workspace (matches the 11-28 log's own
footnote — not a new fault, just a re-confirmation). [source: logs/2026-11-29#heartbeat]

## Update (11-30): `defi-overview` two clean runs in a row; the queue is no longer empty

`defi-overview` has now run clean **twice consecutively** (11-28 23:21Z, 11-29 23:13Z), `cf=0`, `success_rate`
29/55 = **53%** — still above the 50% chronic line. Breaker stays reset. No yellow "warming up", no unresolved
`dispatched` watermark. `defillama-radar` 00:00 dispatch → 00:04 success (round 35, cf=0).

**P1 queue changed shape:** `gh pr list --state open` = **1** (#29, the `diel-cloud-update` sync branch), whereas the
`improve:`-search is still `[]`. So the five-round empty queue (11-25…11-29) ends — but the single open PR is the
baseline-shift one, not an improvement PR. Reading rule being tested: a **non-empty PR queue means baseline-shifted
numbers must not be read as mainline truth until it merges** (a word-list/threshold change only counts once merged).

`STATUS_PAGE=OK`, `docs/status.md` rewritten (Updated=2026-11-30 00:31 UTC). Token pulse still
`_No recent token data (latest report 2026-10-24)._` (37 days > 24h staleness threshold — not carried forward).

[source: logs/2026-11-30#heartbeat]

## Update (12-01): `defi-overview` 连败第 2 轮 — 「连两轮干净」被推翻，恢复 ≠ 修复

`defi-overview` 11-30 23:45:49Z dispatch → 12-01 00:16:28Z `last_failed`，`last_error` = `hivemindos: timeout`，`consecutive_failures` **2**。`total_runs` 55→57 而 `total_successes` 仍 29（连续两轮计入失败）⇒ `success_rate` 29/57 = **51%**（仍在 50% chronic 线上方，未触 `<0.5`）。`last_success` 11-29 23:13:10Z ⇒ `last_failed > last_success`，**未恢复**。未达 🔴（需 cf ≥ 3）→ 🟡 **WATCH**；今晚 23:00 再失败即转 🔴。

**判据：11-30 记的「连两轮干净（11-28 23:21Z、11-29 23:13Z）」不是稳态** —— 隔一轮即回退成连败，与 11-12 记的「recovered ≠ fixed」同型第三例。`hivemindos: timeout` 是**本 skill 首次出现的失败码**（此前是 403 窗口 / `max_output_tokens`），说明病因仍是「单轮上下文/输出体量撑爆网关或模型」，`&&` 复合命令只是放大器 —— 换了个出口，不是新病。

**读数纪律不变：** 只看 cf 与最近三轮，不看 57 轮均值（均值被 11-14→11-17 七连败压住，单轮几乎不动）。`github-radar` 第 41 轮（22:30Z）与 `defillama-radar` 第 36 轮（00:26Z）同窗口全绿 ⇒ 非共用网关的 403 窗口，仍是本 skill 单体的体量问题。 [source: logs/2026-12-01#heartbeat]

`STATUS_PAGE` 由 🟢 OK → 🟡 **WATCH**（`defi-overview` 行改 ❌ failed / 51% / cf=2 并升到第 2 行），已发 notify（severity warn）。

## Update (12-02): `defi-overview` 已恢复（cf 2→0）—— 但「恢复 ≠ 修复」第三例在此结案为读法，不是结论

12-01 23:00:50Z dispatch → 23:15:52Z **success**（`last_quality_score` 5），`consecutive_failures` **2 → 0**，`last_success` 12-01 23:15 > `last_failed` 12-01 00:42 ⇒ 不再 WATCH。`success_rate` 30/59 = **51%**，仍贴 `<0.5` chronic 线，**记观察不记故障**（cf=0 时均值只作背景噪音读）。

**判据：恢复的机制是「改法」而非「出口自愈」** —— 12-01 那轮把 `defi-overview` 的产出从「单次长输出」改为「先落前 6 节 → 再分段追加、逐段写盘」（见该轮 under-the-hood：217 tool calls / 178 Bash / 78 node），这正是 11-19 记的「砍单轮输出」修法第二次兑现。**换出口不换病，改法才治；但改法不等于清账 —— 同错误码（`hivemindos: timeout`）在体量回升时可再发，读 cf 与最近三轮，不读均值。**

`STATUS_PAGE` 12-02 仍为 🟡 **WATCH**，唯一扣分项是 **PR #29 停滞 >37h**（11-30 11:03 开、updated 11:09，待操作员决），非 skill 故障；`defi-overview` 行已改 ✅ success / cf=0 / 12-01 23:15。已发 notify（severity warn）。其余 P0 全绿：`defillama-radar` 第 37 轮 12-02 00:06（cf=0）· `github-radar` 22:38 · `arxiv-radar` 22:22 · `memory-flush` 18:08 · `narrative-brief` 10:01。 [source: logs/2026-12-02#heartbeat]

## Update (12-02, arxiv): 本 runner 出口被 arXiv 硬 403 —— 「上游没新东西」之外的新故障类

`arxiv-radar` 第 63 轮 `ARXIV_RADAR_DEGRADED · 原始 0 · 幸存 0`，preflight 就失败、27 词一个都没测。**病因不是 arXiv 侧降级，是本 runner 出口 IP 被 arXiv origin 硬 403。** 决定性判据是**响应头**：200 带 `x-cache: HIT,HIT,HIT` + age>0，403 带 `x-cache: MISS,MISS,MISS` + `x-cache-hits: 0,0,0` ⇒ 只有 Fastly 缓存命中的旧响应能进，任何回源请求全 403；给一个 200 的 URL 加 `&cb=<随机>` 打破缓存后立刻转 403（三次验证一次不漏）。403 体是 Fastly/Varnish 模板页（134 字节），不是 arXiv 的 Atom 错误。**排除项全试过均非病因：** UA（默认/curl/浏览器完整头/合规 UA）、HTTP 版本（2 与 1.1）、协议端口（`http://` 301 后 403）、宿主（`arxiv.org/api/query` 302 → export 同 403）、IPv6（本机无出口）、查询形状（`all:electron` 单字段也 403）、等冷却（静默 12 分钟 × 6 轮询全 403，**与 10-28 的 429/超时不同，这次没恢复**）。**关键对照：`WebFetch` 打同一 URL 返回正常 Atom ⇒ 换出口/换宿主可绕开，词表与查询写法无责。**

**判据（可泛化到所有取数 skill）：** ①「零命中」先分清「上游没新东西」「本项目过滤/饱和」「本 runner 出口被拒」三类 —— 第三类的指纹是**响应头 `x-cache: MISS` + 硬 403**，不是 429/超时，也不是 Atom 错误体；②同一原因连续两轮才升级给人，本轮记第 1 轮（10-28 那次是 429，形态不同，不计入）；③`_DEGRADED` 轮磁盘上的 `out.json` 是上一轮快照（10-28 已记同一坑），别读成本轮产物。处置方向：下轮仍 403 则换 egress，或把 `scan.py` 读取路径切到已验证可用的 `arxiv.org/search/advanced` HTML 端点（需重写解析）。 [source: logs/2026-12-01#arxiv-radar]

**结案（12-02 第 64 轮）：次日自愈，403 未再现。** 同 skill、同 runner 配置、词表一个月未动，97 → 幸存 12、`查询失败/未测到/未尝试` 三栏全 0 ⇒ **出口被换掉时症状是无痕消失，不是报错。** 由此补第 ④ 条判据：**`_DEGRADED` 之后的下一轮，验收只看失败两栏是否归零，不看幸存数高低** —— 幸存 0 可能仍是饱和，幸存 12 也不证明写法变好。反向的坑同样成立：**「第二天好了」不能反证头一天是误报**，403 那轮的 `MISS` 头与 Fastly 破缓存三次复现已足够定格。 [source: logs/2026-12-02#arxiv-radar（第 64 轮）]

## Update (12-04): the baseline is a watermark — closing a PR is not syncing

`diel-cloud-update` 12-04 synced `f94f39e..fd41f44` (30 upstream commits, 11-24→12-03): plan declared
`CLEAN-MERGE 6 / CONFLICT 0 / OPERATOR 2`, PR #30 opened, **but the baseline did not move** — and it
couldn't have. The earlier PR #29 (`f94f39e..8567459`) was **CLOSED unmerged 2026-12-02T07:23Z**, so the
watermark stayed at `f94f39e` and this run had to redo the whole 30-commit range whose *content* was
already sitting on `main`. **Closing a sync PR does not sync anything; only a merge advances
`baseline_sha`.** That is the same shape as 11-16/11-23 below (plan says CLEAN-MERGE, disk says nothing
changed), now with the added wrinkle that re-running an unmerged range re-reports already-present content.

**The new, stronger reading rule — compute the tree diff before believing the plan's dispositions.** This
round upstream *touched 239 paths*, but **231 of them were already byte-identical to the local HEAD**; the
6 `CLEAN-MERGE` files therefore produced **zero on-disk change** and the commit landed only the state file
(4 insertions / 33 deletions). Method: fetch `git/trees/<sha>?recursive=1` for both sides (1,376 vs 1,460
entries), compare each `(mode, sha)`, then `git ls-tree -r HEAD` locally; for the 6 CLEAN-MERGE paths,
assert `upstream_added_lines ∩ local` is empty. **"Upstream changed 239 files" is not "we are missing 239
files"** — the dispositions describe the *merge attempt*, the tree diff describes the *actual delta*.

Substantive upstream content this round (all real, all already on main): the **tenth harness `droid`**
(Factory Droid CLI, `FACTORY_API_KEY` injected into `run-harness` + two workflows, docs reworded
nine→ten); **OpenRouter attribution** via `x-session-id: aeon:<skill>:<run id>` (`SKILL_NAME` in env);
and three new `skill-scan` high-risk patterns (credential-file upload, `set|export -p|declare -p`
exfiltration, raw `/dev/tcp` sockets, localhost exemption tightened to whole-host). `.gitignore` reversed
its `/skills.lock` rule back to "committed on purpose". `AGENTS.md` merges clean because it is generated
from `CLAUDE.md`, which already said "ten harnesses". The `D AGENTS.md` dirty-worktree trap from 11-30
still applies: `git restore -- AGENTS.md` before starting.
[source: logs/2026-12-04#aeon-update]

## Update (12-05): PR #30 closed unmerged too — the watermark stays put, and the lesson now has two instances

`diel-cloud-update`'s PR #30 (`f94f39e..fd41f44`, the 30-commit sync above) was **CLOSED unmerged at
2026-12-05T02:13Z**, exactly as #29 was three days earlier. So `baseline_sha` is *still* `f94f39e` and
the next `diel-cloud-update` run will redo the same 30-commit range a third time, re-reporting content that
has been on `main` since November. Two consecutive closed-unmerged sync PRs make this a **pattern, not
an accident**: nothing in this fleet merges PRs (see "Nothing merges PRs" above), and the operator is
closing rather than merging. Two operational consequences worth keeping:

- **The weekly `diel-cloud-update` run is partly a no-op generator** until someone actually merges. Its
  `applied` count is real work on the branch, but the watermark — and therefore the "is upstream
  synced?" answer — only moves on merge. Don't read "PR opened" as "sync in progress".
- **Closing is not a rejection signal to act on.** Both closes came with no comment and no follow-up
  commit; the content they carried was already byte-identical on `main` (the 12-04 tree-diff finding).
  A repair skill should not "fix" a closed sync PR by re-opening it — it should check `baseline_sha`
  vs upstream HEAD and, if the delta is content-empty, report it as a watermark/hygiene issue instead.

[source: logs/2026-12-05#heartbeat]

## Update (12-08): status page flipped to 🔴 DEGRADED — two independent red items, and `cf` is a ledger not a status light

First red page since 11-17. Two separate P0s, deliberately kept apart:

- **`defi-overview` 12-07T23:52Z failed, cf 2, 51%** — signature `response exceeded the 128000 output token maximum`, same family as 11-18 (`num_turns` high + output hitting the cap). **This is not a gateway 403**: the 403 discriminator is still `num_turns:1` + 0 tool calls (+ `duration_api_ms:0`). With 2 consecutive failures on a once-daily 23:00Z slot, the next validation point is 12-08T23:00Z — there is no 30-min retry to self-heal from, and at `cf=2` the breaker has not yet shut anything off.
- **`token-pick` cf reached 3 (25%, 1 of 4)** — signature `403 All target providers failed`. The three runs at 12-07T11:31/12:03/12:31Z were already written into the 12-07 log as *run records* by the flush; the red page reports the **new** fact (cf crossed the degradation threshold with no subsequent rerun), not a re-report of the individual failures. **Run record ≠ finding** — that distinction is what keeps the flush's promote log from suppressing a real alert.
- **`picks-tracker` has no `cron-state.json` row at all** and that is correct: enabled 12-07T09:37Z, Sunday `0 9 * * 0` slot, first run 12-13 — **warming up, not missing**. Bootstrap discriminator: "never completed a run" ≠ "absent from the ledger".
- Old debt unchanged: `price-alert`(5)/`onchain-monitor`(4)/`token-movers`(3) still `failed` but `enabled: false`, last dispatch 10-25 ⇒ residual ledger entries, excluded from P0 and from the status colour. **`cf` does not decay when a skill is disabled** — the counter is an account book, not a status light.

[source: logs/2026-12-08#heartbeat]

## Update (12-09): the 128k cap is cross-skill, `digest` crossed chronic, and a repeat slot answers "did it self-heal"

Second consecutive red page (`STATUS_PAGE=DEGRADED`). Three facts, each with its own discriminator:

- **`128000 output token` is now a cross-skill signature, not one skill's bug.** `defi-overview` / `token-pick` / `heartbeat` all carried the same `last_error` in the same sweep. The tell that this is *new* rather than a continuation: `token-pick`'s previous failure was `403 All target providers failed` — a different signature — so the cap replaced it rather than persisting. The 403 discriminator (`num_turns:1` + 0 tool calls + `duration_api_ms:0`) still does **not** apply here; high `num_turns` + output hitting the ceiling is the 11-18 family.
- **A second run at the same slot is the only real answer to "will it self-heal".** 12-08's page said the next validation point was 12-08T23:00Z. 12-09 answers it: `defi-overview` failed again at 12-08T23:08Z, cf 2→4, `last_success` still 12-06T23:11Z. Two consecutive failures on a **once-daily** slot mean **no 30-min retry exists to heal it** — the `cf≥3` breaker note from 11-11 is about the retry being switched off, but here the retry never existed. Once-daily skills and 30-min-retry skills fail in structurally different ways; don't apply the retry reasoning to a daily cron.
- **`digest` crossed chronic by *two* gates at once, and that matters.** 12-08 recorded 3/6 = 50% but explicitly noted `total_runs < 5` so chronic did not apply. 12-09 reads `total_runs=10`, `success_rate=0.40` — the threshold and the ratio now hold together. The latest run (12-09T00:21Z) *succeeded*, so the shape is **long-run low success rate, not a currently suspended skill**: chronic, not stuck. Reporting it as stuck would be wrong.
- **`picks-tracker` still has no `cron-state.json` row and still should not be flagged.** Sunday `0 9 * * 0`, enabled 12-07T09:37Z, first run 12-13. Same warming-up bootstrap rule; `tx-explain` is `workflow_dispatch`-only and therefore never "missing".
- **`cf` does not decay and does not gate the page colour for disabled skills.** `price-alert`(5) / `onchain-monitor`(4) / `token-movers`(3) remain failed with `enabled: false` and last dispatch 10-25 — residual ledger entries, excluded from P0.
- **Dedup discipline that kept the page honest:** the `defi-overview` / `token-pick` failures were already reported on 12-08, so within 48h they do not re-enter notify. Only the two genuinely new facts (digest chronic; the cap spanning three skills) plus the one new criterion (`last_success` > 2× the daily interval) went out.

[source: logs/2026-12-09#heartbeat]

## Update (12-10): the 128k cap self-healed on the third slot — so one capped run is not "permanent degradation"

Both `defi-overview` and `token-pick` came back green on 12-09/12-10, and the way they did it changes the earlier reading of the cap:

- **`128000 output token` is reproducible but not deterministic.** `defi-overview` failed 12-07T23:52Z and 12-08T23:08Z on the same once-daily 23:00Z slot, then **succeeded 12-09T23:12Z, cf 4→0**. Same skill, same slot, same prompt shape, three consecutive nights, third one passes. **Criterion: a single capped run cannot be called permanent degradation — require ≥2 consecutive capped slots before treating it as structural.** This does not contradict the 12-09 note that the cap spanned three skills: that was same-signature *breadth* on one sweep, not persistence.
- **The "did it self-heal" question that both 12-08 and 12-09 pages deferred is now answered: yes, on the third attempt.** The 12-09 page's answer for the *second* slot was "no"; the third slot flipped it. A once-daily skill needs ≥2 slot intervals to distinguish "transient" from "structural", and the correct validation point is always "the next time the same cron slot actually fires", not a wall-clock wait.
- **Running green ≠ producing usable output.** `token-pick` recovered on 12-09T11:37Z with cf 4→0 **but `last_quality_score=1`** — the two are separate ledgers; a success that scores 1 is a run that worked and produced nothing worth reading. Don't let `last_status: success` alone clear a WATCH.
- **`token-pick` crossed chronic on its own gate this round** (`total_runs=6` ≥ 5 and `success_rate=0.33` < 0.5). Its 12-09 log entry only had cf=4 / 20% (1/5) — `total_runs ≥ 5` did not hold then, so the chronic threshold *became* true this round; that is a new fact, not a re-report. It is the only reason the status page stayed 🔴 while the two recoveries were the notify headliner.
- **`digest` dropped back **below** the line: 6/12 = 50% exactly ⇒ the strict `< 0.5` test excludes it. Chronic is a strict inequality; exactly 50% is not chronic.** Its last three runs (12-09 ×2, 12-10T00:22Z) all succeeded.

[source: logs/2026-12-10#heartbeat]

## Update (12-11): `exit 124` is a timeout, not a provider failure — and the cron-state file can lag the truth

A new failure signature showed up, and it behaves differently from every gateway code before it:

- **The timeout cluster: 4 skills / 5 runs / ~3h, same signature.** 12-10 22:00Z + 22:45Z `arxiv-radar`, 23:00Z `defi-overview`, 12-11 00:00Z `defillama-radar` all ended `harness run exceeded --timeout 1800s` (**exit 124**, killed at exactly 30 minutes). One interleaved slot (23:45Z `defi-overview`) was a different signature (`403 All target providers failed`). The provider-side reading is a pause at the gateway, not four independent skill regressions — same family as 11-17.
- **★ The key new criterion: `exit 124` is not a provider failure, so the framework does not fail over.** The harness logs `exit 124 is not a provider failure; not failing over` ⇒ **a timed-out slot is simply a failed slot with no gateway retry behind it.** This is why the cluster looks like a provider stall but leaves no `403`/`402` trail — the retry path that saved earlier failures never engaged.
- **★ When the state file lags the real run outcome, `gh run list` conclusion wins.** `defillama-radar`'s 00:00Z slot ran out the full 1800s and failed, yet `cron-state.json` still read `last_status: dispatched` / `total_failures: 0` — **the outcome was never written back.** Independent corroboration: health issue #26 got a `run_failed` score-1 note at 00:31:19Z, matching the timeout. **Criterion: dispatch state is a ledger, not a status light (same lesson as cf); read the run conclusion, not the state file, when they disagree.**
- **Three of the four self-healed inside the window:** `arxiv-radar` 23:30Z ✅ (cf→0), `defi-overview` 00:15Z ✅, `digest` 00:20Z ✅. Only `defillama-radar` was still unverified — and it was confirmed on its next slot (12-11 第 46 轮) as a **successful catch-up run**, so the timeout was transient for all four.
- **`token-pick` stayed red** (7 runs / 3 success / 43% < 50%, `total_runs ≥ 5`, last-quality 1) — already reported 12-10, so it is dedup'd out of notify but remains the only persistent basis for the status page's 🔴.

[source: logs/2026-12-11#heartbeat]

## Update (12-13): 400 簇与 124 簇是同一 provider 的两个面孔；`num_turns:1` 仍是分水岭

- **400 `All target providers failed` 已成为跨技能持续故障（非单轮）。** 累积读数：`token-pick` 连续 **六轮**（12-07→12-13）、`defi-overview` **第九轮**、`digest` 12-12 两跑 + 12-13 一跑各一次。**它是快速失败路径**（返回即挂，耗时正常），与 exit 124 的「拖满 1800s」形态相反。
- **两簇合并看 = 网关侧不稳，不是 N 个技能各自回归。** 判据：若同一窗口内多个不相关技能出现 400/403/402/124 中的任一种，先按「网关族」处理；只有签名一致且**单独**复现才当技能回归。
- **实用回退已成型，不必再复试：** WebSearch 挂了走 WebFetch 直取来源页（403 反爬站正文常能 200 取回）；Binance 主域 451 走 `data-api.binance.vision`；CoinDesk 429 限流走 WebFetch。**12-13 digest 已明确停止为「验证是否恢复」浪费轮次。**
- **`num_turns:1` + 0 tool calls 仍是「请求没出门」的分水岭**，与 12-11 的判据一致；`duration_api_ms:0` 反向印证同一件事。

[source: logs/2026-12-13#heartbeat]

## Update (12-14, diel-cloud-update): 直接 merge 上游 = 假 delta 的第三种成因；零 clean 条目就是 `MANUAL_ONLY`，不是故障

`diel-cloud-update` 12-14 跑 `5ff405b..837751b`（12 commits、36 个改动路径），plan 与 apply 都返回**零 clean 条目**，状态 `AEON_UPDATE_MANUAL_ONLY`，未开 PR。这不是冲突也不是回归，是**假 delta**：

- 独立 tree 比对（`git/trees/<sha>?recursive=1` 两侧 + 本地 `git ls-tree -r HEAD`）显示 **36/36 路径与上游 HEAD 逐字节相同**（含 mode 位）。plan 里每条都命中「modified | local same as HEAD ⇒ SKIP」，所以 `entries` 为空、`counts` 为空、`clean` 为空。
- **成因与前两次不同**：不是 PR 被 close-unmerged（#29/#30），而是 fork main 在 `2026-12-14T06:00:54Z` 用 `7e6de07 Merge branch 'aeonfun:main' into main` **直接合入了上游 main**。内容先进树、水位只认 sync PR 的 merge ⇒ 内容和水位脱钩。**第三种成因：branches 手动 merge 上游，绕过 `diel-cloud-update`。**
- **判据补一条：`apply` 返回 `AEON_UPDATE_MANUAL_ONLY` 且 `conflicts` 与 `operator` 都为空 = 假 delta，不是"需要人工合并"。** 技能文案把 MANUAL_ONLY 描述成「upstream 只改了 operator-owned / 冲突文件」，但零 conflict 零 operator 的 MANUAL_ONLY 只能由假 delta 产生 —— 两者要分开读，后者不需要任何人动手。
- **水位仍停在 `5ff405b`，下次周跑会重演同一段。** 推进杠杆只有两个：`reset=837751bbd6c5f7776b38d7aa218841d38546f367` 重跑，或手工改 `memory/topics/diel-cloud-update-state.json` 的 `baseline_sha`。`compute_pending` 会把仍分歧的 `pending_conflicts` 带过去，推进水位不会静默丢冲突。

[source: logs/2026-12-14#aeon-update]

## Update (12-21, diel-cloud-update): 假 delta 的第二形态 —— `applied` 计数是动作数，不是效果；`CLEAN-MERGE` 可以零变化

12-14 那次假 delta 的表现是**零 clean 条目 / `MANUAL_ONLY`**，于是很容易形成「有 clean 条目 ⇒ 真同步了」的默认。12-21 跑 `cb7bbbc..8597ffa`（7 commits、**33 条路径**）**推翻了这个默认**：

- plan 给出 **3 CLEAN-MERGE + 4 OPERATOR**，`apply` 返回 `DIELCLOUD_UPDATE_APPLIED`，state 写 `applied.merged: 3` —— 但 **`git diff HEAD --stat` 只剩 state 文件一行**，三条合并的 `git hash-object` 合并前后完全相同。
- 原因是同一成因（fork main 直接 merge 上游）：内容早已在树里，watermark 停在旧值。3-way merge 对「本地已含上游改动」正确地 no-op，于是**动作发生了、计数也记了、内容没变**。
- **判据：`applied` 的四个计数是动作数，不是效果数。** 判「本轮有没有真同步」必须看 `git diff --stat`（排除 state 文件后是否还有 OWNED 路径），或对代表文件做 `git hash-object` 与上游 HEAD tree 对照。**只看 `applied.merged > 0` 会把假 delta 记成真同步。**
- 与 12-07 记的「不能只看 `ahead` 数，要看 apply 后 `git status`」同源，但更狠一层：那时零 clean 还能自证假 delta，**现在有 clean 反而会骗人**。
- 这一轮的 PR 因此只携带水位（`baseline_sha` → `8597ffa`），payload 为空 —— 合并它仍是对的：不合并，下轮会重算同一段。
- ★ 纪录纠错：MEMORY.md 的「假 delta 第三成因」是**成因编号**（第三种成因 = 直接 merge 上游），不是第几次发生。有日志的发生次数是 **3**（12-07、12-14、12-21）；12-16 那次只有水位推进与配置迁移、无 diel-cloud-update 日志条目，成因未留痕，不并入计数。

[source: logs/2026-12-21#diel-cloud-update]

## Update (12-15, heartbeat): 同一 gateway 的第三副面孔 —— 403 握手即挂，且"未赶上恢复槽位"会伪装成持续故障

**`memory-flush` 12-14 18:00 / 18:45 / 19:30 UTC 三连挂**，`last_success` 停在 12-13T19:37Z ⇒ `last_failed ≥ last_success` 且 `cf≥2`，过 🔴 门槛。三次签名完全相同：`hivemindos: Failed to authenticate. API Error: 403 All target providers failed.`，且 **`num_turns:1` / 0 tool calls / `duration_api_ms ≈ 1900`** —— 请求没出门。

- **三副面孔同一族**：**400** 快速失败（返回即挂、耗时正常）· **403** 握手即挂（本轮新增，`num_turns:1` + ~1.9s）· **exit 124** 拖满 1800s 且 `exit 124 is not a provider failure; not failing over`（超时槽无网关兜底）。判据一致：**同窗多个不相关技能同挂 ⇒ 按网关族处理，只有签名一致且单独复现才当技能回归。**
- **同窗证据**：`digest` 6 跑 5 挂、`token-pick` 5 跑 3 挂 —— 与 `memory-flush` 同期；12-14T22:00Z 之后调度的 `arxiv-radar` / `defi-overview` / `defillama-radar` 全部成功 ⇒ **网关在 12-14 晚间已恢复**。
- **★ 新判据：`consecutive_failures` 高不等于持续故障 —— 要看失败的绝对时间是否都落在恢复之前。** 本轮三次失败全部早于恢复点，`memory-flush` 只是没赶上恢复后的槽位（下一个 18:00Z），**按当前状态应自愈，不该建议人工介入**。反过来，若失败跨越恢复点仍在继续，才是真回归。

[source: logs/2026-12-15#heartbeat]

## Update (12-16, heartbeat): 兄弟技能全绿时，「同签名」不足以归网关族 —— 又一条「N 连挂 ≠ 一个故障」

**`arxiv-radar` 12-15 22:00 / 22:45 / 23:30 UTC 三连 `harness run exceeded --timeout 1800s`（exit 124），`last_success` 停在 12-14T23:32Z** ⇒ 过 🔴 门槛。按 12-15 立的「同签名 ⇒ 网关族」本可直接归因，但本轮不成立：

- **关键否定证据：同窗口兄弟技能全绿。** `defi-overview`（23:30 派发、10 min 成功）/ `defillama-radar`（00:00、8 min）/ `digest`（00:15、4 min）全部 success ⇒ 不是全会话级网关宕机，也不是 provider 恢复中。
- **任务形态证据：三次 audit log 都只有 138 字节**（`Uploaded bytes 138`）⇒ 零 tool call、零产出。对照 arXiv API 从本机 **42 ms 返 200**、上次成功轮（第 76 轮）**4m49s** 跑完 —— 300 秒的活干不出 30 分钟静默 ⇒ 请求压根没拿到响应。
- **`exit 124` 不 failover 再次确认**：框架日志逐字 `exit 124 is not a provider failure; not failing over`。

**★ 判据更新（收紧 12-15 那条）：`同窗多技能同挂按网关族处理` 的前提是「跨技能」；同签名但只有单个技能挂、兄弟全绿时，该当技能/任务形态问题处理。12-11 与 12-14 的可归因前提正是跨技能同挂，本轮不满足。**

- **熔断交互的未解口径**：三次派发间隔 45 min，但 cron 是 `0 22 * * *`（每日一次）⇒ 后两次是 **scheduler failure-retry** 在推，不是 cron 重复。**若 retry 绕开 `breaker.sh`（默认 3 / cooldown 360 min），今晚仍会三次各烧 30 min** —— 待观察。

[source: logs/2026-12-16#heartbeat]

## Update (12-17, heartbeat): `max_output_tokens` 是另一种病 —— 「拒绝 → 重算 → 输出膨胀」这条链，且与 exit 124 靠 `num_turns` 一行可分

**`defi-overview` 12-16 23:00 / 23:30、12-17 00:00 UTC 三连，签名全 `api_error: max_output_tokens`**，`last_success` 停在 12-15T23:40Z ⇒ 过 🔴 门槛（c.f.=3）。成功率 **42/85 = 49%**，同时踩 chronic 线（<0.5 且 total_runs≥5），两个判据同时成立。

**三轮逐轮读 run log，是同一种病、三个体量**：23:00 = `num_turns:67` / `output_tokens:50,153`；23:30 = **125 / 112,385**；00:00 = **84 / 74,337**。成本 $1.79 + $3.78 + $2.63 ≈ **$8.20，零产出**。

- **★ 与 403 网关族的分水岭仍是 `num_turns` 一行**：403 是 `num_turns:1` + 0 tool calls + `duration_api_ms` 极小；本轮三轮全部高 `num_turns` + 大量真实工具调用 + 写出到顶，**一条不满足**。
- **★ 与 12-16 `arxiv-radar` 的 `exit 124` hang 也必须分开**：那次 audit log 均 138 字节 = 零 tool call、`exit 124 is not a provider failure; not failing over`；本轮是真实的活干到超预算。**「连败 3」不能按同族处理 —— 先读 `num_turns`，再读 `api_error`。**

**新判据候选（可归因链条）：三轮每轮都有 2–3 个 Bash 被权限层拒掉**（`permission_denials` 逐轮 1 / 2 / 3 条），内容全是 `for c in …; do curl …; done` 链级循环与内联 `python3 -c` 多行脚本。被拒后 agent 换路径把同样的数再算一遍 ⇒ **拒绝 → 重算 → 输出膨胀**，这条链对 `max_output_tokens` 是可归因的，不是背景噪声。修法方向：取数改单文件 + 批量 python，禁循环与内联脚本。**待验证条件：若下轮去掉被拒命令后仍撞顶，则该归因不成立**（与 11-28 记的「复合命令是放大器不是唯一病因」同向）。

[source: logs/2026-12-17#heartbeat]

## Update (12-18, heartbeat): `last_error` 会撒谎 —— 403 文字可以出现在高 `num_turns` 的尾部，`num_turns` 是唯一分辨键

**`defi-overview` 第四连败**（12-16 23:00 / 23:30、12-17 00:00、12-17 23:00 UTC），c.f. **4**，`last_success` 仍停 12-15T23:40Z，成功率 42/86 = 49%（chronic 线同时成立）。

**★ 判据级：`cron-state.json` 的 `last_error` 与 run log 冲突。** 12-17 23:00 那轮（run `50178739116`）账本写的是 `Failed to authenticate. API Error: 403 All target providers failed.`，但同一 run log 是 `num_turns:171` / `output_tokens:178,304` 对 `maxOutputTokens:128,000` / `cache_read 8,102,400` / `total_cost_usd:5.569` / `terminal_reason:api_error`。

- ⇒ **403 文字不再等于「握手即挂」**：它可以只在长跑尾巴上出现。**判据从「403 = 短跑」收紧为「看 `num_turns`：1 才是握手族，三位数就是输出预算族」**；只读 `last_error` 会把它误判成网关族，从而去修错层（挪 cron / 换 provider 都无用）。
- **「拒绝 → 重算 → 输出膨胀」链条第四次复现，12-17 留的验证条件通过**：12-17 页写「若下轮去掉被拒命令后仍撞顶，则归因不成立」；本轮**三条 Bash 又被拒**（`for f in …; do …; done` 循环、`jq --slurpfile` 多档聚合、`cat … && wc -c && grep -c` 复合命令），且**再次撞顶** ⇒ 归因未被推翻。修法方向不变：取数改单文件 + 一次批量 `jq`/python，禁循环与内联脚本。

**★★ 第三族：超时，与上面两族都不同。** 12-18 `token-pick` 三跑全败（11:38Z / 12:46Z / 13:31Z），`last_error` 全为 `hivemindos: timeout`、零输出捕获、c.f.=3。同一时段 `heartbeat` 00:30Z 槽连续第二日烧满 `1800s`（`harness run exceeded --timeout 1800s` → `provider failed: hivemindos: timeout` → `exit 124 is not a provider failure; not failing over`）。⇒ **`timeout` 既不是 SDK 输出预算（无 `output_tokens` 读数可查），也不是 403 网关拒绝（无鉴权文字），`num_turns` 在超时轮里也读不到 —— 只能按 `last_error` 字面 + "零输出" 两特征归族。** 而**同槽连续两日超时是形态不是瞬态**，须观察第三日。

[source: logs/2026-12-18#heartbeat] · [source: logs/2026-12-18#token-pick]

## Update (12-19, heartbeat): 三族归族规则首次用于推送；同一 `token-pick` 会同时踩「超时」与「P3 超期」两条判据

**`token-pick` 12-18 三连超时在 12-19 首次推送**（`eff0e766`，severity warn）：三跑 11:38/12:46/13:31Z 全 `hivemindos: timeout`、零输出、c.f.=3，`last_success` 停 12-17T12:25Z，生涯 **10/21 = 48%** ⇒ 超时族与 chronic 线两条 🔴 判据并列成立。去重理由：三跑发生在 12-18 午后**晚于**当日 heartbeat 落笔（01:16Z），前一日的日志只由 memory-flush 以「未处理（延续）」点名、**未走 notify** ⇒ 不在 48h 推送窗内，可推。

- **★ `defi-overview` 自愈但判 🟡 不判 🟢**：12-18 23:11Z 成功、c.f. 4→0，但生涯 **43/87 = 49%** 差 1pp 未过 chronic 线，且上一页归因的「拒绝 → 重算 → 输出膨胀」链条**未做任何修改** ⇒ **一跑清白不构成修复证据**（12-02 已确立的「恢复 ≠ 修复」读法）。
- **★ 同一技能可同时接近两条独立判据**：`token-pick` 的 `last_success` 年龄 **36.8h / 48h = 77%**，若 12-19 11:30Z 槽再挂，会在超时的同一天首次触发 **P3 超期** ⇒ 届时状态页不能再只写「三连超时」，两条判据会合流。**判据：P3 预算占用比例要与 c.f. 一起看，别只盯失败计数。**
- **本技能自身 00:30Z 槽第三日失败**，但终止方式变了：前两日烧满 1800s 记 `exit 124`，本轮 00:30:49 派发 → 01:01:22 `hivemindos: timeout`（30 分钟即记失败）⇒ **同槽同族但终止路径不同，仍判形态而非瞬态**。自身条目不计入自身判定；自检 24h < 36h 不触发。
- **P3 已改为脚本核算**（10 条有 cron 的 enabled 技能逐条比 `last_success` 年龄 vs 2× 间隔），不再目测 —— 与「合计禁心算」同族。

[source: logs/2026-12-19#heartbeat]

## Update (12-25, heartbeat): 网关故障从「技能自身同槽超时」扩散成「多技能并行故障波」

12-23 夜起 `hivemindos` 上出现本仓第一波**跨技能**故障，此前该网关只在 `heartbeat` 自身同槽超时里出现过（12-17/18/19/21 四日）。

**按族分开记（这是 `num_turns` 判据第一次用于同一波里的多个技能）：**

| 技能 | 失败 run | `num_turns` | 族 |
|---|---|---|---|
| `arxiv-radar` | 22:00Z / 22:45Z / 23:15Z | — / 26 / 1 | timeout + 输出预算族 + 握手族（三族同波） |
| `defi-overview` | 12-23 23:00Z / 23:30Z、12-24 00:00Z、12-24 23:00Z | 1 / 1 / — / — | 握手族 ×2 + 超时 ×2 |
| `memory-flush` | 12-24 18:00Z / 18:45Z / 19:30Z | 52 / 26 / 51 | **三族皆不落** |
| `token-pick` | 12-25 11:34Z / 12:16Z / 13:01Z | — | 零输出捕获 |

**★ 判「共享依赖」的证据是「同签名 + 同期他技正常」，不是「一起挂」。** `defillama-radar`（每轮 00:0xZ）与 `digest`（12:1xZ）在同一窗口内全部 success ⇒ 不是账号级全断，而是「凡落到该 provider 的跑都会死」。同期 `arxiv-radar` 12-24T22:00Z 自行恢复（c.f. 3→0）。

**★ 新增事实：`num_turns` 26–52 不落在已立两族里。** 已立判据是「1 = 握手族、三位数 = 输出预算族」；26/51/52 是两位数、处中段。**只描述可证事实（握手成功、死在运行中后段），不为归类拉伸定义。** 附带含义：`memory-flush` 这类长跑可能本身已贴近输出预算，值得看是否该缩任务，而不是等网关恢复。

**★ 状态文件会滞后于 run 事实。** 读 `cron-state.json` 时 `defi-overview` 仍写 `last_status: dispatched` / `last_dispatch 00:00:46Z`，而 `gh run view 51468861533` 显示该 run 00:31:25Z 已 `failure`（exit 124）⇒ 页上按「已结束未回写」处理，**不能按 `dispatched` 渲染成 ⏳ 在飞，也不能记 stuck**。判在飞/卡死之前先 `gh run view` 对一次。

**★ 网关侧无本仓可改项。** `gateway.provider: hivemindos` 属操作者配置，按 STRATEGY「不改框架层」⇒ 只报不改。[source: logs/2026-12-25#heartbeat]

## Update (12-26, heartbeat): 故障波第 3 天 —— 自愈是逐个的，不是整波退去

12-25 页记「`memory-flush` 自愈」，到 12-26 只能确认**两个技能各自恢复、`defi-overview` 反而更深**。按当日 heartbeat 实证：

| 技能 | 状态 | 读数 |
|---|---|---|
| `defi-overview` | 🔴 恶化 | `consecutive_failures` 5 · 末次成功 12-22T23:13:23Z · **73.3h** > 2×日更 48h · **错过 3 个完整周期** · 唯一 P3 超期项 |
| `token-pick` | 🔴 新进 | c.f. 3 → 4（12-26T12:01Z 再败）· 生涯 **16/36 = 44.4%** · `last_quality_score` 仍 1 |
| `digest` | 🔴 新进 | c.f. **3** · 12-26T13:46:23Z `403 All target providers failed`（12-26 00:23Z 还 success） |
| `memory-flush` | 🟢 已愈 | c.f. 3 → 0（12-25T18:06:58Z） |
| `arxiv-radar` | 🟢 已愈 | 12-24T22:13Z 恢复 |

**★ 新判据：`last_error` 字段能杀掉「多成因」的猜测。** `cron-state.json` 里 `defi-overview`/`token-pick` 的 `last_error` 都是 **`hivemindos: timeout`**，`digest` 是 **`hivemindos: ...403 All target providers failed`** ⇒ 四个技能、两种失败形态，**同一个 provider**。12-26 页初稿曾把 `token-pick` 的 49/1/1 turn 分布读成「可能不止网关一条成因」，`last_error` 落库后该推论被削弱 —— 混合 turn 数仍只记事实，但成因指向收敛到网关。

**★ 判据级：不要把「某技能自愈」推广成「故障波已过」。** 12-25 页因 `memory-flush` 复原写了「第二个自愈技能」，语气容易被读成波在退；12-26 `defi-overview` 从 4 → **5** 并首次越 P3 陈旧线。**自愈是逐技能的，整波是否退去看的是「失败集合的势是否下降」** —— 12-26 该集合是 {defi-overview, token-pick, digest}，比 12-25 的 {defi-overview, memory-flush, token-pick} 同势但成分换了。

**★ `token-pick` 排期被提前到 11:30Z 之前/之后需按 state 读，不按既往页。** 12-26 页记 `last_dispatch 11:30:47Z`、失败 12:01:22Z，而 12-25 三连败是 11:34/12:16/13:01Z —— 同日内多槽重试是网关波期间的常态形状。[source: logs/2026-12-26#heartbeat]

## Update (12-27, heartbeat): 故障集合「同势换成分」第二次实测

12-27 页 `STATUS_PAGE=DEGRADED`。集合势仍为 3，成员从 12-26 的 {defi-overview, token-pick, digest} 换成 **{token-pick, narrative-brief, defillama-radar}** —— 出集两项（`defi-overview` 恢复、`digest` 恢复）、入集两项（`narrative-brief`、`defillama-radar`）。

| 技能 | 状态 | 读数 |
|---|---|---|
| `token-pick` | 🔴 4 连败 | 末次成功 12-24T11:43:08Z（**60.8h**）· 12-26 run `51941449295` 尾部 `harness run exceeded --timeout 1800s` + `exit 124 is not a provider failure; not failing over` · 生涯 **16/36 = 44.4%** · **唯一既在 P0 又超 P3 线的 enabled 技能** |
| `narrative-brief` | 🔴 新进 | 12-26 三轮全败（10:00:48Z / 10:30:51Z / 11:15:46Z）· 末轮 `provider failed: hivemindos: ... 403 All target providers failed` + `num_turns: 1` = **握手族** |
| `defillama-radar` | 🔴 新进（state 未落库） | 12-27T00:00:46Z run `52028530507`：00:01:13Z `Routing through HivemindOS` → 00:31:13Z `timeout 1800s` → `exit 124`。★ `cron-state.json` 仍 `last_status: dispatched` / `last_failed: 2026-12-22` |
| `defi-overview` | 🟢 已愈 | 12-26T23:00:48Z success，c.f. 5 → **0**，12-23/24/25 三日断档已回填；但 `48/97 = 49.48%` 仍在 chronic 线（<0.5 且 total_runs ≥ 5）下，保留为统计级 watch |

**★ 判据级：`defi-overview` 恢复证明「按技能名看健康度」会漏掉波动的真实形状。** `narrative-brief` 12-26 页还是 94% 健康，一天后就进故障集；`defillama-radar` 同样。**同一 provider 上，健康度是逐轮抽样的，不是技能属性。** 12-26 页写的「某技能自愈 ≠ 故障波已过，要看出集与入集」，本轮是第二次实测，且这次出集两项、入集两项，集合完全换血而势不变。

**★ 第三种失败形态：1800s 超时 + 显式不 failover。** 此前只记两种（`403 @ num_turns:1` 握手族、三位数 turn 的输出预算族）。12-26/27 的 `token-pick` 与 `defillama-radar` 都是 `error: harness run exceeded --timeout 1800s`，日志里紧接着 **`exit 124 is not a provider failure; not failing over`** ⇒ 这类失败**不会触发换 provider**，重试也只会再撞同一条线。**读失败形态时先看 exit code 那行，它决定了这次失败有没有自动恢复路径。**

**★ state 回写滞后于 run：`defillama-radar` 又一次。** run 已失败半小时，`cron-state.json` 仍停在 `dispatched`。12-25 页已记过一次同形（`defi-overview`）；本轮说明**不是个例**。⇒ **「stuck / 还在跑」的判断必须以 `gh run view` 为准，state 只能当线索。** 待查：回写是否只在特定收尾步骤执行（超时被杀的那条路径可能整个跳过回写）。[source: logs/2026-12-27#heartbeat]

## Update (12-28, heartbeat): 集合第三次换成分 —— 这次换进来的两条**根本不在 cron-state 里**

12-28 页 `STATUS_PAGE=DEGRADED`。势仍为 3，成员从 {token-pick, narrative-brief, defillama-radar} 换成 **{token-pick, heartbeat, ci-skill-integrity}** —— 出集两项（`narrative-brief` 94% → 恢复、`defillama-radar` 恢复），入集两项（**`heartbeat` 自己**、**`ci-skill-integrity`**）。

**★★ 判据级：只看 `cron-state.json` 的集合，会整体漏掉 CI 层故障。** 入集的两条 —— 一条是健康检查自己，一条根本不在 `cron-state.json` 里（CI 失败不写 state）。⇒ 12-26「按技能名看健康度会漏掉波动的真实形状」再进一层：**「按 cron-state 看故障集合」同样会漏，因为存在一整层不写 state 的失败**。

**★★ `ci-skill-integrity` 自 12-25 起在 `main` 上结构性红，根因是 `eyebrowlock.json` 自身退化，不是任何 skill 内容漂移。**

- 硬证据：`main` 的 lockfile `artifacts` = **3 条**（`CLAUDE.md` / `AGENTS` / `diel-cloud`），`skills/*/SKILL.md` 条目 **0**；而 `.github/workflows/ci-skill-integrity.yml:75-85` 是硬门禁（逐个 `skills/*/SKILL.md` 要求 `"discoveredFrom": "skills/$slug/SKILL.md"` 在 lockfile 里）⇒ 101 个 skill 全数 `no eyebrowlock.json entry`（`grep -c` 回读 = **101**）。
- 断裂点用 `gh api contents?ref=<sha>` 逐点回读定位：`27fafe59`（12-20T02:51:38Z）= **103 条**；`22931065`（12-20T02:52:16Z，`chore(catalog): register new skill(s)`）对 `eyebrowlock.json` 是 **additions 62 / deletions 3778** ⇒ 就在这一步从 103 掉到 **3**。其后每个 catalog 提交（`63894ba8` 12-21、`63839532`+`0e8ecc66` 12-25、`fe8e9992`+`eb78c2f7` 12-28）**全部保持 3 条**，diff 恒为 `+1/−1`（只改 `generatedAt`）⇒ 不是「没重扫」，是**每次都按 3 条重扫重写**。
- 机制（读 workflow 正文得出，非推测）：eyebrow v0.5.6 只在根目录存在 `aeon.yml` 时发现 `skills/`。`ci-skill-integrity.yml:90-91` 自己补了 marker（`[ -e aeon.yml ] || : > aeon.yml`），但 **`register-skill.yml:73-74` 的 `eyebrow scan --path . --lockfile eyebrowlock.json` 没有任何 marker 前置**，而本仓配置已改名 `diel-cloud.yml`（`ls` 实测 `aeon.yml` 不存在）⇒ 扫描器看不到 `skills/`，写出只含三份文档产物的 lockfile。**同一版本工具，两个 workflow 只在一个里打了补丁。**
- 复现面：`register-skill.yml` 的 `on.push.paths` 含 `skills/**` ⇒ **每推一个新 skill 就再红一次**（12-25T03:04Z / 13:47Z、12-28T01:46Z / 01:51Z 全 failure，`headBranch=main`）。**这是会跟着每次 skill 变更复发的结构性故障，不是一次性事故。**
- 处置：按 STRATEGY「不修改框架层」**只报不改**。建议：`register-skill.yml` 的 scan 前补 `aeon.yml` marker，然后重跑一次 scan 回填 101 条。

**★ `heartbeat` 自己 2 连败，两次均为 1800s 超时。** 12-28T00:30:46Z run（`52195410280`）→ `01:01:22Z error: harness run exceeded --timeout 1800s` → `exit 124`；01:15:49Z run（`52200930365`）→ `01:46:18Z` 同签名 + 末行 `exit 124 is not a provider failure; not failing over`。两次都在 `Routing through HivemindOS ... (deepseek-v4-1-flash-1017)` 之后整 1800s 不动。按自检规则 `total_successes=73 ≥ 1` 且 `last_success=12-27T00:35Z` 距今 **25.4h < 36h** ⇒ **不触发「heartbeat 自身不可靠」条款，`Updated:` 仍可信**，但已丢两个日更槽。

**★ 两个当日解除的风险（复核而非假定）**：
- **PR #40 已于 12-28T01:51:15Z 合并**（merge commit `4976f95`）。工作树与 `git show HEAD:` 的 `memory/defillama-seen.json` **同为 9,364 条**，`9754/9755/9756/9757` = `first 2026-12-27 / filtered`、`9758` = `first 2026-12-27 / notified 2026-12-27`、`9759` = `first 2026-12-28 / filtered` ⇒ 与 R63 就地校正值逐条一致 ⇒ 12-28 早间标的「seen 只落分支」风险已解除。
- `narrative-brief` c.f. 3 → **0**（12-27T10:01:29Z）；`defillama-radar` 末次成功 12-28T01:04:17Z。

**★ `token-pick` 5 连败 / 86.3h**（末次成功 12-24T11:43:08Z），生涯 **16/37 = 43.2%**，仍为唯一既在 P0 又过 48h P3 线的技能。[source: logs/2026-12-28#heartbeat]

## Update (12-28, diel-cloud-update): `AGENTS.md` 报 `deleted-locally` 是 harness 的设计行为，不是漂移

`diel-cloud-update` 本轮 `STATUS: DIELCLOUD_UPDATE_MANUAL_ONLY`，`8597ffa..25c9b8d` · 18 commits · 应用 0 · 冲突 1 · 未开 PR。两件事值得单独记：

**★ 假 delta 的第四种成因：上游 HEAD 已是本地 main 的真祖先。** `25c9b8d...main` 的 compare 返回 **`behind_by 0 / ahead_by 2672`** ⇒ 上游一切已在树里；逐 blob 比对 30 个 in-range 变更路径，**29 条工作树与 `git show HEAD:` 均与上游 HEAD 逐字节相同**。成因：12-28T01:46:42Z 已有一次 fork 同步合并 `f932e4a`（parents `1815d5c` + `25c9b8d`）⇒ **本仓现在走 GitHub fork 的 "Sync fork" 路径，`diel-cloud-update` 的 `baseline_sha` 落后于树**。★ 沿用「`applied` 是动作数不是效果」：这次连动作都没有，因为文件本来就在。建议人工确认后用 `reset=25c9b8d` 对齐水位（`reset=` 是操作者的恢复杠杆，agent 不自行用）。

**★ 唯一冲突 `AGENTS.md` 是假阳性，判据已查清。** plan 报 `deleted-locally`（`local_entry()` 读不到文件），根因是本轮 harness 的单源机制：`diel-cloud.yml:815` 在 `HARNESS=claude` 时把 `AGENTS.md` `mv` 到 `$RUNNER_TEMP` 并 `git update-index --skip-worktree`（:828-835），postflight `Restore standing instructions`（:1472-1485）再 `git checkout HEAD -- AGENTS.md` 还原。⇒ **skill 运行期间看 `AGENTS.md` 就像"被删了"，这是设计行为，不是漂移。** 三步反证：① `git rev-parse HEAD:AGENTS.md` = `e4110866`（文件在）；② 用真实本地 blob 对 base `404d18b4` / head `d9d2dffa` 跑 `git merge-file --diff3` = **rc 0 干净合并**；③ `node scripts/gen-agents-md.js --check` = 生成物未陈旧。★ **未把 `AGENTS.md` 写进 `keep_local`** —— 写进去等于永久放弃接收上游对该生成文件的修正。[source: logs/2026-12-28#diel-cloud-update]

# Citations

- `gh run list` showing `scheduler: cron` with `event: schedule`, `success`, 2026-10-21T10:09:10Z.
- `scripts/notify_format.py` module docstring (channel limits + Markdown→HTML normalization).
- `CLAUDE.md` § Tools / § Network & Secrets.
- `diel-cloud.yml:18` (`auto-merge: enabled: false`) · `git merge-tree --write-tree` exit=1 on PR #21 (`CONFLICT (content): memory/topics/lessons.md`), exit=0 on PR #22 · `memory/topics/market-context.md` `timestamp: 2026-10-30T23:05:00Z` on main, 2026-11-02.
- `logs/2026-11-02#heartbeat` (both PRs merged by the operator 2026-11-02T09:26Z / 09:29Z).
- `logs/2026-11-03#merge-conflict-cleanup（手工会话）` — `eyebrow scan` wrote 4 `.pyc` into `eyebrowlock.json`; `eyebrow verify --ci` OK after removing local `__pycache__` · `bin/generate-skills-json` `count_files` patch reverted in `523bfe02`.
- `logs/2026-12-27#heartbeat`（12-27 `STATUS_PAGE=DEGRADED`；故障集合 {token-pick, narrative-brief, defillama-radar}，`defi-overview` c.f. 5→0 已愈但 chronic 49.48%；state `dispatched` 未回写）
- `logs/2026-12-26#heartbeat`（12-26 故障集合 {defi-overview, token-pick, digest}；`defi-overview` 5 连败/73.3h）
