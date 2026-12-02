#!/usr/bin/env python3
"""Метрики потока из GitHub Issues (ЛЗ 9): throughput, cycle time среднее и p85.
Запуск: GITHUB_TOKEN=... python3 scripts/pm/flow_metrics.py --repo OWNER/REPO --since 2026-10-05 --until 2026-10-18
Cycle time = closed_at - created_at (допущение: нет отдельной отметки начала работ; при наличии
события labeled 'In Progress' лучше считать от него)."""
import argparse, json, os, statistics, urllib.request, datetime as dt
ap = argparse.ArgumentParser()
ap.add_argument("--repo", default="zhaneltemirzhan1-cyber/MedicineSimulator")
ap.add_argument("--since", required=True); ap.add_argument("--until", required=True)
a = ap.parse_args()
H = {"Accept": "application/vnd.github+json"}
if os.getenv("GITHUB_TOKEN"): H["Authorization"] = "Bearer " + os.environ["GITHUB_TOKEN"]
def get(url): return json.load(urllib.request.urlopen(urllib.request.Request(url, headers=H)))
issues, page = [], 1
while True:
    batch = get(f"https://api.github.com/repos/{a.repo}/issues?state=closed&per_page=100&page={page}")
    if not batch: break
    issues += [i for i in batch if "pull_request" not in i]; page += 1
p = lambda s: dt.datetime.fromisoformat(s.replace("Z", "+00:00"))
lo, hi = dt.datetime.fromisoformat(a.since + "T00:00:00+00:00"), dt.datetime.fromisoformat(a.until + "T23:59:59+00:00")
sel = [i for i in issues if lo <= p(i["closed_at"]) <= hi]
ct = sorted((p(i["closed_at"]) - p(i["created_at"])).total_seconds() / 86400 for i in sel)
print(f"Закрыто задач (throughput): {len(sel)}")
if ct:
    print(f"Cycle time среднее: {statistics.mean(ct):.1f} дн.; p85: {ct[min(len(ct)-1, int(0.85*len(ct)))]:.1f} дн.")
