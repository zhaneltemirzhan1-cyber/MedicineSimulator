# MedicineSimulator MedSim

MedSim — веб-платформа клинической симуляции для студентов медицинских вузов. Студент изучает симптомы виртуального пациента, изображения и 3D-модель, слушает голосовые жалобы, выбирает диагноз и получает результат. Преподаватель управляет упражнениями и отслеживает прогресс через административную панель.

## Возможности

- роли студента и администратора;
- клинические упражнения и история попыток;
- 3D-визуализация виртуального пациента;
- изображения и синтез голосовых жалоб;
- статистика прогресса и ошибок;
- управление упражнениями, диагнозами, симптомами и пользователями;
- интерфейс на русском, казахском и английском языках.

## Технологии

- React, TypeScript, Vite и Tailwind CSS;
- Bun и ElysiaJS;
- PostgreSQL, Prisma ORM;
- Docker Compose;
- Three.js, React Three Fiber и Spline;
- GitHub Actions.

## Локальный запуск

```bash
docker compose up -d

cd backend
cp .env.example .env
bun install
bun run prisma:migrate
bun run db:seed
bun run dev

cd ../webapp
bun install
bun run dev
```

Не добавляйте рабочие `.env` и API-ключи в Git. Значения в `.env.example` предназначены только для документирования структуры конфигурации.

## ЛЗ №2

- [Состав сдаваемого артефакта](docs/lz2/SUBMISSION.md)
- [Сравнение моделей поставки](docs/lz2/CASE-COMPARISON.md)
- [ADR-001 Выбор модели поставки](docs/lz2/adr/ADR-001-delivery-model.md)
- [Настройка GitHub Projects](docs/lz2/PROJECT-BOARD.md)
- [Начальный бэклог](docs/lz2/INITIAL-BACKLOG.md)
- [Правила работы команды](docs/lz2/WORKFLOW.md)

## Лабораторные ЛЗ 1–7 (релиз v0.1.0)

Индекс: [docs/README.md](docs/README.md) — [ЛЗ 1](docs/lz1/README.md), [ЛЗ 3](docs/lz3/BUSINESS-CASE.md), [ЛЗ 4](docs/lz4/USER-STORIES.md), [ЛЗ 5](docs/lz5/WBS.md), [ЛЗ 6](docs/lz6/README.md), [ЛЗ 7](docs/lz7/README.md).

## Лабораторные ЛЗ 8–14 (релиз v0.2.0)

[ЛЗ 8](docs/lz8/README.md), [ЛЗ 9](docs/lz9/README.md), [ЛЗ 10](docs/lz10/README.md), [ЛЗ 11](docs/lz11/README.md), [ЛЗ 12](docs/lz12/README.md), [ЛЗ 13](docs/lz13/README.md), [ЛЗ 14](docs/lz14/README.md).

## Документация

Полное описание архитектуры, API, модели данных и развертывания находится в [техническом задании](TECHNICAL_SPECIFICATION.md).

## Живое рабочее пространство

- Репозиторий: `<будет добавлено после публикации>`
- GitHub Projects: `<будет добавлено после создания доски>`

