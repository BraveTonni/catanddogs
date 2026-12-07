"""Общие константы и пути проекта."""

import os
from pathlib import Path

from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent

# Пути
DATA_DIR = BASE_DIR / "data"
CAT_DIR = DATA_DIR / "raw" / "Cat"
DOG_DIR = DATA_DIR / "raw" / "Dog"
DATASET_PATH = DATA_DIR / "processed" / "dataset.npz"

MODELS_DIR = BASE_DIR / "models"
MODEL_PATH = MODELS_DIR / "test1.joblib"

TEMP_DIR = BASE_DIR / "temp"
PROFILE_STATS_PATH = BASE_DIR / "process_data.prof"

# Датасет и разметка
CAT_LABEL = 0  # Кошка - 0
DOG_LABEL = 1  # Собака - 1

# Обработка изображений
IMAGE_SIZE = (64, 64)

# Обучение
TEST_SIZE = 0.3
RANDOM_STATE = 42
LOGREG_MAX_ITER = 1000
LOGREG_C = 0.001

# Telegram: секреты берутся из .env, в коде их быть не должно
load_dotenv(BASE_DIR / ".env")

TG_API_ID = int(os.getenv("TG_API_ID", "0"))
TG_API_HASH = os.getenv("TG_API_HASH", "")
TG_PHONE = os.getenv("TG_PHONE", "")
TG_TARGETS = [t.strip() for t in os.getenv("TG_TARGETS", "").split(",") if t.strip()]
TG_SESSION_PATH = BASE_DIR / "telethon_session"
