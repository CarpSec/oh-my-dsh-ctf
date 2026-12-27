#!/usr/bin/env python3
"""Print context-usage metrics for one DSH session log.

Usage:
  python3 scripts/session-metrics.py <session.v4.jsonl.zstd>

Needs the `zstd` CLI on PATH (or ZSTD=/path/to/zstd).
Counts characters, not tokens: a fast, dependency-free proxy used by the
Pi-mode evaluation in docs/PI_MODE_EVAL.md.
"""
import collections
import json
import os
import shutil
import subprocess
import sys


def decompress(path):
    zstd = os.environ.get("ZSTD") or shutil.which("zstd")
    if zstd:
        return subprocess.run([zstd, "-dc", path], capture_output=True, check=True).stdout.decode("utf-8", "replace")
    raise SystemExit("zstd CLI not found; set ZSTD=/path/to/zstd")


def main():
    if len(sys.argv) != 2:
        raise SystemExit("usage: session-metrics.py <session.v4.jsonl.zstd>")
    events = [json.loads(line) for line in decompress(sys.argv[1]).splitlines() if line.strip()]
    system_chars = 0
    injections = []
    tools = []
    steps = 0
    tool_calls = collections.Counter()
    for event in events:
        kind = event.get("type")
        data = event.get("data", {})
        if kind == "system/message":
            message = data.get("message", {})
            system_chars += sum(len(b.get("text", "")) for b in message.get("content", []) if isinstance(b, dict))
        elif kind == "user/message":
            source = data.get("source", {}).get("kind", "?")
            text = "".join(b.get("text", "") for b in data.get("content", []) if isinstance(b, dict))
            injections.append((event.get("seq"), source, len(text)))
        elif kind == "request/header":
            tools = [t.get("name") for t in data.get("header", {}).get("tools", [])]
        elif kind == "step/end":
            steps += 1
        elif kind == "tool/call":
            tool_calls[data.get("name")] += 1
    injected_chars = sum(length for _, _, length in injections)
    print("system prompt chars :", system_chars)
    print("injections          :", len(injections), "messages /", injected_chars, "chars")
    for seq, source, length in injections:
        print(f"  seq={seq} {source}={length}")
    print("context before request 1 (chars):", system_chars + sum(length for seq, _, length in injections if seq is not None))
    print("tools               :", len(tools))
    print("tool calls          :", sum(tool_calls.values()), dict(tool_calls))
    print("steps               :", steps)


if __name__ == "__main__":
    main()
