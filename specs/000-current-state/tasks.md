# Открытые задачи и долги

Снято с кода и документов 2026-11-29. Это список расхождений, не план работ и не разрешение их делать. Новая правка поведения идёт через `/speckit-specify`.

## Данные и документы разошлись

- [ ] `docs/catalog-integrity-report.md` (в файле дата 2026-08-31) и `docs/final-audit.md` говорят о 38 товарах и 4 категориях. В `data/products.json` 107 моделей, в `data/categories.json` 7 категорий.
- [ ] `docs/technical-architecture.md` называет хук `useReducedMotion`. Файла нет. В `src/hooks` лежат `useFilters`, `useHashScroll`, `useModal`, `useProductDeepLink`, `useProducts`.
- [ ] README `eslavia-app` пишет «98 models». `scripts/build_data.py` там же ждёт `EXPECTED = 98`. Оба каталога сейчас содержат 104 модели.
- [ ] `docs/legal/CLIENT_DATA_REQUIRED.md` оставлен с пустыми ответами. В коде уже есть Метрика с согласием на cookies (`src/lib/metrika.ts`) и Pages репозитория отдаёт `https://eslavia.ru/`. Остальные пункты анкеты по файлу не закрыты. Реквизиты из анкеты в этот список не копировались.
- [ ] `docs/final-audit.md` пишет, что Lighthouse в той сессии не запускали, и рекомендует самохостинг шрифтов. Шрифты по-прежнему грузятся с `fonts.googleapis.com` в витрине, кабинете и мини-приложении.

## Две копии мини-приложения

- [ ] `public/app/index.html`, `styles.css`, `app.js` совпадают с `eslavia-app` по git-blob. `data/catalog.json` нет: у `h-300k` сайт ссылается на `https://t.me/eslavia_opt/344` (в `data/tg-posts.json` сообщения 344–346), приложение ссылается на канал без номера. Текст «Заказать» из-за этого тоже другой. Остальные 103 id совпали по полям.
- [ ] `Pipeline` пишет `eslavia-app` только при непустом `APP_REPO`. В `tools/admin-api/index.py` значение по умолчанию пустое. `.github/workflows/tg-queue.yml` явно ставит `APP_REPO: ""` и тем самым перекрывает запасное `Paulos99/eslavia-app` в `flush_tg_queue.py`. В истории `eslavia-app` коммиты кабинета есть (HEAD `c96bf32`), но ссылка `h-300k` там без номера поста.
- [ ] `eslavia-app/scripts/build_data.py` и `scripts/sync_to_site.sh` смотрят на локальные каталоги `/workspace/eslavia-site` и `/workspace/eslavia-tg`. Таких путей в git-репозиториях нет. Имя репозитория сайта: `eslavia`.
- [ ] `scripts/build_data.py` в репозитории сайта делает другую работу (краул → JSON, WebP, PDF). Одно имя у двух разных скриптов.

## Каталог

- [ ] Три толстовки без фото остаются в каталоге сайта и в `categories.json` (у категории пустая картинка): `mt-103-st`, `mt-103-kt`, `mt-103-bt`. В мини-приложение они не попадают: `appcat.py` требует три фото. В категориях мини-приложения «Толстовок» нет.

## Кабинет и окружение

- [ ] В исходнике функции по умолчанию `SITE_REPO=Paulos99/eslavia-admin-test`, `TG_DRY_RUN` включён, `APP_REPO` пустой. Чем это перекрыто в Yandex Cloud, из репозитория не видно. README кабинета говорит, что функция называется `eslavia-admin-api`, а выкладка новой версии после правок `tools/admin-api/` делается вручную. Workflow, который публикует функцию, в репозитории нет. Файла `AGENT_TODO.md` нет: коммит `3ff4dcc` удалил его с сообщением, что функция уже перевыложена. README по-прежнему отсылает к этому файлу, если он лежит в корне.
- [ ] `data/yandex-form.json` имеет пустой `embedUrl`. `src/lib/yandexForm.ts` компоненты не вызывают. Рабочая форма опта: `Wholesale` и почтовый запасной путь.

## Проверки

- [ ] В `package.json` нет скрипта тестов, файлов тестов в репозитории нет. Сборка (`npm run build`) есть и должна оставаться рабочей.
