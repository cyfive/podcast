# Plan

## 1. Восстановить работу флагов `--google` / `--apple`

Флаги `google_scheme` / `apple_scheme` передаются в `PodcastRss`, но не влияют на вывод — namespace'ы и элементы `googleplay` / `itunes` добавляются всегда.

### Изменения в `podcast_rss/__init__.py`

1. **`__init__`** — собирать `attrib` для `<rss>` условно:
   - `google_scheme=True` → `xmlns:googleplay`
   - `apple_scheme=True` → `xmlns:itunes`

2. **`add_channel`** — обернуть `googleplay:owner`, `googleplay:author`, `googleplay:image` в `if self.google_scheme`.

3. **`add_item`** — обернуть `itunes:duration` в `if self.apple_scheme`.

### Проверка

Запустить с разными комбинациями флагов и проверить наличие/отсутствие неймспейсов в выводе:

```
python create_rss.py -c test_data/test_config.yaml --google --apple
python create_rss.py -c test_data/test_config.yaml --apple
python create_rss.py -c test_data/test_config.yaml
```

## 2. Написать `README.md`

Заполнить пустые секции описанием проекта и инструкцией по использованию.

- **Abstract** — общее описание: генератор RSS из YAML, поддерживает Google Podcasts и Apple iTunes схемы
- **How-To** — инструкция: установка зависимостей, структура конфига, структура эпизода, запуск

## 3. Исправить `<googleplay:image>` — атрибут `href` вместо текста

**Проблема:** Google Podcasts spec требует `<googleplay:image href="URL"/>`, а элемент сейчас содержит URL как текст.

### Изменения в `podcast_rss/__init__.py`

В `add_channel`: заменить `channel_image.text = image` на `channel_image.set('href', image)`.

## 4. Добавить iTunes-элементы канала

**Проблема:** При `apple_scheme=True` не добавляются `<itunes:author>`, `<itunes:image>`, `<itunes:category>` на уровне канала.

### Изменения в `podcast_rss/__init__.py`

В `add_channel` — добавить блок `if self.apple_scheme` с:
- `<itunes:author>`
- `<itunes:image href="...">`
- `<itunes:category text="...">`

## 5. Приоритет CLI-флагов над YAML-конфигом

**Проблема:** В `get_settings()` YAML-конфиг переопределяет значения CLI-флагов, а должно быть наоборот.

### Изменения в `create_rss.py`

После загрузки конфига не перезаписывать `config['use_google']` и `config['use_apple']`, если они уже установлены через CLI.

## 6. Добавить стандартный `<image>` в RSS 2.0

**Проблема:** Отсутствует элемент `<image><url>...</url></image>` на уровне канала.

### Изменения в `podcast_rss/__init__.py`

В `add_channel` добавить `<image><url>image</url></image>`.

## 7. Актуализировать `AGENTS.md`

Убрать устаревшую заметку: «`PodcastRss` всегда добавляет неймспейсы googleplay/itunes, даже если флаги `False`».

## 8. Рефакторинг: глобальное состояние и блок `if/else`

**Проблемы:**
- `config = {}` и `args` на уровне модуля — side effects
- Блок из 7 `if/else` для необязательных полей (строки 84–108) просится в цикл по словарю с умолчаниями

### Изменения в `create_rss.py`

- Убрать глобальное состояние, передавать конфиг явно
- Заменить `if/else` на цикл по словарю `defaults`

## 9. Настроить тесты

- Добавить `pytest`
- Написать тесты на `PodcastRss` (проверка наличия/отсутствия элементов в зависимости от флагов)
- Написать интеграционный тест на `create_rss.py` (запуск с тестовыми данными и проверка вывода)
