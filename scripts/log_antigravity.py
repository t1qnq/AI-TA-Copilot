#!/usr/bin/env python3
"""
Antigravity Log Scanner — bridges the gap for Google Antigravity IDE.
Scans ~/.gemini/antigravity/brain/ for recent conversation logs.
"""
import json
import os
import sys
import subprocess
import argparse
import io
from datetime import datetime, timezone, timedelta
from pathlib import Path

VN_TZ = timezone(timedelta(hours=7))

def git(cmd):
    try:
        return subprocess.check_output(cmd, shell=True, text=True, stderr=subprocess.DEVNULL).strip()
    except Exception:
        return ""

def get_repo_name():
    url = git("git remote get-url origin")
    if url:
        return url.split("/")[-1].replace(".git", "")
    return os.path.basename(os.getcwd())

def scan_antigravity(hours=24, conversation_id=None, dry_run=False, all_sessions=False):
    """Scan Antigravity brain for conversation logs."""
    app_data = os.environ.get("APPDATA")
    if not app_data:
        # Fallback for other systems if needed
        brain_path = Path.home() / ".gemini" / "antigravity" / "brain"
    else:
        # Windows typically uses AppData\Roaming, but .gemini might be in home
        brain_path = Path.home() / ".gemini" / "antigravity" / "brain"
        if not brain_path.exists():
            brain_path = Path(app_data) / ".gemini" / "antigravity" / "brain"

    if not brain_path.exists():
        print(f"[scanner] Brain path not found: {brain_path}")
        return

    repo_name = get_repo_name()
    branch = git("git rev-parse --abbrev-ref HEAD")
    commit = git("git rev-parse --short HEAD")
    student = git("git config user.email")
    
    cutoff = datetime.now() - timedelta(hours=hours)
    found_any = False
    
    # Iterate through conversation folders
    folders = [f for f in brain_path.iterdir() if f.is_dir() and f.name != "tempmediaStorage"]
    
    if conversation_id:
        folders = [f for f in folders if f.name == conversation_id]
    
    log_dir = Path(".ai-log")
    log_dir.mkdir(exist_ok=True)
    log_file = log_dir / "session.jsonl"
    
    entries = []

    for folder in folders:
        # Check folder modification time
        mtime = datetime.fromtimestamp(folder.stat().st_mtime)
        if not all_sessions and not conversation_id and mtime < cutoff:
            continue
            
        # Try to find transcript files
        # Known patterns: overview.txt or artifacts matching project context
        potential_files = list(folder.glob("**/*.txt")) + list(folder.glob("*.md"))
        
        for pfile in potential_files:
            try:
                # Basic check: does it contain repo context?
                content = pfile.read_text(encoding="utf-8", errors="ignore")
                if repo_name.lower() in content.lower():
                    # Extract last user prompt (rough heuristic)
                    # For Antigravity, we often look for the latest lines
                    lines = content.splitlines()
                    last_prompt = ""
                    for line in reversed(lines):
                        if line.strip().startswith("User:") or line.strip().startswith("USER:"):
                            last_prompt = line.split(":", 1)[1].strip()
                            break
                        if len(line.strip()) > 20 and not line.strip().startswith("#"):
                             # Fallback to any long text line if no explicit "User:"
                             last_prompt = line.strip()
                             break

                    if not last_prompt:
                        continue

                    entry = {
                        "ts": datetime.fromtimestamp(pfile.stat().st_mtime, VN_TZ).isoformat(),
                        "tool": "antigravity",
                        "event": "AutoScan",
                        "session_id": folder.name,
                        "model": "gemini-flash", # Antigravity default
                        "repo": repo_name,
                        "branch": branch,
                        "commit": commit,
                        "student": student,
                        "prompt": last_prompt[:1000],
                        "file_scanned": str(pfile.relative_to(brain_path))
                    }
                    entries.append(entry)
                    found_any = True
                    break # One entry per folder is usually enough
            except Exception as e:
                continue

    if dry_run:
        print(f"[dry-run] Would log {len(entries)} entries.")
        for e in entries:
            print(f"  - [{e['ts']}] {e['prompt'][:100]}...")
    else:
        if entries:
            with open(log_file, "a", encoding="utf-8") as f:
                for e in entries:
                    f.write(json.dumps(e, ensure_ascii=False) + "\n")
            print(f"[scanner] Logged {len(entries)} Antigravity sessions.")
        else:
            if not conversation_id:
                print(f"[scanner] No recent Antigravity sessions found for '{repo_name}' in last {hours}h.")

def main():
    if sys.platform == "win32":
        try:
            sys.stdout.reconfigure(encoding='utf-8')
        except (AttributeError, io.UnsupportedOperation):
            pass

    parser = argparse.ArgumentParser(description="Scan Antigravity logs.")
    parser.add_argument("--hours", type=int, default=24, help="Scan last N hours")
    parser.add_argument("--conversation-id", type=str, help="Scan a specific UUID")
    parser.add_argument("--auto", action="store_true", help="Automatic mode for pre-push hook")
    parser.add_argument("--dry-run", action="store_true", help="Print instead of saving")
    parser.add_argument("--all", action="store_true", help="Scan ALL sessions in brain")
    
    args = parser.parse_args()
    scan_antigravity(hours=args.hours, conversation_id=args.conversation_id, dry_run=args.dry_run, all_sessions=args.all)

if __name__ == "__main__":
    main()
