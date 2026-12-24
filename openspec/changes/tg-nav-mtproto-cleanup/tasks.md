# Задачи: навигация в канале только при обновлениях и автоудаление через MTProto

## 1. Отключение 44-часовой ротации и удаление отметки о закрепе
- [x] 1.1 Убрать `ROTATE_AFTER` и `needs_rotation()` из `tools/admin-api/core/nav.py`, убрать проверку `rotate` из `Pipeline.tg_retry` в `tools/admin-api/core/pipeline.py`
- [x] 1.2 Добавить автоудаление служебного сообщения о закрепе (`tg.delete([new + 1])`) в `nav.update()` сразу после `tg.pin(new)` с безопасной обработкой ошибки

## 2. MTProto-удаление старого поста навигации (Telethon fallback)
- [x] 2.1 Добавить ленивую обёртку MTProto-удаления на Telethon (`StringSession`) в `tools/admin-api/core/tg.py` с поддержкой `dry_run` и без жёсткого импорта при запуске в Yandex Cloud
- [x] 2.2 Обновить `nav.update()` в `tools/admin-api/core/nav.py`: сначала Bot API `deleteMessages`, при ошибке — MTProto fallback, при отсутствии секретов или сбое MTProto — `unpin` и понятное предупреждение `warning`
- [x] 2.3 Прокинуть `TG_API_ID`, `TG_API_HASH`, `TG_ADMIN_SESSION` через `tools/admin-api/flush_tg_queue.py`, `Pipeline` и `.github/workflows/tg-queue.yml`, добавить `telethon` в зависимости Actions

## 3. Утилита выпуска сессии и безопасность
- [x] 3.1 Добавить скрипт `tools/admin-api/gen_tg_session.py` и краткую инструкцию по разовому выпуску `TG_ADMIN_SESSION` и добавлению секретов в GitHub
- [x] 3.2 Добавить `*.session` в `.gitignore` и проверить, что секреты нигде не логируются

## 4. Проверка
- [x] 4.1 Написать модульные тесты (с моками Bot API и Telethon) для сценариев: пустая очередь >48ч (нет перепоста), структурное изменение (перепост + удаление `new + 1`), удаление старого поста <48ч (Bot API), >48ч (MTProto fallback), отсутствие секретов MTProto (fallback на `unpin` + `warning`)
- [x] 4.2 Пересобрать граф (`graphify update .`) и доску прогресса (`node tools/sdd-board.mjs`, скриншот 390 px), проверить `openspec validate --all`
- [ ] 4.3 После слияния и добавления секретов в GitHub выполнить контрольный запуск `Telegram queue` (`force_nav=true`) и убедиться в `@eslavia_opt`, что старый пост и отметка о закрепе удалены

## Workflow follow-up
- После слияния PR Павлом выполнить `OPENSPEC_TELEMETRY=0 openspec archive tg-nav-mtproto-cleanup`, пересобрать доску и закоммитить архив.
