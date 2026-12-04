# Feature Specification: Текущее состояние сайта Эславия

**Feature Branch**: `cursor/speckit-graphify-724f`

**Created**: 2026-11-29

**Status**: Baseline. Это описание того, что уже есть в коде на дату выше. Это не задание на разработку и не обещание новых функций.

**Input**: Ретроспека репозитория `Paulos99/eslavia` по коду и данным. Соседний репозиторий `Paulos99/eslavia-app` сверен по файлам `main` на ту же дату.

## User Scenarios & Testing

### User Story 1 - Каталог на сайте (Priority: P1)

Посетитель открывает главную. Видит шапку, первый экран, факты, категории, каталог с поиском, категорией и размером, затем блоки «о нас», опт, размерная сетка, FAQ и контакты. Карточка открывает модалку. В карточке и модалке показана розничная цена. Маршрут `/privacy` отдаёт текст из `data/privacy.md`.

**Why this priority**: Это основная витрина, её собирает `src/App.tsx` и `src/main.tsx`.

**Independent Test**: Сборка `npm run build` и открытие `/` и `/privacy`. В данных 107 моделей (`data/products.json`) и 7 категорий (`data/categories.json`).

**Acceptance Scenarios**:

1. **Given** собранный сайт, **When** открыт `/`, **Then** на странице секции из `HomePage` и каталог из `data/products.json`.
2. **Given** ссылка `/?product=<id>`, **When** id есть в каталоге, **Then** `useProductDeepLink` открывает эту модель. Так помечено в комментарии хука: ссылки из оптового PDF.
3. **Given** у модели нет фото, **When** она всё равно есть в `products.json`, **Then** фильтр каталога её не выкидывает (`useFilters` смотрит категорию, размер и строку поиска). Первый экран и блок «о нас» берут только модели с фото (`App.tsx`).

---

### User Story 2 - Заявка оптовика (Priority: P1)

Посетитель оставляет имя, контакт и согласие. После успеха видит ссылку на `/prices/optovyy-prays.pdf`. Без согласия и без нормального контакта форма не уходит.

**Why this priority**: Это единственный путь к оптовому прайсу в интерфейсе.

**Independent Test**: `src/components/Wholesale.tsx`, `src/lib/submitLead.ts`, `server/lead.mjs`.

**Acceptance Scenarios**:

1. **Given** задан `VITE_LEAD_API_URL` или доступен `/api/wholesale-lead`, **When** заявка валидна, **Then** клиент шлёт JSON туда.
2. **Given** этот запрос не удался (на GitHub Pages своего API нет), **When** в `data/lead-mail.json` или в `VITE_LEAD_EMAIL` есть адрес, **Then** браузер шлёт заявку на `formsubmit.co`. Адрес в эту спеку не копируем.
3. **Given** `LEAD_ADAPTER=mock`, **When** заявку принимает `server/lead.mjs`, **Then** ответ успешный и письмо не уходит.
4. **Given** контакт пустой, не похож на почту, Telegram или телефон, либо нет согласия, **Then** заявка не принимается.

---

### User Story 3 - Кабинет и канал (Priority: P2)

Кабинет открывается как статические файлы `public/admin/`. Страница закрыта от индекса (`noindex`). Запросы идут на URL из `public/admin/config.js`. Исходник функции: `tools/admin-api/`. Сохранение, удаление и импорт таблицы пишут коммит в репозиторий сайта: товары, категории, фото, PDF прайса, `public/app` и журнал.

**Why this priority**: Каталог на сайте и в мини-приложении обновляется отсюда, не руками в JSON.

**Independent Test**: маршруты в `tools/admin-api/index.py` и шаги `Pipeline` в `tools/admin-api/core/pipeline.py`. Живые переменные окружения функции в git не лежат, поэтому эта спека описывает код и значения по умолчанию, не боевой конфиг Yandex Cloud.

**Acceptance Scenarios**:

1. **Given** пароль прошёл проверку, **When** клиент вызывает `/save`, `/delete`, `/import-apply`, **Then** функция собирает один коммит в репозиторий сайта.
2. **Given** Telegram с функции недоступен, **When** пост надо создать или поменять, **Then** задача попадает в `data/tg-queue.json`. Workflow `.github/workflows/tg-queue.yml` вызывает `flush_tg_queue.py`.
3. **Given** в коде функции не задан `APP_REPO`, **Then** значение по умолчанию пустое, и отдельный репозиторий мини-приложения функция не коммитит. Копия `public/app` в репозитории сайта обновляется всё равно.

---

### User Story 4 - Мини-приложение (Priority: P2)

Статическое приложение без сборки: `public/app/index.html`, `styles.css`, `app.js`, `data/catalog.json`. Те же `index.html`, `styles.css` и `app.js` в `Paulos99/eslavia-app` на `main` имеют те же git-blob (`fbc78935`, `a649d513`, `b5139113`). Глубокая ссылка: `startapp=<id>` или `startapp=cat-<index>` (комментарий в `public/app/app.js` и README того репозитория).

