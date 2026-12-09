<div align="center">

# MedSim — платформа клинической симуляции

### Веб-платформа для тренировки клинического мышления студентов-медиков

**Командный IT-проект · курс «Управление ИТ-проектами» · группа АЖ-47 · 2026**

[![CI](https://github.com/zhaneltemirzhan1-cyber/MedicineSimulator/actions/workflows/ci.yml/badge.svg)](https://github.com/zhaneltemirzhan1-cyber/MedicineSimulator/actions/workflows/ci.yml)
[![Security](https://github.com/zhaneltemirzhan1-cyber/MedicineSimulator/actions/workflows/security.yml/badge.svg)](https://github.com/zhaneltemirzhan1-cyber/MedicineSimulator/actions/workflows/security.yml)
[![Weekly report](https://github.com/zhaneltemirzhan1-cyber/MedicineSimulator/actions/workflows/weekly-report.yml/badge.svg)](https://github.com/zhaneltemirzhan1-cyber/MedicineSimulator/actions/workflows/weekly-report.yml)
![Bun](https://img.shields.io/badge/Bun-1.x-black?logo=bun)
![ElysiaJS](https://img.shields.io/badge/ElysiaJS-1.4-7c3aed)
![React](https://img.shields.io/badge/React-18.3-149eca?logo=react&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16-336791?logo=postgresql&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-Compose-2496ed?logo=docker&logoColor=white)
![Языки](https://img.shields.io/badge/интерфейс-RU%20%7C%20KZ%20%7C%20EN-orange)
![Лабораторные](https://img.shields.io/badge/лабораторные-14%2F14%20подготовлены-brightgreen)
[![Issues](https://img.shields.io/github/issues-closed/zhaneltemirzhan1-cyber/MedicineSimulator?label=issues%20закрыто)](https://github.com/zhaneltemirzhan1-cyber/MedicineSimulator/issues?q=is%3Aissue)

Студент изучает симптомы виртуального пациента, снимки и 3D-модель, слушает голосовые жалобы, выбирает диагноз и сразу получает результат.

[О проекте](#о-проекте) ·
[Лабораторные №1–14](#лабораторные-работы) ·
[Запуск](#запуск) ·
[Архитектура](#архитектура) ·
[Результаты](#результаты) ·
[Мониторинг](#мониторинг-и-проверки) ·
[Команда](#команда)

</div>

---

## О проекте

**MedSim** — платформа клинической симуляции для студентов медицинских вузов. Преподаватель управляет упражнениями, диагнозами и симптомами через админ-панель и следит за прогрессом группы.

| Для кого | Что получает |
|---|---|
| **Студент** | Упражнения с виртуальным пациентом, снимки и 3D-робот, голосовые жалобы, выбор диагноза, история попыток, статистика ошибок |
| **Преподаватель / админ** | CRUD упражнений, симптомов, диагнозов и пользователей, дашборд прогресса |
| **Команда проекта** | Полный пакет проектной документации ЛЗ 1–14 в этом же репозитории |

### Возможности

- роли студента и администратора (JWT);
- клинические упражнения, попытки и история;
- 3D-визуализация пациента (Three.js, React Three Fiber, Spline);
- изображения и синтез голосовых жалоб (ElevenLabs);
- статистика прогресса и типичных ошибок (Recharts);
- интерфейс на русском, казахском и английском языках, светлая и тёмная темы.

### Технологии

| Слой | Технологии |
|---|---|
| Frontend | React 18, TypeScript, Vite 6, Tailwind CSS, Recharts, Three.js |
| Backend | Bun, ElysiaJS 1.4, Swagger |
| Данные | PostgreSQL 16, Prisma 7 |
| Инфраструктура | Docker Compose, GitHub Actions, Uptime Kuma |

---

## Лабораторные работы

Все артефакты лежат в [`docs/`](docs/README.md). Релиз **v0.1.0** — ЛЗ 1–7, релиз **v0.2.0** — ЛЗ 8–14 ([заметки к релизам](docs/releases)).
Статус **⚠** означает, что часть данных должна внести команда (интервью, вакансии, замеры); они не выдуманы и помечены в самих файлах.

| ЛЗ | Тема | Главные артефакты | Статус |
|:-:|---|---|:-:|
| [1](docs/lz1/README.md) | Рынок труда и разбор провального проекта | [Карта компетенций](docs/lz1/COMPETENCY-MAP.md), [разбор кейса](docs/lz1/CASE-ANALYSIS.md), [карточка проекта](docs/lz1/PROJECT-CARD.md) | ⚠ вакансии |
| [2](docs/lz2/SUBMISSION.md) | Модели поставки, доска, процесс | [Сравнение моделей](docs/lz2/CASE-COMPARISON.md), [ADR-001](docs/lz2/adr/ADR-001-delivery-model.md), [доска](docs/lz2/PROJECT-BOARD.md), [бэклог](docs/lz2/INITIAL-BACKLOG.md), [правила работы](docs/lz2/WORKFLOW.md) | ✅ |
| [3](docs/lz3/BUSINESS-CASE.md) | Бизнес-кейс, TCO и ROI, устав | [Бизнес-кейс](docs/lz3/BUSINESS-CASE.md), [устав](docs/lz3/PROJECT-CHARTER.md), [расчёт TCO](docs/lz3/tco_model.py) | ✅ |
| [4](docs/lz4/USER-STORIES.md) | Требования и стейкхолдеры | [18 user stories](docs/lz4/USER-STORIES.md), [story map](docs/lz4/STORY-MAP.md), [НФТ](docs/lz4/NFR.md), [стейкхолдеры](docs/lz4/STAKEHOLDERS-COMMS.md) | ⚠ интервью |
| [5](docs/lz5/WBS.md) | WBS, ёмкость, зависимости, RACI | [WBS](docs/lz5/WBS.md), [ёмкость](docs/lz5/CAPACITY.md), [RACI](docs/lz5/RACI.md), [зависимости](docs/lz5/DEPENDENCIES.md), [план релизов](docs/lz5/RELEASE-PLAN.md) | ✅ |
| [6](docs/lz6/README.md) | Прогноз сроков Монте-Карло | [Прогноз](docs/lz6/README.md), [planning poker](docs/lz6/PLANNING-POKER.md), [слайд клиенту](docs/lz6/CLIENT-SLIDE.md) | ⚠ реальные голоса |
| [7](docs/lz7/README.md) | Риски, угрозы, соответствие | [RAID (20 рисков)](docs/lz7/RAID.md), [STRIDE](docs/lz7/THREAT-MODEL.md), [чек-лист](docs/lz7/COMPLIANCE-CHECKLIST.md) | ✅ |
| [8](docs/lz8/README.md) | SoW, SLA и бюджет | [SoW](docs/lz8/SOW.md), [SLO/SLA](docs/lz8/SLO-SLA.md), [бюджет](docs/lz8/BUDGET.md), [рубежный контроль 1](docs/lz8/MILESTONE-1.md) | ✅ |
| [9](docs/lz9/README.md) | Симуляция двух спринтов | [Процесс и шаблоны](docs/lz9/README.md), [метрики потока](scripts/pm/flow_metrics.py) | ⚠ спринты |
| [10](docs/lz10/README.md) | CI/CD и DORA | [DORA](docs/lz10/DORA.md), [план релизов](docs/lz10/RELEASE-PLAN.md), [workflows](.github/workflows) | ✅ |
| [11](docs/lz11/README.md) | Тестирование, UAT, инцидент | [Стратегия](docs/lz11/TEST-STRATEGY.md), [UAT](docs/lz11/UAT-PROTOCOL.md), [runbook](docs/lz11/RUNBOOK.md), [postmortem](docs/lz11/POSTMORTEM.md) | ⚠ UAT |
| [12](docs/lz12/README.md) | Планирование ИИ-функции | [Карточка](docs/lz12/AI-FEATURE-CARD.md), [ADR-002](docs/lz12/ADR-002-ai-classification.md), [eval-набор](docs/lz12/eval_set.jsonl) | ✅ |
| [13](docs/lz13/README.md) | Собственный ИИ-ассистент PM | [Руководство](docs/lz13/GUIDE.md), [журнал проверки](docs/lz13/VERIFICATION-LOG.md), [скрипт отчёта](scripts/pm/weekly_report.py) | ✅ |
| [14](docs/lz14/README.md) | Портфель и статус-отчёт | [WSJF](docs/lz14/WSJF.md), [дашборд](docs/lz14/DASHBOARD.md), [статус-отчёт](docs/lz14/STATUS-REPORT.md), [срыв срока](docs/lz14/SPONSOR-ROLEPLAY.md), [изменения](docs/lz14/CHANGE-PLAN.md) | ⚠ факты |

Скрипты расчётов лежат в [`scripts/pm`](scripts/pm): Монте-Карло, DORA, метрики потока, WSJF, еженедельный отчёт.

---

## Запуск

Нужны [Bun](https://bun.sh) и Docker.

```bash
git clone https://github.com/zhaneltemirzhan1-cyber/MedicineSimulator.git
cd MedicineSimulator

# 1. База данных
docker compose up -d

# 2. Backend (http://localhost:8080)
cd backend
cp .env.example .env
bun install
bun run prisma:migrate
bun run db:seed
bun run dev

# 3. Frontend (http://localhost:5173) — в новом терминале
cd webapp
bun install
bun run dev
```

Рабочие `.env` и API-ключи в Git не добавляются: `.env.example` только описывает структуру конфигурации.
Полное описание API, модели данных и развёртывания — в [техническом задании](TECHNICAL_SPECIFICATION.md).

---

## Архитектура

```mermaid
flowchart LR
    U[Браузер: студент / админ] --> W[React SPA<br/>Vite :5173]
    W -- /api/* --> B[Backend<br/>Bun + ElysiaJS :8080]
    B -- Prisma --> D[(PostgreSQL 16)]
    B -. синтез речи .-> E[ElevenLabs API]
    W -. 3D-сцена .-> S[Spline CDN]
```

Backend построен модульно: `auth`, `specialties`, `symptoms`, `diagnoses`, `exercises`, `attempts`, `progress`, `admin`, `robot`, `users`, `ai`.
Решения по проекту зафиксированы в ADR: [ADR-001 — модель поставки](docs/lz2/adr/ADR-001-delivery-model.md), [ADR-002 — классификация ИИ](docs/lz12/ADR-002-ai-classification.md).

---

## Результаты

Ключевые числа из артефактов (все с источником и допущениями в файле):

| Показатель | Значение | Где смотреть |
|---|---|---|
| User stories / НФТ | 18 / 14 | [ЛЗ 4](docs/lz4/USER-STORIES.md) |
| Реестр рисков | 20 рисков; топ: нехватка часов (16), клинический контент (15), пароли по умолчанию (15) | [RAID](docs/lz7/RAID.md) |
| TCO и ROI (вариант A) | ROI −21,5 %; окупаемость от ~382 студентов в год | [ЛЗ 3](docs/lz3/BUSINESS-CASE.md) |
| Прогноз сроков (Монте-Карло) | P50 — 26 нед., P85 — 44 нед. (история скудная, прогноз ненадёжен) | [ЛЗ 6](docs/lz6/README.md) |
| Бюджет на 12 месяцев | 6 114,90 USD (допущение) | [ЛЗ 8](docs/lz8/BUDGET.md) |
| Error budget входа | 216 мин за 30 дней | [SLO/SLA](docs/lz8/SLO-SLA.md) |
| Качество ИИ-классификатора (baseline) | 28/30 на eval-наборе (оценка оптимистична) | [ЛЗ 12](docs/lz12/README.md) |
| Частота поставки (DORA, прокси) | 0,62 коммита в неделю | [ЛЗ 10](docs/lz10/DORA.md) |

Известные проблемы мы не прячем: слабые значения по умолчанию (риск R-04) записаны в [RAID](docs/lz7/RAID.md), а 12 находок Trivy уровня HIGH и 21 из 52 падающих автотестов backend описаны в [ЛЗ 10](docs/lz10/README.md).

---

## Мониторинг и проверки

- **CI** — [`ci.yml`](.github/workflows/ci.yml): проверка типов и тесты backend на PostgreSQL-сервисе.
- **Безопасность** — [`security.yml`](.github/workflows/security.yml): gitleaks (секреты) и Trivy (зависимости), в режиме отчёта.
- **Еженедельный отчёт** — [`weekly-report.yml`](.github/workflows/weekly-report.yml).
- **Uptime Kuma в Docker** — [инструкция](docs/monitoring/README.md): `docker compose -f docker-compose.monitoring.yml up -d`, затем `python scripts/monitoring/setup_monitors.py`; быстрая проверка `scripts/monitoring/smoke.sh`.

---

## Команда

| Роль | Участник |
|---|---|
| Автор проекта, менеджер проекта | Теміржан Жанель, группа АЖ-47 |
| Backend / Frontend / QA | ⚠ добавить участников и роли ([RACI](docs/lz5/RACI.md)) |
| Клинический эксперт | ⚠ не назначен |

Процесс работы команды — [WORKFLOW](docs/lz2/WORKFLOW.md); задачи и истории — в [Issues](https://github.com/zhaneltemirzhan1-cyber/MedicineSimulator/issues).
