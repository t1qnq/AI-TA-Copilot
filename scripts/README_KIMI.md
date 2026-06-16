# Kimi Log Watcher

Tự động log Kimi CLI conversations vào `.ai-log/session.jsonl`.

## Usage

```bash
python scripts/kimi_watcher.py        # Log một lần
python scripts/kimi_watcher.py --watch # Chạy daemon
python scripts/kimi_watcher.py --status # Xem status
```

## Workflow

1. Chat với Kimi bình thường
2. Trước khi push: `python scripts/kimi_watcher.py`
3. Push code: `git push` (pre-push hook tự submit log)
