# Graph Report - tmp-eslavia-impl  (2026-12-20)

## Corpus Check
- 141 files · ~95,277 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 4 file(s) not represented in the graph (top: (none) 4)

## Summary
- 1097 nodes · 1996 edges · 81 communities (61 shown, 20 thin omitted)
- Extraction: 97% EXTRACTED · 3% INFERRED · 0% AMBIGUOUS · INFERRED: 54 edges (avg confidence: 0.88)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `43c8fa3e`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- re
- Pipeline
- crawl.mjs
- MASTER_PROMPT_Таисия_Cursor.md
- FakeTg
- steps
- pages.yml
- Telegram
- package.json
- fix_hero_white_halos.py
- thumbs.ts
- index.ts
- export_catalog.py
- xlsx.py
- pathlib
- json
- Repo
- sdd-board.mjs
- compilerOptions
- App.tsx
- metrika.ts
- prepare_ai_photoshoot.py
- Техническая архитектура
- ImageLightbox
- Requirements
- publicUrl
- Визуальный код AI-фотосессии «Таисия»
- apply_studio_photos.py
- openspec-explore/SKILL.md
- main.tsx
- Дизайн-система — Таисия
- Отчёт: что проверено и чего не хватает
- UX-спецификация — Таисия
- 48. ПОРЯДОК ВЫПОЛНЕНИЯ
- rules
- compilerOptions
- Answers to common questions
- Финальный аудит
- Аудит контента taisiy.ru
- Что передать в Роскомнадзор
- 28. АНИМАЦИИ
- 49. КРИТЕРИЙ ГОТОВНОСТИ
- AGENT 10 — FINAL REVIEWER
- sys
- Отчёт о целостности каталога
- Что нужно заполнить
- DRAFT — LEGAL REVIEW REQUIRED
- Responsive QA
- AGENTS.md — ЭСЛАВИЯ (`Paulos99/eslavia`)
- 31. RESPONSIVE
- 9. HERO
- Кабинет администратора
- Карточка оператора в реестре РКН
- 1. ЦЕЛЬ ПРОЕКТА
- vite-env.d.ts
- where-things-stand.md
- privacy.md
- privacy-policy.md
- YANDEX_FORM_SETUP.md
- 39. ОРКЕСТРАЦИЯ СУБАГЕНТОВ
- MASTER PROMPT — РАЗРАБОТКА САЙТА-КАТАЛОГА «ТАИСИЯ»
- Delta for telegram-nav
- Затронутые модули (Graphify)
- pil
- TgError
- io
- Wholesale.tsx
- dedupe_images.py
- test_nav_mtproto.py
- retry_images.py
- Задачи: навигация в канале только при обновлениях и автоудаление через MTProto
- Навигация в канале @eslavia_opt: публикация только при обновлениях и автоудаление через MTProto

## God Nodes (most connected - your core abstractions)
1. `Pipeline` - 40 edges
2. `handler()` - 29 edges
3. `Telegram` - 27 edges
4. `publicUrl()` - 19 edges
5. `Repo` - 18 edges
6. `HomePage()` - 18 edges
7. `compilerOptions` - 18 edges
8. `react` - 18 edges
9. `diff()` - 17 edges
10. `FakeTg` - 15 edges

## Surprising Connections (you probably didn't know these)
- `Scenario: Обновление списка разделов и счётчиков моделей` --references--> `build_text()`  [INFERRED]
  openspec/specs/telegram-nav/spec.md → tools/admin-api/core/nav.py
- `3. Двухступенчатое удаление старого поста навигации (Bot API → MTProto)` --references--> `TgError`  [INFERRED]
  openspec/changes/tg-nav-mtproto-cleanup/design.md → tools/admin-api/core/tg.py
- `1. Отключение 44-часовой ротации и удаление отметки о закрепе` --references--> `update()`  [INFERRED]
  openspec/changes/tg-nav-mtproto-cleanup/tasks.md → tools/admin-api/core/nav.py
- `2. MTProto-удаление старого поста навигации (Telethon fallback)` --references--> `update()`  [INFERRED]
  openspec/changes/tg-nav-mtproto-cleanup/tasks.md → tools/admin-api/core/nav.py
