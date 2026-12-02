# ЛЗ №11 Runbook: восстановление БД из резервной копии

**Сценарий:** БД PostgreSQL повреждена или потеряны данные. **Цели:** RTO ≤ 2 ч, RPO ≤ 24 ч (NFR-09).
**Предусловие:** есть ежедневная резервная копия (⚠ настроить cron, см. шаг «Резервное копирование»).
Команды проверены по `docker-compose.prod.yml` (сервис `postgres`, пользователь по умолчанию `superuser`, БД `medsim`); ⚠ **выполните учебное восстановление на копии и зафиксируйте фактическое время**.

## Резервное копирование (ежедневно)

```bash
docker compose -f docker-compose.prod.yml exec -T postgres \
  pg_dump -U "$POSTGRES_USER" -Fc "$POSTGRES_DB" > backup/medsim-$(date +%F).dump
```

Хранить минимум 7 копий вне сервера.

## Восстановление

1. Объявить окно работ, остановить API: `docker compose -f docker-compose.prod.yml stop backend`.
2. Сделать копию текущего состояния (если БД доступна): команда pg_dump выше с суффиксом `-before-restore`.
3. Пересоздать БД:
   ```bash
   docker compose -f docker-compose.prod.yml exec -T postgres psql -U "$POSTGRES_USER" -d postgres \
     -c "DROP DATABASE IF EXISTS $POSTGRES_DB;" -c "CREATE DATABASE $POSTGRES_DB;"
   ```
4. Загрузить копию:
   ```bash
   docker compose -f docker-compose.prod.yml exec -T postgres \
     pg_restore -U "$POSTGRES_USER" -d "$POSTGRES_DB" --no-owner < backup/medsim-YYYY-MM-DD.dump
   ```
5. Применить миграции: `docker compose -f docker-compose.prod.yml run --rm migrate`.
6. Запустить API: `docker compose -f docker-compose.prod.yml start backend`.
7. Проверить: `GET /health`, вход, одно упражнение, число записей в `Attempt` совпадает с ожидаемым.
8. Сообщить спонсору, завести issue `incident`, назначить postmortem.

## Эскалация

Если шаги 3–5 не удались за 60 минут — эскалировать менеджеру проекта и спонсору.
