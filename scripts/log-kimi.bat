@echo off
chcp 65001 >nul
cd /d "%~dp0.."
python scripts\kimi_watcher.py
git push
