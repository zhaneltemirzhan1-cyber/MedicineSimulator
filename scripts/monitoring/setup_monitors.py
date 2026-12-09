#!/usr/bin/env python3
"""Создает мониторы MedSim в Uptime Kuma через API (ЛЗ 11).
Установка: pip install uptime-kuma-api
Запуск:    KUMA_URL=http://localhost:3001 KUMA_USER=admin KUMA_PASSWORD=... python3 scripts/monitoring/setup_monitors.py
Учетные данные задаются только переменными окружения, в репозиторий не записываются.
Скрипт не проверялся на живом Kuma в среде разработки без Docker: при первом запуске сверьте мониторы в интерфейсе."""
import os, sys
from uptime_kuma_api import UptimeKumaApi, MonitorType

URL = os.environ.get("KUMA_URL", "http://localhost:3001")
API = os.environ.get("MEDSIM_API", "http://host.docker.internal:8080")
WEB = os.environ.get("MEDSIM_WEB", "http://host.docker.internal:5173")
MONITORS = [
    {"name": "MedSim API /health", "type": MonitorType.HTTP, "url": f"{API}/health", "interval": 60, "maxretries": 2,
     "accepted_statuscodes": ["200-299"], "keyword": None},
    {"name": "MedSim API: ключевое слово ok", "type": MonitorType.KEYWORD, "url": f"{API}/health", "keyword": "ok", "interval": 60, "maxretries": 2},
    {"name": "MedSim API: список специальностей", "type": MonitorType.HTTP, "url": f"{API}/api/specialties", "interval": 120, "maxretries": 2,
     "accepted_statuscodes": ["200-299"]},
    {"name": "MedSim веб-приложение", "type": MonitorType.HTTP, "url": WEB, "interval": 120, "maxretries": 2,
     "accepted_statuscodes": ["200-299"]},
]
user, password = os.environ.get("KUMA_USER"), os.environ.get("KUMA_PASSWORD")
if not user or not password: sys.exit("Задайте KUMA_USER и KUMA_PASSWORD")
with UptimeKumaApi(URL) as api:
    api.login(user, password)
    existing = {m["name"] for m in api.get_monitors()}
    for m in MONITORS:
        if m["name"] in existing: print("уже есть:", m["name"]); continue
        params = {k: v for k, v in m.items() if v is not None}
        api.add_monitor(**params); print("создан:", m["name"])
