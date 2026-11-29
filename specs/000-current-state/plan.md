# Implementation Plan: Текущее состояние сайта Эславия

**Branch**: `cursor/speckit-graphify-724f` | **Date**: 2026-11-29 | **Spec**: [spec.md](./spec.md)

**Input**: `specs/000-current-state/spec.md`

Этот план фиксирует, как репозиторий устроен сейчас. Он не предлагает переписать сайт. Открытые расхождения вынесены в [tasks.md](./tasks.md).

## Summary

Сайт `eslavia.ru` это Vite + React 18 + TypeScript. Данные каталога лежат в `data/`. Сборка уходит на GitHub Pages артефактом `dist`. Заявки с Pages уходят на внешний URL, если он задан при сборке, иначе на FormSubmit. Кабинет `public/admin/` ходит в облачную функцию, исходник которой лежит в `tools/admin-api/`. Функция коммитит сайт и копию мини-приложения в `public/app`. Отдельный репозиторий `Paulos99/eslavia-app` обновляется только при непустом `APP_REPO`. В закоммиченном workflow и в значениях по умолчанию функции это поле пустое.

## Technical Context

**Language/Version**: TypeScript 5.6 и React 18 для сайта. Node для `server/` и Vite 5. Python 3 для `tools/admin-api/` и части `scripts/`. Мини-приложение: обычный JavaScript без сборки.

**Primary Dependencies**: `react`, `react-dom`, `react-router-dom`, `lucide-react`, Vite. У функции свой `tools/admin-api/requirements.txt`. В `package.json` скриптов тестов нет, каталога тестов в репозитории нет.

**Storage**: JSON и Markdown в git (`data/`), фото в `public/images/`, прайс `public/prices/optovyy-prays.pdf`. Отдельной базы нет.

**Testing**: Автотестов нет. Проверка сборки: `npm run build` (`tsc --noEmit && vite build`).

**Target Platform**: GitHub Pages, workflow `.github/workflows/pages.yml`, Node 22, артефакт `dist`. Кабинет и очередь Telegram завязаны на Yandex Cloud Function и GitHub Actions. Локальный просмотр: `npm run dev`, статика с API заявок: `npm run server` (`server/index.mjs`, порт `PORT` или 4173).

**Project Type**: Статический сайт с отдельной облачной функцией кабинета и второй статической витриной (мини-приложение).

**Performance Goals**: В коде отдельных числовых целей нет. `docs/final-audit.md` пишет, что Lighthouse в той сессии не запускали.

**Constraints**: Pages публикует только `dist`. Секреты в git не кладём. С функции до `api.telegram.org` код считает канал недоступным и пишет очередь. В мини-приложение попадают только модели с тремя фото.

**Scale/Scope**: 107 моделей в `data/products.json`, 104 в каталоге мини-приложения, 7 категорий, 104 записи в `data/tg-posts.json`, 43 записи журнала.

## Constitution Check

*GATE: для этой ретроспеки ворота описывают текущее соответствие, не работу, которую надо сделать.*

- Каталог отделён от UI: да, `src/data/index.ts` импортирует JSON.
- Секреты не в дереве: `.env` в `.gitignore`. Хеш пароля и токены читаются из окружения функции. В спеку и в новые файлы адреса и пароли не копировались.
- Pages не должен подхватить служебные папки: workflow грузит `dist`. Служебные папки лежат в корне, не в `public/`.
- Два репозитория не смешиваются молча: связь выписана в `spec.md`. Код не утверждает, что `eslavia-app` обновляется при каждом сохранении.
- Общие правила из `grokbot-handover` перенесены в `.specify/memory/constitution.md` без новых пунктов.

## Project Structure

### Documentation (this feature)

```text
specs/000-current-state/
├── spec.md
├── plan.md
└── tasks.md
```

Отдельных `research.md`, `data-model.md` и `contracts/` нет: эта папка описывает уже написанный код, а не новую фичу.

### Source Code (repository root)

```text
src/                 React-витрина
  components/        секции главной, карточка, модалка, опт, privacy
  data/              типы и реэкспорт JSON
  hooks/             фильтры, модалка, якоря, глубокая ссылка ?product=
  lib/               цена, заявка, метрика, картинки
  styles/            tokens.css, globals.css
data/                products, categories, компания, контакты, очередь, журнал
public/admin/        кабинет (HTML, CSS, JS, config.js)
public/app/          копия мини-приложения, которая попадает на eslavia.ru/app/
server/              локальный сервер dist и POST /api/wholesale-lead
tools/admin-api/     облачная функция кабинета
scripts/             разовые скрипты данных и фото. build_data.py здесь не сборщик мини-приложения
.github/workflows/   pages.yml, tg-queue.yml
```

## Как идёт сохранение модели

По `tools/admin-api/core/pipeline.py` сохранение и удаление делают одно и то же по составу файлов сайта:

1. Читают `data/products.json`, `data/categories.json`, `data/tg-posts.json` из репозитория `SITE_REPO`.
2. Обновляют фото под `public/images/`, миниатюры прайса, PDF `public/prices/optovyy-prays.pdf`.
3. Собирают `public/app/data/catalog.json` через `appcat.build`. Модель без трёх фото в этот JSON не входит. Рядом кладутся файлы картинок мини-приложения `public/app/img/<id>/`.
4. Дописывают `data/admin-log.json`.
5. Делают один коммит в репозиторий сайта.
6. Если `APP_REPO` не пустой, второй коммит в репозиторий приложения: `data/catalog.json` и картинки. Ошибка этого шага попадает в предупреждения, коммит сайта при этом уже сделан.
7. Telegram: правка или новый пост. Неудача дописывает `data/tg-queue.json`. Workflow на push этого файла (и по расписанию раз в 30 минут) запускает `flush_tg_queue.py`. В workflow `APP_REPO` задан пустой строкой, `SITE_REPO` берётся как `github.repository`.

Локальный `scripts/build_data.py` сайта к этому контуру не подключён: он читает `data/raw/crawl-dump.json` и заново собирает JSON, WebP и PDF. Каталог `data/raw/` в `.gitignore`.

## Деплой

`pages.yml` на push в `main`: `npm ci`, `npm run build`, upload `dist`, deploy Pages. `base` в Vite равен `/`.

Мини-приложение на `eslavia.ru/app/` это файлы из `public/app/`, Vite копирует `public/` в `dist` как есть. Отдельный хост `https://paulos99.github.io/eslavia-app/` отдаёт корень репозитория `eslavia-app` (Pages legacy, ветка `main`).

## Constitution Check (после описания)

Новых библиотек и новых путей выкладки этот план не добавляет. Поведение сайта файлами спеки не меняется.
