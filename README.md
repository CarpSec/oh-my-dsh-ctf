<p align="center">
  <img src="icon.svg" width="96" height="96" alt="oh-my-dsh-ctf icon">
</p>

<h1 align="center">oh-my-dsh-ctf</h1>

<p align="center">
  <strong>A stateful CTF workspace for DeepSeek Harness.</strong><br>
  Platform import → multi-agent solving → verified flags → write-ups in Markdown, DOCX and PDF.
</p>

<p align="center">
  <a href="https://github.com/deepseek-ai/deepseek-harness"><img alt="DeepSeek Harness plugin" src="https://img.shields.io/badge/DeepSeek%20Harness-plugin-4f8ff7"></a>
  <img alt="version 1.2.0" src="https://img.shields.io/badge/version-1.2.0-2ea44f">
  <a href="LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/license-MIT-2ea44f"></a>
  <a href="https://github.com/CarpSec/oh-my-dsh-ctf/stargazers"><img alt="GitHub stars" src="https://img.shields.io/github/stars/CarpSec/oh-my-dsh-ctf"></a>
</p>

<p align="center">
  <a href="README.md">English</a> · <a href="README.zh-CN.md">简体中文</a>
  <br>
  <a href="#why">Why</a> · <a href="#highlights">Highlights</a> · <a href="#screenshots">Screenshots</a> · <a href="#install">Install</a> · <a href="#usage">Usage</a> · <a href="#pi-mode">Pi mode</a> · <a href="#how-it-works">How it works</a>
</p>

## Why

A contest is a pipeline: read challenges, download attachments, dispatch solvers, chase flags, record confirmations, write the reports. LLMs are good at the first parts — **the Host should keep the books**.

- **LLM explores; the Host records.** State, permissions, confidence thresholds and directory boundaries belong to the Host.
- **One challenge, one isolated unit.** Own folder, own solver session, own status, own evidence.
- **A flag is only a candidate until you confirm it.** Auto-submit is opt-in.
- **Everything stays local.** State in `<root>/.ctf/`, files under your contest root.

## Highlights

