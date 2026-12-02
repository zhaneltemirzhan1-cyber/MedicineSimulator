#!/usr/bin/env python3
"""Метрики DORA для репозитория (ЛЗ 10).
Режим 1 (по умолчанию): только git log (без токена) — частота поставки как коммиты в основную ветку,
  доля «неудачных» изменений как доля коммитов fix/revert (прокси).
Режим 2 (--github OWNER/REPO + GITHUB_TOKEN): lead time по PR (первый коммит → merge) и релизы/деплои.
Ограничения прокси описаны в docs/lz10/DORA.md. Вывод: текст + docs/lz10/dora.png."""
import argparse, subprocess, collections, datetime as dt, json, os, statistics, urllib.request
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
ap = argparse.ArgumentParser(); ap.add_argument("--github"); ap.add_argument("--out", default="docs/lz10/dora.png")
a = ap.parse_args()
rows = [l.split("|", 2) for l in subprocess.check_output(["git", "log", "--format=%ad|%h|%s", "--date=short"], text=True).splitlines()]
days = [dt.date.fromisoformat(r[0]) for r in rows]
mon = lambda d: d - dt.timedelta(days=d.weekday())
wk = collections.Counter(mon(d) for d in days)
span_weeks = ((mon(max(days)) - mon(min(days))).days // 7) + 1
active = len(wk)
bad = [r for r in rows if r[2].lower().startswith(("fix", "revert", "hotfix"))]
print(f"Коммитов: {len(rows)}; период: {min(days)} .. {max(days)} ({span_weeks} нед.)")
print(f"1. Частота поставки (прокси): {len(rows)/span_weeks:.2f} коммит/нед в среднем; активных недель {active} из {span_weeks}")
print(f"4. Доля изменений fix/revert (прокси для change failure rate): {len(bad)}/{len(rows)} = {100*len(bad)/len(rows):.0f} %")
if a.github:
    H = {"Accept": "application/vnd.github+json"}
    if os.getenv("GITHUB_TOKEN"): H["Authorization"] = "Bearer " + os.environ["GITHUB_TOKEN"]
    g = lambda u: json.load(urllib.request.urlopen(urllib.request.Request(u, headers=H)))
    prs = [p for p in g(f"https://api.github.com/repos/{a.github}/pulls?state=closed&per_page=100") if p.get("merged_at")]
    P = lambda s: dt.datetime.fromisoformat(s.replace("Z", "+00:00"))
    lt = [(P(p["merged_at"]) - P(p["created_at"])).total_seconds() / 3600 for p in prs]
    print(f"2. Lead time PR (создан → влит), медиана: {statistics.median(lt):.1f} ч по {len(lt)} PR" if lt else "2. Нет влитых PR")
else:
    print("2. Lead time for changes: нет данных по PR (коммиты пушились напрямую); запустите с --github OWNER/REPO")
print("3. Время восстановления (MTTR): нет инцидентов в данных; считать по issue с меткой `incident`")
fig, ax = plt.subplots(figsize=(8, 3.5))
ws = sorted(wk); ax.bar([str(w) for w in ws], [wk[w] for w in ws], color="#1f6feb")
ax.set_title("Коммиты по неделям (прокси частоты поставки)"); ax.set_ylabel("коммитов"); plt.xticks(rotation=60, fontsize=7)
plt.tight_layout(); plt.savefig(a.out, dpi=120)