- `2. MTProto-удаление старого поста навигации (Telethon fallback)` --references--> `Pipeline`  [INFERRED]
  openspec/changes/tg-nav-mtproto-cleanup/tasks.md → tools/admin-api/core/pipeline.py

## Import Cycles
- None detected.

## Communities (81 total, 20 thin omitted)

### Community 0 - "re"
Cohesion: 0.09
Nodes (32): cache_to_original(), crawl_category(), decode_html(), encode_url(), extract_h1_content(), extract_material(), extract_pagination_pages(), extract_product_links() (+24 more)

### Community 1 - "Pipeline"
Cohesion: 0.05
Nodes (41): build(), dumps(), post_url(), Throttle, cap_first(), category_order(), display_name(), fmt_price() (+33 more)

### Community 2 - "crawl.mjs"
Cohesion: 0.06
Nodes (44): cacheToOriginal(), CATEGORY_URLS, crawlCategory(), decodeHtml(), __dirname, extractCategoryNav(), extractMaterial(), extractPaginationPages() (+36 more)

### Community 3 - "MASTER_PROMPT_Таисия_Cursor.md"
Cohesion: 0.04
Nodes (53): 0. ГЛАВНОЕ ПРАВИЛО ПРОЕКТА, 10. ВИЗУАЛЬНАЯ КОНЦЕПЦИЯ, 11. ЦВЕТОВАЯ СИСТЕМА, 12. ТИПОГРАФИКА, 13. СЕТКА, 14. КАТЕГОРИИ, 15. КАТАЛОГ, 16. PRODUCT CARD (+45 more)

### Community 4 - "FakeTg"
Cohesion: 0.19
Nodes (3): update(), FakeTg, TestNavMtproto

### Community 5 - "steps"
Cohesion: 0.04
Nodes (46): concurrency, cancel-in-progress, group, APP_REPO, COMMIT_SUFFIX, FORCE_NAV, GH_TOKEN, GITHUB_TOKEN (+38 more)

### Community 6 - "pages.yml"
Cohesion: 0.06
Nodes (34): runs-on, steps, concurrency, cancel-in-progress, group, environment, needs, runs-on (+26 more)

### Community 7 - "Telegram"
Cohesion: 0.17
Nodes (3): build_caption(), category_tag(), Telegram

### Community 8 - "package.json"
Cohesion: 0.08
Nodes (30): dependencies, caniuse-lite@^1.0.30001810, lucide-react@^0.468.0, node-releases@^2.0.54, react@^18.3.1, react-dom@^18.3.1, react-router-dom@^6.28.0, devDependencies (+22 more)

### Community 9 - "fix_hero_white_halos.py"
Cohesion: 0.13
Nodes (13): careful_whiten(), corner_bg(), main(), make_card(), person_alpha(), process_sku(), corner_bg(), main() (+5 more)

### Community 10 - "thumbs.ts"
Cohesion: 0.19
Nodes (15): CategoryNav(), plural(), fullWarmed, GRID_SIZES, gridImage(), IdleWindow, prefetchGridImages(), schedule() (+7 more)

### Community 11 - "index.ts"
Cohesion: 0.11
Nodes (12): Contacts(), company, delivery, privacyText, products, yandexForm, Category, Company (+4 more)

### Community 12 - "export_catalog.py"
Cohesion: 0.17
Nodes (18): CAT_ORDER_INDEX(), clean_article(), download_product_images(), encode_url(), fetch_bytes(), is_placeholder(), main(), make_pdf() (+10 more)

### Community 13 - "xlsx.py"
Cohesion: 0.15
Nodes (16): _cmp_text(), diff(), err(), resolve_category(), export(), _lis(), _money(), normalize_sizes() (+8 more)

### Community 15 - "json"
Cohesion: 0.20
Nodes (6): main(), png_to_webp(), main(), make(), thumb_rel(), main()

### Community 16 - "Repo"
Cohesion: 0.23
Nodes (4): GitHubError, Repo, blob(), one()

### Community 17 - "sdd-board.mjs"
Cohesion: 0.13
Nodes (20): base, card(), changes, counts, esc(), fmt(), inline(), LABEL (+12 more)

