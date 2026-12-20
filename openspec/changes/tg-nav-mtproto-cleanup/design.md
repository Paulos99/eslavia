# Дизайн: навигация в канале только при обновлениях и автоудаление через MTProto

## Архитектура решения (вариант 3)

### 1. Отключение 44-часовой ротации
- В `tools/admin-api/core/nav.py` убираем `ROTATE_AFTER` и `needs_rotation()` (либо оставляем заглушку, если где-то есть импорты — по Graphify внешних импортов нет).
- В `tools/admin-api/core/pipeline.py` (`Pipeline.tg_retry`) убираем проверку `rotate = nav.needs_rotation(posts)` из условия раннего выхода и из флага `structural`.
- Условие перевыкладки навигации: `structural = force_nav or any(x in (...) for x in labels)` — то есть перевыкладка происходит только при реальных структурных изменениях ассортимента (новый пост, удаление/очистка/переиспользование поста) или при ручном запуске workflow с `force_nav=true`.

### 2. Автоудаление служебного сообщения о закрепе
- В `tools/admin-api/core/nav.py` сразу после `tg.pin(new)` выполняем `tg.delete([new + 1])` в отдельном `try/except Exception`.
- Причина: в Telegram-канале `pinChatMessage` создаёт сервисное сообщение «Канал закрепил сообщение» со следующим `message_id` (`new + 1`), и Bot API позволяет боту удалить его мгновенно (оно только что создано, меньше 48 часов).
- Если сервисное сообщение не создалось или уже удалено, ошибка безопасно глушится и не откатывает сам пост `new`.

### 3. Двухступенчатое удаление старого поста навигации (Bot API → MTProto)
- В `tools/admin-api/core/nav.py` при наличии `old` (`old != new`):
  1. **Первая попытка — Bot API:** вызываем `tg.delete([old])`. Если старый пост младше 48 часов, он удаляется штатно без запуска Telethon.
  2. **Fallback — MTProto (Telethon):** если `tg.delete([old])` падает с `TgError` (типичный ответ Telegram: `message can't be deleted for everyone` / ошибка лимита 48 часов), вызываем опциональный callback/удаление через Telethon (`mtproto_delete(chat_id, [old])`).
  3. **Безопасная деградация:** если секреты `TG_API_ID`, `TG_API_HASH`, `TG_ADMIN_SESSION` не заданы или Telethon вернул ошибку (например, истекла сессия), вызываем `tg.unpin(old)`, сохраняем новый `navPost` и возвращаем `warning` в ответе и логе, не роняя workflow.

### 4. MTProto-клиент и секреты
- Добавляем лёгкую обёртку (в `tools/admin-api/core/tg.py` или отдельным helper-методом) на базе `telethon` (`TelegramClient(StringSession(session), api_id, api_hash)`):
  - Подключение выполняется **лениво** — только в тот момент, когда Bot API не смог удалить старый пост.
  - В `dry_run` режиме реальный сетевой вызов Telethon не выполняется.
  - Передаём `TG_API_ID`, `TG_API_HASH`, `TG_ADMIN_SESSION` из переменных окружения в `tools/admin-api/flush_tg_queue.py` и `.github/workflows/tg-queue.yml`.
  - В Yandex Cloud Function (`tools/admin-api/index.py`) эти секреты не нужны и не используются: облачная функция не ходит в Telegram и не должна падать при отсутствии `telethon` (импорт `telethon` делается лениво внутри функции fallback).
- Для разового выпуска `TG_ADMIN_SESSION` добавляем простой локальный скрипт `tools/admin-api/gen_tg_session.py`, который Павел один раз запускает на своём компьютере (получает `StringSession` и кладёт в GitHub Secrets; файлы `*.session` запрещены в `.gitignore` и `.graphifyignore`).

## Затронутые модули (Graphify)

Граф Graphify, сборка с коммита `68c1a7ae`.

### `tools/admin-api/core/nav.py`
- Импортируют его: никто (в коде вызывается из `tools/admin-api/core/pipeline.py`)
- Сам зависит от: `tools/admin-api/core/__init__.py`, `tools/admin-api/core/catalog.py`

### `tools/admin-api/core/pipeline.py`
- Импортируют его: `tools/admin-api/index.py`
- Сам зависит от: `tools/admin-api/core/__init__.py`, `tools/admin-api/core/appcat.py`, `tools/admin-api/core/catalog.py`, `tools/admin-api/core/gh.py`, `tools/admin-api/core/images.py`, `tools/admin-api/core/journal.py`, `tools/admin-api/core/nav.py`, `tools/admin-api/core/pdfgen.py`, `tools/admin-api/core/tg.py`, `tools/admin-api/core/xlsx.py`

### `tools/admin-api/core/tg.py`
- Импортируют его: никто (в коде вызывается из `tools/admin-api/core/pipeline.py`)
- Сам зависит от: ничего

### `tools/admin-api/flush_tg_queue.py`
- Импортируют его: никто (точка входа GitHub Actions)
- Сам зависит от: `tools/admin-api/core/pipeline.py`

### `.github/workflows/tg-queue.yml`
- Импортируют его: никто (workflow GitHub Actions)
- Сам зависит от: ничего

Итого затронуто: 7 модулей (`nav.py`, `pipeline.py`, `tg.py`, `flush_tg_queue.py`, `index.py`, `tg-queue.yml`, `test_nav_mtproto.py`)

## Что не видит граф кода

- **GitHub Actions Secrets** репозитория `Paulos99/eslavia`: нужно добавить три секрета — `TG_API_ID`, `TG_API_HASH`, `TG_ADMIN_SESSION` (выпускается один раз от аккаунта администратора канала `@eslavia_opt` с правом удаления сообщений).
- **Зависимость Python:** добавление `telethon` в `tools/admin-api/requirements.txt` (или отдельный файл зависимостей для Actions, чтобы не утяжелять сборку Yandex Cloud Function).
- **Скрипт генерации сессии:** новый локальный утилитный файл `tools/admin-api/gen_tg_session.py` и запись `*.session` в `.gitignore`.
- **Живая проверка в `@eslavia_opt`:** после слияния и добавления секретов — ручной запуск workflow `Telegram queue` с `force_nav=true` и визуальная проверка канала (новый пост закреплён, отметка о закрепе исчезла, старый пост старше 48 часов удалён).
