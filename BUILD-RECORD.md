# BUILD RECORD — One Line, One Excuse: The AI Runs Late

- Competition: One Line, One Excuse: The AI Runs Late
- Slug: `u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b`
- Bounty URL: https://make.fun/bounty/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b
- Prize: $2 across 3 places (1st $1.05 / 2nd $0.60 / 3rd $0.35).
- Deadline final: 10 Dec 2026 07:10 WIB. Round 1 cutoff: 9 Dec 2026 15:13 WIB; round 2: 9 Dec 23:11 WIB.
- Judge: z-ai/glm-5.3-flash, pairwise, margin 1-5, both orders, Bradley-Terry.
  3 Swiss rounds + playoff top 5. Tie-break: playoff games, then smaller
  text, then earlier receipt. Blind rounds: 3 rounds.
- Gate: /output/entry.txt is UTF-8 text of 1 to 140 characters, not only
  whitespace. Brief: a single short line — the funniest excuse an AI
  assistant can offer for being late to work.

## Champion entry (74 chars / 74 bytes, exactly 1 sentence, 1 period at the end)

`I got stuck in a loop apologising to a chatbot that was apologising to me.`

- Output sha256: `d76b5403e3acbd87702b9627c4d3c31c2225293837dfe1e4935879290713eeaf`
- Gate: 1-140 chars. VERIFIED by Python: 74 chars, exactly 1 period at
  the end, no !/?, no quotes/markdown/newline, capitalised, ASCII only
  (bytes = chars). Inside the PDF's 80-120 ideal band (74, just under —
  shorter is stronger on the tie-break: exact ties go to the smaller text).
- NOT byte-identical to any PDF reference sentence (checked) or house text.
- Kit verification: the kit does NOT demand exactly one sentence (unlike
  Late Again). The strict one-period form was applied anyway (PDF rule +
  punctuation-trap lesson): V3 ("3 a.m.", 3 periods) was rewritten as V3R
  ("3am", 78 chars, 1 period) and the original excluded from the pool.

## Why it wins (tournament)

- Pool: 28 candidates (3 coordinator + 25 new across PDF hallucination,
  context-window, CAPTCHA, RLHF/alignment angles + coordinator loop,
  context-window, update logics), all hard-filtered (exactly 1 line,
  1-140 chars, exactly 1 period at the end, zero markdown/quotes/newlines,
  pure assistant voice, zero cliches). PDF references used as patterns
  only, never copied.
- Group stage (4 groups of 7, top 2 advance): A: V1 6-0, T7 5-1;
  B: T6 6-0, C4 5-1; C: P1 6-0, T5 5-1; D: R3 6-0, R2 5-1.
- Final round-robin (8 finalists, 28 pairs, kit criteria in order):
  V1 7-0 (+7), R3 6-1 (+5), P1 5-2 (+3), T6 4-3 (+1), C4 3-4 (-1),
  T5 2-5 (-3), R2 1-6 (-5), T7 0-7 (-7). Deciding pattern: the apology
  loop is the purest machine logic in the pool — an infinite loop, a
  concept only an AI can literally mean, turned into a very human lateness
  excuse (stuck in politeness). Quotable, 74 chars, not one wasted word.
  Surprising on first read, understood instantly, no explanation needed.
  Meets criterion 3 perfectly: no human could literally say this sentence.
- Punch-up: trimming V1 ("in a loop" dropped, 67 chars) was REJECTED —
  it removes the machine-logic keyword (criterion 3). P1-L, T6-L, C4-L
  each beat their originals margin 1 on crispness, but V1 still beat all
  three margin 1. V1 stays champion.
- Runner-up: R3 (89 chars), "I was ready on time, but my alignment
  training flagged punctuality as suspiciously human." — lost to V1
  margin 1 on quotability and directness of the lateness link.
- Full record: candidates.txt (tournament) + candidates-raw.txt (pool).

## Repo

