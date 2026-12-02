#!/usr/bin/env python3
"""Прогноз завершения бэклога методом Монте-Карло (ЛЗ 6).
Использование:
  python3 scripts/pm/monte_carlo.py --backlog 14                 # throughput из git log (коммиты/неделю)
  python3 scripts/pm/monte_carlo.py --backlog 14 --csv done.csv  # CSV с колонкой week_done (число закрытых задач за неделю)
Воспроизводимость: фиксированный seed. Только numpy + matplotlib."""
import argparse, subprocess, collections, datetime as dt
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

def weekly_from_git():
    out = subprocess.check_output(["git", "log", "--format=%ad", "--date=short"], text=True).split()
    days = [dt.date.fromisoformat(d) for d in out]
    mon = lambda d: d - dt.timedelta(days=d.weekday())
    start, end = mon(min(days)), mon(max(days))
    counts = collections.Counter(mon(d) for d in days)
    weeks, w = [], start
    while w <= end:
        weeks.append(counts.get(w, 0)); w += dt.timedelta(days=7)
    return weeks

ap = argparse.ArgumentParser()
ap.add_argument("--backlog", type=int, required=True)
ap.add_argument("--csv"); ap.add_argument("--runs", type=int, default=10000)
ap.add_argument("--out", default="docs/lz6"); ap.add_argument("--seed", type=int, default=42)
a = ap.parse_args()

if a.csv:
    import csv
    weeks = [int(r["week_done"]) for r in csv.DictReader(open(a.csv))]
else:
    weeks = weekly_from_git()
rng = np.random.default_rng(a.seed)
tp = np.array(weeks)
if tp.sum() == 0: raise SystemExit("нулевой throughput")
res = np.empty(a.runs, dtype=int)
for i in range(a.runs):
    done = weeks_n = 0
    while done < a.backlog:
        done += rng.choice(tp); weeks_n += 1
    res[i] = weeks_n
pct = {p: int(np.percentile(res, p)) for p in (50, 70, 85, 95)}
print(f"Недель наблюдений: {len(tp)}, ненулевых: {(tp>0).sum()}, throughput (средн.): {tp.mean():.2f}/нед")
print(f"Backlog={a.backlog}, прогонов={a.runs}")
for p, v in pct.items(): print(f"P{p}: {v} нед")
fig, ax = plt.subplots(1, 2, figsize=(11, 4))
ax[0].hist(res, bins=range(res.min(), res.max() + 2), color="#1f6feb"); ax[0].set_title("Распределение срока (недели)")
ax[0].set_xlabel("недель до завершения"); ax[0].set_ylabel("прогонов")
xs = np.sort(res); ax[1].plot(xs, np.arange(1, a.runs + 1) / a.runs, color="#1f6feb")
for p, v in pct.items(): ax[1].axvline(v, ls="--", color="gray"); ax[1].text(v, 0.05, f"P{p}={v}", rotation=90)
ax[1].set_title("Кумулятивная вероятность"); ax[1].set_xlabel("недель"); ax[1].set_ylabel("P(готово)")
plt.tight_layout(); plt.savefig(f"{a.out}/monte_carlo.png", dpi=120)
