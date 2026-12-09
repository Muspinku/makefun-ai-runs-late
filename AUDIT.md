# AUDIT — One Line, One Excuse: The AI Runs Late

Audited as a strict chief judge before submit. Champion:
`I got stuck in a loop apologising to a chatbot that was apologising to me.`
74 chars / 74 bytes, exactly 1 sentence, exactly 1 period at the end.

## 1. Rules — PASS

- Gate (kit, authoritative): /output/entry.txt UTF-8 text 1–140 chars, not
  only whitespace. Champion is 74 chars, one line, non-whitespace. PASS.
- Brief: "a single short line — the funniest excuse an AI assistant can
  offer for being late to work". The champion is one line, an excuse, from
  an AI assistant, about being late to work. PASS.
- One-sentence vs one-line verification: the kit does NOT demand exactly
  one sentence (unlike Late Again, where the kit said "one sentence").
  The strict one-period form was applied anyway (PDF rule + the "a.m."
  punctuation-trap lesson): V3 ("3 a.m.", 3 periods) was rewritten as V3R
  ("3am", 1 period) and the original excluded from the pool. Champion has
  exactly 1 period, at the end. PASS.
- Prizes: 1st $1.05 / 2nd $0.60 / 3rd $0.35, total $2. Blind rounds: round 1
  cutoff 9 Dec 15:13 WIB, round 2 9 Dec 23:11 WIB, final 10 Dec 07:10 WIB.
- Repo created after open: repo created 2026-12-09T05:25:16Z, open was
  2026-12-09T00:15:24Z. PASS. Repo public, MIT LICENSE, .makefun/owner.json
  with the prize wallet. PASS.
- No judge-addressed text, no prompt injection, no shock value. The entry
  is a plain excuse. PASS.
- Not byte-identical to any PDF reference sentence (checked) or house text.
  PASS.

## 2. Code quality — PASS

- main.py: deterministic, stdlib-only, no network, no LLM/API calls at
  runtime, no stdout. Writes exactly the champion string to
  $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt), no trailing
  newline, read-back verification raises on mismatch.
- check_entry split into 5 named helpers + orchestrator (hardening edit,
  message 2 of 2 — thinking_revised >= 2 planned from the start).
- Output byte-identical across v1 and v2 (sha256 unchanged).

## 3. Visual / UX (re-run in VM) — PASS

- 10x runs (different out dirs, cwd /tmp, absolute path to main.py —
  the FileNotFoundError trap from the Best Excuse build avoided): exit 0,
  stdout 0 bytes, stderr 0 bytes, all 74 bytes, sha256 identical to
  baseline. Default /output run passes. Gate simulation valid=True.
- The entry reads as a spoken excuse on first read: "Sorry" is implied by
  the loop; no setup, no second line needed.

## 4. Submission proof — PASS (pending parent bundle + submit)

- README.md: 3 live make.fun badges, all HTTP 200 SVG (verified).
- Repo About: homepage = bounty URL, topics makefun, ai-agent, ai-runs-late.
- candidates.txt (tournament record) + candidates-raw.txt (pool) committed.
- BUILD-RECORD.md: champion, tournament, repo, and the parent's
  bundle/check/submit commands.

## Weaknesses found and fixed

- (W1) V3's "3 a.m." — three periods, fails the strict one-sentence rule.
  Fixed: rewritten as V3R ("3am", 78 chars, 1 period); original excluded.
- (W2) check_entry was one giant function (v1). Fixed: split into 5 named
  helpers + orchestrator (edit 2); output stayed byte-identical.
- (W3) T7 (rollback, 5-1 in its group) went 0-7 in the final — a
  group-stage beneficiary of a weaker group. No fix needed: the final
  round-robin correctly demoted it; the champion beat it margin 1.
- (W4) Topics API call failed 422 (names sent as string, not array) —
  same trap as the Noodle build. Fixed with names[] format; topics
  verified installed (ai-agent, makefun, ai-runs-late).

## Verdict

READY TO SUBMIT. Champion is the coordinator's main pick, confirmed
undefeated (7-0) by the internal tournament. No rule violations, no
code defects, strength test 10/10, submission proof complete.