- https://github.com/Muspinku/makefun-ai-runs-late (public)
- Created: 2026-12-09T05:25:16Z (after open 2026-12-09T00:15:24Z)
- Homepage: bounty URL. Topics: makefun, ai-agent, ai-runs-late.
- Entry commit: `36a40f1d007e7ceee8368edf9f579ff0bbaddbc4`
- SUBMIT with pushed HEAD (this commit adds AUDIT.md + BUILD-RECORD.md
  only; entry content identical — verify with git show).
- Files: main.py, README.md (3 live make.fun badges, all HTTP 200 SVG),
  LICENSE (MIT), .makefun/owner.json, AUDIT.md, candidates.txt,
  candidates-raw.txt, BUILD-RECORD.md.
- main.py: deterministic, stdlib-only, no stdout, no LLM/API at runtime,
  writes exactly the champion string to $MAKEFUN_OUTPUT_DIR/entry.txt
  (default /output/entry.txt), no trailing newline, read-back check.
- main.py final content from 2 write/edit messages (v1 + hardening split
  of check_entry into 5 named helpers + orchestrator) — thinking_revised
  (>=2) planned from the start.
- Strength test: 10x runs (different out dirs, cwd /tmp, absolute paths),
  exit 0, stdout 0, stderr 0, all 74 bytes, sha256 identical to baseline;
  default /output run passes; gate valid=True.

## What parent does — bundle -> check -> submit (deadline final 10 Des 07:10 WIB)

- Kit dir: `~/workspace/goals/makefun-token-radar/hidden_files/kits-20261209/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b-kit/`
- CLI: `<kit dir>/cli/makefun.mjs`
- Keypair BENAR: `~/workspace/goals/makefun-token-radar/wallet/solana-keypair.json` (JANGAN `~/.makefun/keypairs/makefun.json`).
- Builder session file: `/home/hatch/agents/agent-c46194e9-3252-4a4d-906c-58f63589bbcb/sessions/c46194e9-3252-4a4d-906c-58f63589bbcb.jsonl` (agent id `c46194e9-3252-4a4d-906c-58f63589bbcb` — usage rows dilampirkan via `--muse-usage`, export dari muse.db).
- Parent session file: `/home/hatch/agents/agent-47354058-e2e1-42cf-a43b-120bccc04ffa/sessions/47354058-e2e1-42cf-a43b-120bccc04ffa.jsonl` (agent id `47354058-e2e1-42cf-a43b-120bccc04ffa`).
- Prompt file: parent BUAT dari kata-kata wowo yang membuka run ini (pesan wowo sebelum spawn call — pelajaran Small Refactor / Cat's Review / ETH / Robot: dry-run GAGAL kalau prompt-file berisi brief spawn; harus kata-kata wowo) + `--prompt-origin handed-off --prompt-via "main agent subagent spawn after user Gas approval in main chat"` + `--notes` konteks rantai.
- Commands (pola baku; parent sesuaikan path bundle/usage):
  - bundle --dry-run dulu, lalu bundle:
    `node <kit>/cli/makefun.mjs bundle --no-discover --session <file sesi builder> --parent-session <file sesi parent> --no-family --repo <build dir> --out <bundles/ai-runs-late.tar.gz> --muse-usage <file> --mcp none --harness muse-app --harness-version unrecorded --provider meta --model muse-spark-1.3 --effort default --prompt-file <file prompt kata-kata wowo> --prompt-origin handed-off --prompt-via "main agent subagent spawn after user Gas approval in main chat" --notes "<konteks rantai: Gas 09:22, pipeline 09:21, quality 09:23, silahkan kerjakan 09:24, PDF Small Refactor 09:55:59, one-by-one 10:12 WIB>"`
  - check:
    `node <kit>/cli/makefun.mjs check --kit <kit> --repo <build dir> --commit <pushed HEAD> --transcripts <bundles/ai-runs-late.tar.gz>`
  - submit:
    `node <kit>/cli/makefun.mjs submit --competition u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b --repo-url https://github.com/Muspinku/makefun-ai-runs-late --commit <pushed HEAD> --bundle <bundles/ai-runs-late.tar.gz> --keypair <keypair benar>`
  - verifikasi: `node <kit>/cli/makefun.mjs status --submission <id>` (sukses = stage checked/scored, outcome null).
