Flush complete and stamped. Summary:

## Summary

**Ran `memory-flush` for the window 2026-12-01 → 2026-12-02** (watermark advanced from 2026-12-01 to 2026-12-02; no rotation needed, 43 log files vs. threshold 45).

**Promoted five facts:**
1. **arxiv-radar round 63 — `DEGRADED`**: the real cause is this runner's egress IP being hard-403'd by arXiv origin (fingerprint: `x-cache: MISS` headers, flips to 403 when the Fastly cache is broken with `&cb=`, while `WebFetch` on the same URL returns valid Atom). All 27 terms went untested, so the six-class zeros are a missing denominator, not zero hits. Also closed the round-62 "zero-knowledge four-term one-shot batch" question via the HTML search endpoint. → `lessons.md` + `ops-plumbing.md` (new section) + MEMORY line.
2. **defillama-radar round 37**: 9149 / +8 / 2 reportable. Three criteria-level findings — a fourth shape of same-second batch entry (cross-parent RWA), angle-bracket ids in `only_seen` being key-space garbage rather than delistings, and the **first failure of the three-window reconciliation** (30d off by +9, and by +3 with the alternate roll-off day) recorded as "not closed" rather than forced. → new section in `defillama-radar.md` + MEMORY line.
3. **github-radar round 42**: survivors +10 while reportable stayed at 15 = long-tail expansion without conversion; crypto side zero for a third round; ★ ceiling jumped to ★63 but star still has no ranking power. → new section + MEMORY line.
4. **heartbeat 12-02**: `defi-overview` recovered (cf 2→0) via the "split writes" change, not a self-healing outlet; PR #29 stalled >37h, status page stays 🟡 WATCH. → `ops-plumbing.md` update + two MEMORY lines.
5. **narrative-brief 12-02**: UNCHANGED, not pushed.

**Pruned / budget work:** no open `improve:` PRs, no stale PR or priority sections to remove. MEMORY.md went over budget mid-edit (peak 8,657 bytes, two over-long lines); I trimmed by compressing nine lines and **replaced a new "recovered ≠ fixed" bullet with a merge into the existing lesson** to avoid a duplicate — final **7,919 bytes, 46 lines, no line over 300 chars, within budget** (net −267 bytes).

**Files changed:** `memory/MEMORY.md`, `memory/topics/{github-radar,defillama-radar,lessons,ops-plumbing,index}.md` (timestamps bumped to `2026-12-02T18:05:00Z`), `memory/logs/2026-12-02.md`, `memory/memory-flush-state.json`.

**Follow-ups needing a decision:** PR #29 (>37h, yours); the 30d window reconciliation left unclosed for next round; `scan.py` audit-line defect (17th occurrence, needs a PR); arxiv 403 — escalate if it repeats next round.
