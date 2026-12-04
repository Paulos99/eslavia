# Эславия, сайт eslavia.ru

Этот репозиторий: витрина и кабинет каталога. Мини-приложение Telegram лежит ещё и в `Paulos99/eslavia-app`. Как они связаны, написано в `specs/000-current-state/spec.md`. Логику сайта без отдельной спеки не меняем.

## Перед задачей

1. Прочитай `graphify-out/GRAPH_REPORT.md`.
2. Прочитай спеки в `specs/`. Сейчас это `specs/000-current-state/`: `spec.md`, `plan.md`, `tasks.md`.
3. Принципы: `.specify/memory/constitution.md`.
4. Узкий вопрос по коду задавай графу, как в `.cursor/rules/graphify.mdc`: `graphify query`, `graphify path`, `graphify explain`. К файлам переходи после этого.

## Новая работа

Только по цепочке Spec Kit, по одному шагу:

`/speckit-specify` → `/speckit-plan` → `/speckit-tasks` → `/speckit-implement`

Пока нет спеки, плана и задач, поведение сайта, кабинета и мини-приложения не меняем.

## После крупных правок кода

Пересобери граф из корня:

```bash
graphify update .
```

Команда обновляет код по AST и ключ модели не требует. Полный проход только по коду, без документов и картинок:

```bash
graphify extract . --code-only
```

Исключения лежат в `.graphifyignore`: `node_modules`, `dist`, картинки, секреты, папки Spec Kit.

## Что не коммитить и не публиковать

Секреты, `.env`, токены и пароли в git не кладём. Служебные папки (`.specify/`, `specs/`, `graphify-out/`, `.cursor/`) не переносим в `public/`. Pages забирает только `dist` из `.github/workflows/pages.yml`.
