#!/usr/bin/env python3
"""ИИ-ассистент PM (ЛЗ 13): черновик еженедельного статуса из git и (опционально) GitHub Issues.
  python3 scripts/pm/weekly_report.py --days 7                 # детерминированная часть, без ИИ
  python3 scripts/pm/weekly_report.py --days 7 --ollama qwen2.5:7b   # + резюме локальной моделью
ЗАПРЕЩЕНО передавать модели: персональные данные, e-mail, токены, содержимое .env (см. docs/lz13/GUIDE.md).
Передаются только заголовки коммитов и issue."""
import argparse, subprocess, json, urllib.request, datetime as dt
ap = argparse.ArgumentParser(); ap.add_argument("--days", type=int, default=7); ap.add_argument("--ollama")
a = ap.parse_args()
since = (dt.date.today() - dt.timedelta(days=a.days)).isoformat()
commits = subprocess.check_output(["git", "log", f"--since={since}", "--format=%h %ad %s", "--date=short"], text=True).strip().splitlines()
lines = [f"# Статус за период с {since}", "", f"Коммитов: {len(commits)}", ""] + [f"- {c}" for c in commits] or ["Нет изменений"]
report = "\n".join(lines)
if a.ollama and commits:
    prompt = "Составь краткий статус проекта (3–5 предложений) строго по списку коммитов, ничего не добавляй:\n" + "\n".join(commits)
    req = urllib.request.Request("http://localhost:11434/api/generate", json.dumps({"model": a.ollama, "prompt": prompt, "stream": False, "options": {"temperature": 0}}).encode(), {"Content-Type": "application/json"})
    report += "\n\n## Резюме модели (ТРЕБУЕТ ПРОВЕРКИ)\n" + json.load(urllib.request.urlopen(req, timeout=180))["response"].strip()
print(report)