### Community 18 - "compilerOptions"
Cohesion: 0.10
Nodes (20): compilerOptions, allowImportingTsExtensions, baseUrl, isolatedModules, jsx, lib, module, moduleResolution (+12 more)

### Community 19 - "App.tsx"
Cohesion: 0.17
Nodes (9): FactsBar(), items, items, SeoFaq(), categories, useFilters(), useHashScroll(), useModal() (+1 more)

### Community 20 - "metrika.ts"
Cohesion: 0.20
Nodes (16): CookieConsent(), accept(), decline(), YandexMetrikaRouteHits(), clearMetrikaData(), Consent, CONSENT_KEY, getConsent() (+8 more)

### Community 21 - "prepare_ai_photoshoot.py"
Cohesion: 0.32
Nodes (9): build_prompt(), download_reals(), encode_url(), fetch_bytes(), fetch_page_images(), main(), pick_model(), product_garment_hint() (+1 more)

### Community 22 - "Техническая архитектура"
Cohesion: 0.17
Nodes (12): SEO, Доступность, Изображения, Принцип, Состояние, Стек, Техническая архитектура, Форма опта (+4 more)

### Community 23 - "ImageLightbox"
Cohesion: 0.14
Nodes (11): react, Catalog(), firstPageCovers(), ImageLightbox(), Props, compactSizes(), ProductCard(), warm() (+3 more)

### Community 24 - "Requirements"
Cohesion: 0.14
Nodes (13): Purpose, Requirement: Очистка предыдущего поста навигации через Bot API, Requirement: Перевыкладка навигации при структурных изменениях, Requirement: Построение текста навигации из каталога, Requirement: Редактирование навигации на месте при неструктурных правках, Requirement: Ротация поста навигации каждые 44 часа, Requirements, Scenario: Добавлена или удалена модель в очереди (+5 more)

### Community 25 - "publicUrl"
Cohesion: 0.39
Nodes (6): About(), Hero(), HERO_IMAGES, heroImage(), Product, publicUrl()

### Community 26 - "Визуальный код AI-фотосессии «Таисия»"
Cohesion: 0.15
Nodes (12): Workflow на SKU, Визуальный код AI-кадра (editorial, Gorde-inspired), Визуальный код AI-фотосессии «Таисия», Главное правило, Камера, Модель, Промпт-шаблон (пижамы, эталон), Свет (+4 more)

### Community 27 - "apply_studio_photos.py"
Cohesion: 0.27
Nodes (7): find_studio_png(), main(), png_to_webp(), real_paths(), card_path(), main(), make_card()

### Community 28 - "openspec-explore/SKILL.md"
Cohesion: 0.17
Nodes (11): Check for context, Ending Discovery, Guardrails, Handling Different Entry Points, OpenSpec Awareness, Planning a Change, The Stance, What You Don't Have To Do (+3 more)

### Community 29 - "main.tsx"
Cohesion: 0.29
Nodes (8): react-router-dom, HomePage(), Footer(), Header(), links, PrivacyPage(), privacyParagraphs(), contacts

### Community 30 - "Дизайн-система — Таисия"
Cohesion: 0.20
Nodes (9): Motion, Дизайн-система — Таисия, Карточка товара, Кнопки, Радиусы и тени, Сетка, Типографика, Формы (+1 more)

### Community 31 - "Отчёт: что проверено и чего не хватает"
Cohesion: 0.20
Nodes (9): Где лежат черновики, Ещё нужно, Отчёт: что проверено и чего не хватает, Результаты проверок, Уже не нужно, Чего не хватает на сайте, Что вам нужно сделать, Что спросить у юриста (+1 more)

### Community 32 - "UX-спецификация — Таисия"
Cohesion: 0.20
Nodes (9): UX-спецификация — Таисия, Информационная архитектура, Каталог, Мобильный, Навигация, Опт, Розница, Сценарии (+1 more)

