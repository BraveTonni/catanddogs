"""Модуль для преобразования сырых данных из датасета в список тензоров"""

import cProfile
import os

from numpy.typing import NDArray
import numpy as np

from typing import TypeAlias

import cv2

from config import CAT_DIR, DATASET_PATH, DOG_DIR, IMAGE_SIZE, PROFILE_STATS_PATH

RGB: TypeAlias = tuple[int, int, int]
ImageTensor: TypeAlias = NDArray[np.uint8]


def build_image_tensor(image_path: str) -> ImageTensor:
    img = cv2.imread(image_path, cv2.IMREAD_COLOR_RGB)
    img = cv2.resize(img, IMAGE_SIZE)

    return img


def get_cat_tensors() -> list[ImageTensor]:
    files = os.listdir(CAT_DIR)

    return [
        build_image_tensor(str(CAT_DIR / file))
        for file in files
        if file.endswith(".jpg")
    ]


def get_dog_tensors() -> list[ImageTensor]:
    files = os.listdir(DOG_DIR)

    return [
        build_image_tensor(str(DOG_DIR / file))
        for file in files
        if file.endswith(".jpg")
    ]


def main():
    cat_tensors: list[ImageTensor] = get_cat_tensors()
    dog_tensors: list[ImageTensor] = get_dog_tensors()

    print(len(cat_tensors), len(dog_tensors))

    # Записываем список тензоров в файлы
    dog_tensors = np.stack(dog_tensors)
    cat_tensors = np.stack(cat_tensors)

    np.savez(DATASET_PATH, cat=cat_tensors, dog=dog_tensors)


if __name__ == "__main__":
    profiler = cProfile.Profile()

    profiler.enable()
    main()
    profiler.disable()

    profiler.dump_stats(str(PROFILE_STATS_PATH))
