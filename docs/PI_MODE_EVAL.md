# Pi mode — validation & evaluation (2026-12-28)

Measured on DSH `0.4.0-rc.1` with the local GZCTF range (`http://127.0.0.1/`).
No credentials are recorded here.

## P0 — end-to-end validation

1. Entering CTF mode opens a blank session whose agent-preset picker shows **Pi 模式**.
2. A one-line prompt ("只回复 OK") returned `OK`; its session log has a `system/message`
   of 422 chars (just the `ctf-pi` persona) and one `runtime-context` user message
   carrying only the working-directory section.
3. A synthetic challenge (`AGENTS.md` + `note.txt`) was solved end-to-end by the
   `ctf-pi` solver: read `note.txt` → `ctf_report_flag` → `wp.md` → status `candidate`.

## P1 — AGENTS.md migration

The solver's static rules now live in `<challenge>/AGENTS.md`, written by
`CtfController.writeChallengeAgentsFile()`. `buildChallengePrompt()` only sends the
dynamic bits (category/title, needsRemote branch, a pointer to AGENTS.md).
`dsh-agent-instructions` injects the file automatically (verified: `agent-instructions`
user message, 1326 chars). Automated: n/a (manual E2E + session-log inspection).

## P2 — per-role tool usage

Tool calls across 60 sessions of 长城杯 (46 challenge-solvers, 12 report-writers,
1 report-lead, 1 challenge-platform), standard preset:

| role | top tools (count) |
|---|---|
| challenge-solver | bash 1457, read 87, web_search 41, ctf_wait_for_remote 25, write 24, ctf_report_flag 17, web_fetch 16, apply_patch 13 |
| theory solver/judge (旧 插件杯) | ctf_theory_* ~ 148, web_search 53, web_fetch 10, bash 50, read 4 |
| report-writer | bash 253, read 131, ctf_report_write 14, write 3, edit 2, grep 2 |
| report-lead | bash 27, read 3, ctf_report_set_spec 1, present 1 |
| challenge-platform | bash 125, ctf_challenge_publish 9, ctf_challenge_finish_import 9, job_output 4 |

Conclusion: `web_search` / `web_fetch` are materially used by solvers and theory
roles → `tool-web` was added back to the `ctf-pi` preset. The other extra standard
tools (skill catalog, plan, todo, subagent, job/schedule, goal) were not needed by
CTF solvers. Tools such as `cua_run_code` / `load_workspace_dependencies` are
host-level and cannot be removed by an agent preset.

## P3 — A/B on the same synthetic challenge

Same statement (`note.txt` → flag), one run per preset. Both reached `candidate`.
Numbers are **characters** (no token usage in the session log), from the session
logs via `scripts/session-metrics.py`.

| metric | Pi (`ctf-pi`) | Standard |
|---|---:|---:|
| system prompt chars | 422 | 6676 |
| injected messages | 5 | 7 |
| injected chars | 1912 | 6041 |
| context chars before request 1 | 2334 | 12717 |
| tools | 10 (12 after adding web) | 36 |
| tool calls | 9 | 9 |
| steps | 6 | 5 |
| outcome | candidate | candidate |

Caveat: one synthetic challenge, n=1 per arm — directional only. No conclusion about
solve-rate; needs a larger sample.

## P0/P1 real platform import

`接入平台` against the local GZCTF range: imported **15 challenges** into 长城杯
(`ctfImport.phase=done`, `importedCount=15`), solver sessions were created for all
of them on `ctf-pi` (verified on the first: system 422 chars, prompt 186 chars,
`agent-instructions` 1334 chars, 12 tools including `web_search` / `web_fetch`).
At the time of writing 13 of 15 were `candidate` and 2 still `solving` (around 01:19 local); none had errored.

## Re-run

```bash
zstd -dc <session.v4.jsonl.zstd> | head   # or:
python3 scripts/session-metrics.py <session.v4.jsonl.zstd>
```
