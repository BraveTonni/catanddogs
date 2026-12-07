**Язык / Language:** Русский · [English](../../README.md)

# catdogs

Классификатор изображений: бот принимает фото в личных сообщениях Telegram и отвечает, кто на фото - кошка (Cat) или собака (Dog).

## Как это работает

1. `src/process_data.py` - читает сырые фото из `data/raw/Cat` и `data/raw/Dog`, приводит их к тензорам 64x64 RGB и сохраняет датасет в `data/processed/dataset.npz`
2. `src/train.py` - обучает LogisticRegression (scikit-learn) на пикселях и сохраняет модель в `models/test1.joblib`
3. `src/main.py` - Telethon-бот: на каждое личное сообщение с фото прогоняет его через `src/detector.py` и отвечает результатом

## Датасет

Исходные фото - [Kaggle Cat vs Dog Dataset](https://www.kaggle.com/datasets/karakaggle/kaggle-cat-vs-dog-dataset). Скачайте архив и разложите фото по папкам `data/raw/Cat` и `data/raw/Dog` перед сборкой датасета.

## Структура

```
src/
  config.py        # константы, пути и переменные окружения
  process_data.py  # сборка датасета из сырых фото
  train.py         # обучение модели
  detector.py      # инференс: AnimalDetector + AnimalKind
  main.py          # Telegram-бот
data/
  raw/             # сырые фото: data/raw/Cat и data/raw/Dog
  processed/       # dataset.npz
models/            # обученные модели (.joblib)
```

## Запуск

```bash
uv sync
```

Создайте `.env` по шаблону `.env.example` и заполните данными приложения с [my.telegram.org](https://my.telegram.org):

```bash
cp .env.example .env
```

Затем:

```bash
uv run python src/process_data.py   # собрать датасет
uv run python src/train.py          # обучить модель
uv run python src/main.py           # запустить бота
```

## Переменные окружения

| Переменная | Описание |
| --- | --- |
| `TG_API_ID` | API ID приложения Telegram |
| `TG_API_HASH` | API Hash приложения Telegram |
| `TG_PHONE` | Телефон аккаунта |
| `TG_TARGETS` | Чаты, на которые реагирует бот, через запятую |

`.env`, файлы сессий (`*.session`), `data/`, `models/` и `temp/` не коммитятся - см. `.gitignore`.
