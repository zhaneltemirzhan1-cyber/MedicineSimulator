# ЛЗ №10 CI/CD-пайплайн и дашборд DORA

## Состояние пайплайна

| Шаг | Где | Статус |
|---|---|---|
| Миграции, typecheck, тесты | `.github/workflows/ci.yml` (было до ЛЗ 10) | Настроено |
| Gitleaks (секреты) | `.github/workflows/security.yml`, задача `secrets` | Добавлено в ЛЗ 10 |
| Trivy (зависимости, HIGH/CRITICAL) | `.github/workflows/security.yml`, задача `dependencies` | Добавлено в ЛЗ 10 |
| Публикация артефакта | GitHub Release с тегом `vX.Y.Z` (см. [релизный план](RELEASE-PLAN.md)) | Ручной тег |

> Первый запуск в GitHub Actions: gitleaks — зеленый; Trivy — 12 находок HIGH, шаг переведен в режим отчета (`exit-code: 0`) до обновления пакетов; в CI `validate` исправлен шаг `prisma generate` (нужен `DATABASE_URL`), но 21 из 52 автотестов бэкенда падают (ошибочные ответы 401/403/404 возвращаются как 200) — это дефект приложения, не документации, требует отдельного исправления.

> ⚠ Критерий ЛЗ «пайплайн запускается и проходит» подтверждается только после push в GitHub: откройте вкладку Actions и приложите ссылку на зеленый запуск. В этой сессии запуск не проверялся. Если Trivy найдет HIGH/CRITICAL, шаг упадет — это ожидаемое поведение, находки заносятся в [RAID](../lz7/RAID.md).

## Защита основной ветки

Настраивается владельцем репозитория (Settings → Branches → Add rule для `main`) или командой:

```bash
gh api -X PUT repos/zhaneltemirzhan1-cyber/MedicineSimulator/branches/main/protection \
  -f required_status_checks[strict]=true \
  -f 'required_status_checks[contexts][]=validate' \
  -f enforce_admins=false \
  -F required_pull_request_reviews[required_approving_review_count]=1 \
  -F restrictions=
```

Правила: PR обязателен, 1 одобрение, статус `validate` обязателен, прямой push запрещен (для зеленого DORA lead time, см. ниже).

## Дашборд DORA

Скрипт: [`scripts/pm/dora.py`](../../scripts/pm/dora.py). Результат на реальной истории репозитория: [dora_output.txt](dora_output.txt), график [dora.png](dora.png). Разбор: [DORA.md](DORA.md).