**Why this priority**: Это вторая витрина тех же моделей, с другим отбором.

**Independent Test**: сравнить `public/app/data/catalog.json` и `eslavia-app/data/catalog.json`.

**Acceptance Scenarios**:

1. **Given** сборщик `tools/admin-api/core/appcat.py`, **When** у модели меньше трёх фото, **Then** в `catalog.json` её нет.
2. **Given** текущие данные, **Then** в мини-приложении 104 модели. Трёх толстовок без фото там нет. Категория «Толстовки» в `categories.json` есть (count 3, картинка пустая), в категориях мини-приложения её нет.

---

### Edge Cases

- Три модели без фото: `mt-103-st` (МТ-103-СТ), `mt-103-kt` (МТ-103-КТ), `mt-103-bt` (МТ-103-БТ), категория «Толстовки». У всех 107 моделей заполнены розница, опт и размеры. Пустых описаний эта спека отдельно не считала.
- `formatPrice` для пустой цены пишет «Цена по запросу». Сейчас таких цен в `products.json` нет.
- `data/yandex-form.json`: `embedUrl` пустой. Хелпер `src/lib/yandexForm.ts` ни один компонент не импортирует. Форма на сайте это блок `Wholesale`, не iframe Яндекс Форм.
- В `data/tg-queue.json` сейчас пустой список `items`. В `data/tg-posts.json` 104 поста, `blankPosts` нет, канал `eslavia_opt`.
- У модели `h-300k` в `tg-posts.json` сообщения 344, 345, 346. В `public/app/data/catalog.json` ссылка на пост `https://t.me/eslavia_opt/344`. В `eslavia-app/data/catalog.json` у той же модели ссылка на канал без номера сообщения, и из-за этого отличается текст «Заказать». Остальные 103 модели по полям совпали. Наборы id совпадают.
- Workflow `tg-queue.yml` задаёт `APP_REPO: ""`. Из-за этого прогон из GitHub Actions не пушит в `eslavia-app`, хотя у `flush_tg_queue.py` запасное значение `Paulos99/eslavia-app`.
- В истории `eslavia-app` есть коммиты «Админка: модель …». Тот же текст пишет `Pipeline`, когда `APP_REPO` не пустой. HEAD приложения `c96bf32` («Админка: модель Х-300К изменена») всё ещё без номера сообщения у `h-300k`. Часть сохранений кабинета в тот репозиторий доходила, эта ссылка туда не попала.
- В `tools/admin-api/index.py` по умолчанию `SITE_REPO` равен `Paulos99/eslavia-admin-test`, `APP_REPO` пустой, `TG_DRY_RUN` включён (`"1"`). Боевые значения в репозитории не записаны.
- CORS у `server/index.mjs` по умолчанию `https://paulos99.github.io`. Этот сервер workflow Pages не запускает: в выкладку уходит статический `dist`.
- Документы `docs/catalog-integrity-report.md` (дата в файле 2026-08-31) и `docs/final-audit.md` пишут про 38 товаров и 4 категории. Сейчас в данных 107 товаров и 7 категорий. `docs/technical-architecture.md` упоминает хук `useReducedMotion`. Такого файла в `src/hooks` нет. Есть `useFilters`, `useHashScroll`, `useModal`, `useProductDeepLink`, `useProducts`.

## Requirements

### Functional Requirements

- **FR-001**: Сайт показывает каталог из `data/products.json` и категории из `data/categories.json`. Сейчас 107 моделей и 7 категорий: Платья 46, Сарафаны 9, Пижамы для дома 28, Сорочки 7, Халаты 10, Туники 4, Толстовки 3.
- **FR-002**: Маршруты React: `/` и `/privacy`. После сборки `dist/index.html` копируется в `dist/404.html` (`vite.config.ts`), чтобы GitHub Pages открывал клиентские пути.
- **FR-003**: Карточка показывает `priceRetail`. Опт в карточке не показан.
- **FR-004**: Заявка требует имя, контакт (телефон, Telegram или почта) и согласие. Успех открывает PDF прайса.
- **FR-005**: Метрика Яндекса (`src/lib/metrika.ts`, id `113120560`) грузится только после согласия на cookies.
- **FR-006**: Кабинет умеет `/health`, `/login`, `/products`, `/save`, `/delete`, `/export`, `/pdf`, `/import-preview`, `/import-apply`, `/blank-done`, `/tg-retry`, `/log`, `/status`.
- **FR-007**: Журнал кабинета пишется в `data/admin-log.json` тем же коммитом. В README кабинета сказано: последние 1000 записей. Сейчас в файле 43 записи.
- **FR-008**: Мини-приложение на сайте и в `eslavia-app` собирается в одну структуру каталога (`appcat.py` прямо ссылается на `eslavia-app/scripts/build_data.py`). В каталог попадают только модели с тремя фото. Цена в мини-приложении оптовая.
- **FR-009**: Заказ из мини-приложения и из подписи канала ведёт на Telegram-пользователя `baristCoachN` (`tools/admin-api/core/catalog.py`). Канал: `eslavia_opt`.
- **FR-010**: Деплой сайта: push в `main` запускает `.github/workflows/pages.yml`, артефакт `dist`. Переменные сборки `VITE_LEAD_API_URL` и `VITE_LEAD_EMAIL` берутся из секретов GitHub. Их значения в репозитории нет.

