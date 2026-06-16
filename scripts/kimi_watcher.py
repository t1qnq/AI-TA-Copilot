#!/usr/bin/env python3
"""
Kimi Session Watcher — auto-log Kimi CLI conversations to .ai-log/session.jsonl
Watches ~/.kimi/sessions/ and parses context.jsonl into normalized log entries.
"""
import io
import json
import os
import subprocess
import sys
import time
from datetime import datetime, timezone, timedelta
from pathlib import Path

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

VN_TZ = timezone(timedelta(hours=7))
KIMI_DIR = Path.home() / ".kimi" / "sessions"
LOG_FILE = Path(os.environ.get("AI_LOG_DIR", ".ai-log")) / "session.jsonl"
STATE_FILE = LOG_FILE.parent / ".kimi_watcher_state.json"

SKIP_PREFIXES = ("<system-reminder>", "<notification ", "Plan mode is active",
                 "You are in Plan mode", "You MUST NOT make any edits", "Workflow:")


def git(cmd):
    try:
        return subprocess.check_output(cmd, shell=True, text=True, stderr=subprocess.DEVNULL).strip()
    except Exception:
        return ""


def repo_info():
    remote = git("git remote get-url origin")
    return {
        "repo": remote.split("/")[-1].replace(".git", "") if remote else "",
        "branch": git("git rev-parse --abbrev-ref HEAD"),
        "commit": git("git rev-parse --short HEAD"),
        "student": git("git config user.email"),
    }


def active_sessions():
    if not KIMI_DIR.exists():
        return []
    cutoff = time.time() - 1800
    sessions = []
    for wd in KIMI_DIR.iterdir():
        if not wd.is_dir():
            continue
        for sd in wd.iterdir():
            if not sd.is_dir():
                continue
            cf = sd / "context.jsonl"
            if cf.exists() and cf.stat().st_mtime > cutoff:
                title = ""
                try:
                    with open(sd / "state.json", encoding="utf-8") as f:
                        title = json.load(f).get("custom_title", "")
                except Exception:
                    pass
                sessions.append({
                    "key": f"{wd.name}/{sd.name}",
                    "path": sd,
                    "title": title,
                    "mtime": cf.stat().st_mtime,
                })
    return sorted(sessions, key=lambda s: s["mtime"], reverse=True)


def load_state():
    if STATE_FILE.exists():
        try:
            with open(STATE_FILE, encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            pass
    return {}


def save_state(state):
    LOG_FILE.parent.mkdir(exist_ok=True)
    with open(STATE_FILE, "w", encoding="utf-8") as f:
        json.dump(state, f)


def skip_prompt(p):
    if isinstance(p, list):
        p = " ".join(str(x) for x in p)
    p = str(p) if p else ""
    return not p or any(p.startswith(x) for x in SKIP_PREFIXES)


def parse_session(session, state):
    cf = session["path"] / "context.jsonl"
    pos = state.get(session["key"], 0)
    size = cf.stat().st_size
    if size < pos:
        pos = 0

    with open(cf, "r", encoding="utf-8") as f:
        f.seek(pos)
        lines = f.readlines()
        new_pos = f.tell()

    messages = []
    for line in lines:
        line = line.strip()
        if line:
            try:
                messages.append(json.loads(line))
            except json.JSONDecodeError:
                continue

    entries = []
    info = repo_info()
    i = 0
    while i < len(messages):
        msg = messages[i]
        if msg.get("role") != "user":
            i += 1
            continue

        prompt = msg.get("content", "")
        if skip_prompt(prompt):
            i += 1
            continue

        # Normalize prompt to string
        if isinstance(prompt, list):
            prompt = " ".join(str(x) for x in prompt)
        prompt = str(prompt) if prompt else ""

        response = ""
        tool_calls = []
        j = i + 1
        while j < len(messages):
            nm = messages[j]
            if nm.get("role") == "assistant":
                response = nm.get("content", "")
                tool_calls = nm.get("tool_calls", [])
                break
            if nm.get("role") in ("_checkpoint", "_usage", "tool"):
                j += 1
                continue
            break

        entries.append({
            "ts": datetime.now(VN_TZ).isoformat(),
            "tool": "kimi",
            "event": "UserPromptSubmit",
            "session_id": "",
            "model": os.environ.get("KIMI_MODEL", "kimi-k2"),
            **info,
            "prompt": prompt[:1000],
            "response_summary": response[:500],
            "tool_count": len(tool_calls),
            "note": "Logged via filesystem watcher (Kimi has no native hooks)",
        })
        i = j + 1 if j > i else i + 1

    state[session["key"]] = new_pos
    return entries


def append(entries):
    if not entries:
        return 0
    LOG_FILE.parent.mkdir(exist_ok=True)
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        for e in entries:
            f.write(json.dumps(e, ensure_ascii=False) + "\n")
    return len(entries)


def main():
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--watch", action="store_true", help="Run as daemon")
    parser.add_argument("--status", action="store_true", help="Show status")
    parser.add_argument("--interval", type=int, default=5)
    args = parser.parse_args()

    if args.status:
        state = load_state()
        print(f"[kimi-watcher] Active sessions: {len(active_sessions())}")
        for s in active_sessions():
            pending = max(0, (s["path"] / "context.jsonl").stat().st_size - state.get(s["key"], 0))
            print(f"  {s['title'][:50] or s['key'][:16]}... ({pending:,} bytes pending)")
        return

    if args.watch:
        print(f"[kimi-watcher] Watching {KIMI_DIR} (Ctrl+C to stop)")
        try:
            while True:
                run()
                time.sleep(args.interval)
        except KeyboardInterrupt:
            print("\n[kimi-watcher] Stopped.")
        return

    run()


def run():
    sessions = active_sessions()
    if not sessions:
        print("[kimi-watcher] No active sessions.")
        return

    state = load_state()
    total = 0
    for s in sessions:
        entries = parse_session(s, state)
        count = append(entries)
        if count:
            print(f"[kimi-watcher] {s['title'][:40] or s['key'][:16]}... — {count} entries")
        total += count

    save_state(state)
    print(f"[kimi-watcher] Total: {total} entries → {LOG_FILE}")


if __name__ == "__main__":
    main()