### Community 33 - "48. ПОРЯДОК ВЫПОЛНЕНИЯ"
Cohesion: 0.20
Nodes (10): 48. ПОРЯДОК ВЫПОЛНЕНИЯ, PHASE 1 — DISCOVERY, PHASE 2 — DATA, PHASE 3 — UX, PHASE 4 — DESIGN, PHASE 5 — ARCHITECTURE, PHASE 6 — IMPLEMENTATION, PHASE 7 — PARALLEL QA (+2 more)

### Community 34 - "rules"
Cohesion: 0.29
Nodes (6): context, rules, design, proposal, tasks, schema

### Community 35 - "compilerOptions"
Cohesion: 0.22
Nodes (8): compilerOptions, allowSyntheticDefaultImports, composite, module, moduleResolution, skipLibCheck, strict, include

### Community 36 - "Answers to common questions"
Cohesion: 0.25
Nodes (7): Answers to common questions, Checking things, Set up checks and actions, Setting things up, Something is wrong, Stores, Where things live

### Community 37 - "Финальный аудит"
Cohesion: 0.25
Nodes (7): Lighthouse, Tech, UI, UX, Как запустить, Контент, Финальный аудит

### Community 38 - "Аудит контента taisiy.ru"
Cohesion: 0.29
Nodes (6): Аудит контента taisiy.ru, Замечания по данным, Информационные страницы, Категории в навигации, Не переносить (старая платформа), Что продаёт компания

### Community 39 - "Что передать в Роскомнадзор"
Cohesion: 0.33
Nodes (5): Как подать, После подачи, Сейчас в реестре (цель №1), Что изменить (по полям формы), Что передать в Роскомнадзор

### Community 40 - "28. АНИМАЦИИ"
Cohesion: 0.33
Nodes (6): 28. АНИМАЦИИ, Modal, Navigation, Page load, Product hover, Scroll reveal

### Community 41 - "49. КРИТЕРИЙ ГОТОВНОСТИ"
Cohesion: 0.33
Nodes (6): 49. КРИТЕРИЙ ГОТОВНОСТИ, CONTENT, PERFORMANCE, TECH, UI, UX

### Community 42 - "AGENT 10 — FINAL REVIEWER"
Cohesion: 0.33
Nodes (6): AGENT 10 — FINAL REVIEWER, Code, Mobile, UI, UX, Контент

### Community 44 - "Отчёт о целостности каталога"
Cohesion: 0.40
Nodes (4): Замечания, Отчёт о целостности каталога, Пустые категории источника (не показываем в UI), Сверка OLD vs NEW

### Community 45 - "Что нужно заполнить"
Cohesion: 0.40
Nodes (4): Обязательно, По желанию, Уже известно, Что нужно заполнить

### Community 46 - "DRAFT — LEGAL REVIEW REQUIRED"
Cohesion: 0.40
Nodes (4): DRAFT — LEGAL REVIEW REQUIRED, Текст для галочки, Что должно быть в форме, Что согласие не покрывает

### Community 47 - "Responsive QA"
Cohesion: 0.40
Nodes (4): Responsive QA, Брейкпоинты (CSS), Проверено в вёрстке, Смоук

### Community 48 - "AGENTS.md — ЭСЛАВИЯ (`Paulos99/eslavia`)"
Cohesion: 0.50
Nodes (3): AGENTS.md — ЭСЛАВИЯ (`Paulos99/eslavia`), SDD-порядок (OpenSpec + Graphify + доска), Правила проекта

### Community 49 - "31. RESPONSIVE"
Cohesion: 0.50
Nodes (4): 31. RESPONSIVE, Desktop, Mobile, Tablet

### Community 50 - "9. HERO"
Cohesion: 0.50
Nodes (4): 9. HERO, Для кого, Что делать дальше, Что продаёт компания

### Community 51 - "Кабинет администратора"
Cohesion: 0.50
Nodes (3): Журнал изменений, Кабинет администратора, Пустые посты и их повторное использование

### Community 53 - "1. ЦЕЛЬ ПРОЕКТА"
Cohesion: 0.67
Nodes (3): 1. ЦЕЛЬ ПРОЕКТА, Для оптового покупателя, Для розничного покупателя