### Key Entities

- **Product**: id, артикул, имя, категория, дополнительные категории, розница, опт, размеры, цвета, материал, описание, фото. Тип в `src/data/types.ts`.
- **Category**: id, имя, count, картинка. Файл `data/categories.json`.
- **Mini-app item**: урезанная модель для `catalog.json`: до трёх фото, оптовая цена, ссылка на пост и на заказ.
- **Tg post map**: `data/tg-posts.json`, id модели на id сообщений альбома.
- **Tg queue**: `data/tg-queue.json`, то, что функция не смогла отправить в Telegram.
- **Admin log**: `data/admin-log.json`.

## Связь двух репозиториев

| | `Paulos99/eslavia` (этот) | `Paulos99/eslavia-app` |
|---|---|---|
| Что это | Сайт eslavia.ru: Vite, React, кабинет, данные каталога, копия мини-приложения в `public/app/` | Статическое Telegram Mini App без сборки. Pages: ветка `main`, корень репозитория, `https://paulos99.github.io/eslavia-app/` |
| Кто источник товаров | `data/products.json`, `data/categories.json`, `data/tg-posts.json` | Своего списка товаров нет. `scripts/build_data.py` читает чужие локальные пути `/workspace/eslavia-site` и `/workspace/eslavia-tg` |
| Как обновляется мини-приложение | `Pipeline` всегда пишет `public/app` в этот репозиторий | Отдельный коммит только если в окружении задан `APP_REPO`. В коде функции и в `tg-queue.yml` он пустой |
| Совпадение файлов на 2026-11-29 | `public/app/index.html`, `styles.css`, `app.js` | Те же три blob. `data/catalog.json` отличается одной моделью `h-300k` (номер поста) |
| Скрипт с тем же именем | `scripts/build_data.py` здесь нормализует выгрузку краула в JSON, WebP и PDF. Это другой файл | `scripts/build_data.py` собирает `catalog.json` и лёгкие WebP. Внутри `EXPECTED = 98` |
| Обратная копия | `scripts/sync_to_site.sh` в приложении по умолчанию копирует файлы в `/workspace/eslavia-site/public/app`, не в этот git-репозиторий по имени | README приложения говорит: после сборки запустить этот скрипт и закоммитить `public/app` в репозитории сайта |

Имени `eslavia-site` в GitHub у этого проекта нет. Так называются локальные пути в скриптах приложения. Репозиторий сайта называется `eslavia`.

Pages сайта (`build_type: workflow`) публикует артефакт сборки, не корень ветки. Новые папки в корне в eslavia.ru не попадают, пока их нет в `public/` и сборка не копирует их в `dist`. Pages приложения публикует весь `main`. Новые служебные папки там станут отдельными URL, но `index.html` приложения не подменяют: в корне уже лежит `.nojekyll`.

## Success Criteria

- **SC-001**: `data/products.json` содержит 107 объектов, `public/app/data/catalog.json` содержит 104 позиции. Разница равна трём моделям без трёх фото.
- **SC-002**: `npm run build` (`tsc --noEmit` и `vite build`) проходит на этом дереве без правок логики.
- **SC-003**: Blob `public/app/app.js`, `styles.css`, `index.html` совпадают с `eslavia-app` на `main`.
- **SC-004**: В репозитории нет закоммиченного `.env`. Пароль кабинета в исходниках не записан: проверка идёт через `ADMIN_PASSWORD_HASH` в окружении функции.

## Assumptions

- Боевые `SITE_REPO`, `APP_REPO`, `TG_DRY_RUN` и секрет `VITE_LEAD_API_URL` в git не видны. Спека не утверждает, что облако их переопределяет.
- Анкета `docs/legal/CLIENT_DATA_REQUIRED.md` оставлена с пустыми ответами. Код при этом уже содержит Метрику с согласием на cookies и собирается под домен, который отдаёт Pages (`https://eslavia.ru/` в настройках репозитория). Персональные реквизиты из той анкеты сюда не копировались.
- Число 98 в README `eslavia-app` и в `EXPECTED` его `build_data.py` относится к старому ожиданию скрипта, не к текущим 104 позициям каталога.
