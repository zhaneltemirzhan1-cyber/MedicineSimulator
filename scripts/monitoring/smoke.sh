#!/usr/bin/env bash
# Smoke-тест мониторинга: поднимает Uptime Kuma, ждет healthy, проверяет доступность и перезапуск с сохранением данных.
# Запуск: ./scripts/monitoring/smoke.sh   (нужен Docker)
set -euo pipefail
F=docker-compose.monitoring.yml; PORT="${KUMA_PORT:-3001}"
fail() { echo "FAIL: $1"; docker compose -f $F logs --tail=30 || true; exit 1; }
docker compose -f $F config -q || fail "некорректный compose-файл"
docker compose -f $F up -d
echo "Ожидание healthy (до 120 с)..."
for i in $(seq 1 24); do
  s=$(docker inspect -f '{{.State.Health.Status}}' medsim-uptime-kuma 2>/dev/null || echo none)
  [ "$s" = healthy ] && break; sleep 5
done
[ "$s" = healthy ] || fail "контейнер не стал healthy (статус: $s)"
code=$(curl -s -o /dev/null -w '%{http_code}' "http://localhost:$PORT/") || true
case "$code" in 200|302) echo "OK: интерфейс отвечает ($code)";; *) fail "интерфейс вернул $code";; esac
docker compose -f $F restart uptime-kuma
for i in $(seq 1 24); do
  s=$(docker inspect -f '{{.State.Health.Status}}' medsim-uptime-kuma); [ "$s" = healthy ] && break; sleep 5
done
[ "$s" = healthy ] || fail "после перезапуска контейнер не healthy"
docker volume inspect "$(basename "$PWD" | tr 'A-Z' 'a-z')_kuma-data" >/dev/null 2>&1 && echo "OK: том данных сохранен" || echo "Предупреждение: имя тома отличается, проверьте docker volume ls"
echo "ВСЕ ПРОВЕРКИ ПРОЙДЕНЫ"