### Community 68 - "Delta for telegram-nav"
Cohesion: 0.12
Nodes (15): ADDED Requirements, Delta for telegram-nav, MODIFIED Requirements, REMOVED Requirements, Requirement: Автоудаление служебного сообщения о закрепе, Requirement: Очистка предыдущего поста навигации через Bot API, Requirement: Перевыкладка навигации при структурных изменениях, Requirement: Ротация поста навигации каждые 44 часа (+7 more)

### Community 69 - "Затронутые модули (Graphify)"
Cohesion: 0.14
Nodes (13): 1. Отключение 44-часовой ротации, 2. Автоудаление служебного сообщения о закрепе, 3. Двухступенчатое удаление старого поста навигации (Bot API → MTProto), 4. MTProto-клиент и секреты, `.github/workflows/tg-queue.yml`, `tools/admin-api/core/nav.py`, `tools/admin-api/core/pipeline.py`, `tools/admin-api/core/tg.py` (+5 more)

### Community 70 - "pil"
Cohesion: 0.17
Nodes (3): main(), png_to_webp(), to_webp()

### Community 71 - "TgError"
Cohesion: 0.20
Nodes (3): _mtproto_delete_messages(), _run(), TgError

### Community 72 - "io"
Cohesion: 0.35
Nodes (6): decode_upload(), normalize_original(), _open(), price_thumb(), tg_jpeg(), webp_width()

### Community 73 - "Wholesale.tsx"
Cohesion: 0.27
Nodes (8): lucide-react, SizeGuide(), Wholesale(), onSubmit(), sizeGuide, isTrivialNumber(), normalizePhone(), validateLeadContact()

### Community 74 - "dedupe_images.py"
Cohesion: 0.42
Nodes (7): ahash(), hamming(), local_path(), main(), md5(), reindex(), unique_keep()

### Community 76 - "retry_images.py"
Cohesion: 0.32
Nodes (4): enc(), fetch(), get(), main()

### Community 77 - "Задачи: навигация в канале только при обновлениях и автоудаление через MTProto"
Cohesion: 0.29
Nodes (6): 1. Отключение 44-часовой ротации и удаление отметки о закрепе, 2. MTProto-удаление старого поста навигации (Telethon fallback), 3. Утилита выпуска сессии и безопасность, 4. Проверка, Workflow follow-up, Задачи: навигация в канале только при обновлениях и автоудаление через MTProto

### Community 78 - "Навигация в канале @eslavia_opt: публикация только при обновлениях и автоудаление через MTProto"
Cohesion: 0.33
Nodes (5): Why / Зачем, Было / станет, Какие возможности меняются, Навигация в канале @eslavia_opt: публикация только при обновлениях и автоудаление через MTProto, Что не входит

## Knowledge Gaps
- **20 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Pipeline` connect `Pipeline` to `re`, `FakeTg`, `TgError`, `Telegram`, `sys`, `test_nav_mtproto.py`, `Задачи: навигация в канале только при обновлениях и автоудаление через MTProto`?**
  _High betweenness centrality (0.025) - this node is a cross-community bridge._
- **Are the 4 inferred relationships involving `Pipeline` (e.g. with `2. MTProto-удаление старого поста навигации (Telethon fallback)` and `Telegram`) actually correct?**
  _`Pipeline` has 4 INFERRED edges - model-reasoned connections that need verification._
- **Should `re` be split into smaller, more focused modules?**
  _Cohesion score 0.08754208754208755 - nodes in this community are weakly interconnected._
- **Why does `Requirement: Ротация поста навигации каждые 44 часа` connect `Delta for telegram-nav` to `Pipeline`?**
  _High betweenness centrality (0.023) - this node is a cross-community bridge._
- **Are the 13 inferred relationships involving `handler()` (e.g. with `GitHubError` and `.blank_done()`) actually correct?**
  _`handler()` has 13 INFERRED edges - model-reasoned connections that need verification._
- **Should `Pipeline` be split into smaller, more focused modules?**
  _Cohesion score 0.05133599831685252 - nodes in this community are weakly interconnected._
- **Should `crawl.mjs` be split into smaller, more focused modules?**
  _Cohesion score 0.06271186440677966 - nodes in this community are weakly interconnected._