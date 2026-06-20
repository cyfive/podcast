# Podcast as Code

Генератор статических RSS-лент для подкастов из YAML-конфигурации.

## Описание

Проект позволяет описывать подкаст и его эпизоды в виде YAML-файлов и автоматически собирать RSS-ленту в формате XML с поддержкой схем Google Podcasts и Apple iTunes.

## Установка

```bash
pip install -r requirements.txt
```

## Использование

### 1. Конфигурация подкаста

Создайте YAML-файл конфигурации:

```yaml
use_google: True
use_apple: False
items_path: ./items
items_mask: '*.yaml'
rss_output: ./out
rss_file: podcast.xml
channel:
  title: Мой подкаст
  owner: Иван Иванов
  author: Иван Иванов
  description: Описание подкаста
  image: https://example.com/cover.jpg
  language: ru
  link: https://example.com
```

### 2. Эпизоды

Разместите YAML-файлы эпизодов в директории `items_path`. Каждый файл — один эпизод:

```yaml
title: Выпуск 1
description: Описание выпуска
pubdate: 2024-01-01T11:00:59.0+03:00
enclosure:
  url: https://example.com/episode01.mp3
  type: audio/mpeg
  length: 52428800
duration: 3600
guid: 955e1b21-9d1e-44d7-a2b0-8e5e3dcffe3f
```

### 3. Запуск

```bash
python create_rss.py -c config.yaml
```

Флаги:
- `--google` — добавить Google Podcasts namespace и элементы (по умолч. `False`)
- `--apple` — добавить Apple iTunes namespace и элементы (по умолч. `True`)

RSS-лента будет сохранена в `rss_output` / `rss_file`.

## Пример

```bash
python create_rss.py -c test_data/test_config.yaml --google --apple
```

## Тесты

```bash
pip install pytest
python -m pytest tests/ -v
```

## Зависимости

- Python 3.9+
- Cerberus — валидация схем
- PyYAML — парсинг YAML

## Лицензия

GNU General Public License v3.0. См. файл [LICENCE](./LICENCE).
