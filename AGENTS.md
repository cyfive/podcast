# Podcast as Code — AGENTS.md

## Проект
Генератор статических RSS-ленд для подкастов из YAML-конфигурации.

## Архитектура
- `create_rss.py` — точка входа: парсит args → читает/валидирует конфиг → читает эпизоды → генерирует RSS
- `podcast_rss/__init__.py` — класс `PodcastRss`, строит XML через `xml.etree.ElementTree`
- `schemas/` — Cerberus-схемы валидации (`config.yaml`, `item.yaml`)
- `test_data/` — тестовые YAML-данные

## Команды
- **Запуск**: `python create_rss.py -c test_data/test_config.yaml`
- **Зависимости**: `pip install -r requirements.txt`
- **Тесты**: нет тестового фреймворка (есть мусорный `test_walk.py` — не использовать)

## Конвенции
- Лицензия: GPLv3 — файлы обязаны содержать заголовок
- Язык: Python 3.9, без сторонних типизаций (typing не используется)
- Сторонние библиотеки: Cerberus (валидация), PyYAML (парсинг)
- Стиль: без комментариев в коде, имена snake_case
- Имена конфигов/эпизодов: `*.yaml`, поля обязательны согласно схеме

## Заметки
- `PodcastRss` всегда добавляет неймспейсы googleplay/itunes, даже если флаги `False`
- Имена тестовых эпизодов: `s01e01.yaml`, `s01e02.yaml` и т.д.
- `test_walk.py` — черновик, не удалять без явного разрешения
