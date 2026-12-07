**Language / Язык:** English · [Русский](docs/ru/README.md)

# catdogs

Image classifier: a bot receives photos in Telegram direct messages and replies with who is in the photo - a cat (Cat) or a dog (Dog).

## How it works

1. `src/process_data.py` - reads raw photos from `data/raw/Cat` and `data/raw/Dog`, converts them to 64x64 RGB tensors and saves the dataset to `data/processed/dataset.npz`
2. `src/train.py` - trains LogisticRegression (scikit-learn) on raw pixels and saves the model to `models/test1.joblib`
3. `src/main.py` - a Telethon bot: for every direct message with a photo it runs it through `src/detector.py` and replies with the result

## Dataset

Source photos - [Kaggle Cat vs Dog Dataset](https://www.kaggle.com/datasets/karakaggle/kaggle-cat-vs-dog-dataset). Download the archive and put the photos into `data/raw/Cat` and `data/raw/Dog` before building the dataset.

## Structure

```
src/
  config.py        # constants, paths and environment variables
  process_data.py  # dataset assembly from raw photos
  train.py         # model training
  detector.py      # inference: AnimalDetector + AnimalKind
  main.py          # Telegram bot
data/
  raw/             # raw photos: data/raw/Cat and data/raw/Dog
  processed/       # dataset.npz
models/            # trained models (.joblib)
```

## Getting started

```bash
uv sync
```

Create `.env` from the `.env.example` template and fill it with the app credentials from [my.telegram.org](https://my.telegram.org):

```bash
cp .env.example .env
```

Then:

```bash
uv run python src/process_data.py   # build the dataset
uv run python src/train.py          # train the model
uv run python src/main.py           # run the bot
```

## Environment variables

| Variable | Description |
| --- | --- |
| `TG_API_ID` | Telegram app API ID |
| `TG_API_HASH` | Telegram app API Hash |
| `TG_PHONE` | Account phone number |
| `TG_TARGETS` | Chats the bot reacts to, comma-separated |

`.env`, session files (`*.session`), `data/`, `models/` and `temp/` are not committed - see `.gitignore`.
