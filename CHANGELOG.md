# Changelog

## 1.2.0 — 2026-12-28

- Pi mode: `ctf-pi` agent preset (short persona, core tools + web, no skill-catalog/time-context, cwd-only runtime context) + sidebar `π 模式` toggle.
- Move the solver's static rules from the prompt into per-challenge `AGENTS.md`; the follow-up prompt is now ~180 chars.
- Add `docs/PI_MODE_EVAL.md`, `scripts/session-metrics.py`; measure Pi vs standard preset.

## 1.1.0 — 2026-12-27

- Pi mode (surface): `ctf-pi` preset, `settings.piMode`, `/settings/pi-mode`, π chip.
- Auto-open a blank session in the CTF workspace when entering CTF mode; restore the previous session on exit.
- Skippable splash screen on entering CTF mode.
- Rename to oh-my-dsh-ctf; DSH 0.4.0-rc.1 compatibility (`engines.dsh`).

## 1.0.0 — 2026-12-26

- Initial public release.