- **Adaptive platform import.** **接入平台** gives agent0 the platform URL and account: it logs in, reads every practical challenge, downloads attachments and publishes them through `ctf_challenge_publish` (≤ 20 per batch). Every challenge is created like a manual one and starts its own solver session immediately.
- **Theory in triplicate.** One full-set session plus two overlapping segment sessions answer every question; a unanimous answer is auto-adopted only at confidence ≥ 0.9, otherwise a single judge session decides at once (and asks you below 0.8).
- **Flag first, write-up second.** Solvers report a candidate flag the moment they have one; a wrong flag resumes the same session. **自动提交（agent0 代为提交）** is off by default.
- **A file sidebar built for write-ups.** **▤ 目录** in the session header opens a category-grouped WP index above a collapsible directory tree with per-challenge status and `wp` badges. Clicking an entry reveals the file in your system file manager.
- **Three-format write-ups.** **最终题解wp** turns a contest template into `总WP.md`, `总WP.docx` and `总WP.pdf`; each challenge also gets `<方向>-<题目>-wp2.md`.
- **Pi mode (π).** CTF sessions run on a minimal agent preset — short persona, core tools + web, rules in `AGENTS.md`, no skill-catalog/time-context injection. [Details below](#pi-mode).

## Screenshots

<p align="center">
  <img src="docs/screenshot-challenges.webp" height="420" alt="CTF workspace: platform import progress, 检查新题, auto-submit switch, and challenge cards with status badges">
  <img src="docs/preview.webp" height="420" alt="File sidebar: WP index grouped by category above a collapsible directory tree">
  <img src="docs/screenshot-writeups.webp" height="420" alt="Write-up workspace: writer sessions and the three total report files">
</p>

<p align="center">
  <sub>Challenge cards, re-check and auto-submit · the file sidebar · write-up sessions and report files</sub>
</p>

## Install

**Requirements:** DeepSeek Harness desktop (0.4.0-rc.1 or newer 0.4.x; `engines.dsh` is `^0.4.0-rc.1`). For write-up export you also need Python 3 with `python-docx` (DOCX) and Chrome or Chromium (PDF).

1. Clone or download this repository, keeping the folder intact:

   ```bash
   git clone https://github.com/CarpSec/oh-my-dsh-ctf.git
   ```

2. In DeepSeek Harness open **Plugins → Add plugin**, choose the folder, and enable the bundle.
3. Click **CTF 模式** in the sidebar footer. On first entry, pick the root directory that will hold `理论题/`, `CTF/` and `最终题解wp/`.

Entering CTF mode opens a blank session in the **CTF** workspace; leaving CTF mode returns to the session you were on before.
To update later, `git pull` in the folder and reload the plugin.

## Usage

| Workspace | What it does |
| --- | --- |
| **理论题** | Enter the platform URL and account; agent0 discovers the platform, the Host runs the three-way + full-set answering flow, and final answers go back to agent0 for submission in one batch. |
| **CTF** | Create a challenge (`＋ 新题目`) or use **接入平台**. Each challenge folder holds `题目描述.md`, `附件/`, `分析/`, `解题脚本/`, `wp.md` and `AGENTS.md`. Candidate flags are confirmed in the challenge dialog; **检查新题** re-runs the same platform session. |
| **最终题解wp** | Upload a contest template and generate `总WP.md`, `总WP.docx`, `总WP.pdf`. |

**Platform import details.** agent0 never submits flags or starts remote instances; `needsRemote` may be `null` (the solver does local analysis first). Re-importing the same contest reuses the platform session, skips already-imported platform IDs and carries pending auto-submit work. After each import the plugin writes `CTF/导入结果.json` and removes the staging directory.

## Pi mode

New CTF sessions start on the **`ctf-pi`** agent preset:

- a 422-character persona; tools: read / write / edit / bash + `web_search` / `web_fetch`, plus the plugin's `ctf_*` protocol tools;
- static solver rules live in `<challenge>/AGENTS.md` instead of the prompt, and the follow-up prompt is ~180 chars;
- no `skill-catalog` or `time-context` injection; runtime context is only the working-directory line;
- DSH's compaction and the per-challenge sandbox are kept.

The **π 模式** chip in the CTF sidebar toggles Pi mode for future sessions (off = DSH standard preset); existing sessions keep the preset they started with.

Measured on the same synthetic challenge: system prompt **422 vs 6676** chars, first-request context **2.3k vs 12.7k** chars, tools **12 vs 36**; both runs reached `candidate`. That is n=1 — see [docs/PI_MODE_EVAL.md](docs/PI_MODE_EVAL.md) for full numbers and caveats.

## How it works

- `index.js` wires routes, tools and agent roles; `client.js` is the UI (sidebar, file panel, dialogs); `lib/controller.js` is the Host-side state machine and workflow controller; `lib/export.js` + `scripts/export_docx.py` build the write-ups.
- Authoritative state is `<root>/.ctf/state.json`; it is never read back from Markdown prose.

```text
<root>/
├─ .ctf/                    state, settings, sessions (JSON)
├─ 理论题/
├─ CTF/<方向>/<题目>/       描述、附件、分析、wp.md, AGENTS.md
└─ 最终题解wp/              总WP.md · 总WP.docx · 总WP.pdf
```

`state.json` records the root it belongs to. A `.ctf` moved to another root is not reused: on next initialization it is moved to `.ctf/stale-<timestamp>/` and a fresh state is created.

## Limitations

- Platform discovery uses agent0's normal tools; it is intentionally not a fixed platform adapter.
- Candidate flags are never treated as solved until you confirm them; the plugin does not contact the platform for that.
- DOCX export needs Python with `python-docx`; PDF needs Chrome or Chromium, and is rendered from the merged Markdown.
- Workflow callbacks are process-local: after a Host restart, state/files/sessions remain but an interrupted workflow does not resume itself.

## Contributing

Issues and pull requests are welcome. For larger changes, please open an issue first. If this helps with your next contest, a ⭐ is appreciated.

## License

[MIT](LICENSE) © CarpSec
