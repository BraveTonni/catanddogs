import joblib
import numpy as np

from sklearn.linear_model import LogisticRegression

from process_data import build_image_tensor

from enum import StrEnum

from config import DOG_DIR, MODEL_PATH


class AnimalKind(StrEnum):
    CAT = "Cat"
    DOG = "Dog"


class AnimalDetector:
    def __init__(self, path: str):
        self.model: LogisticRegression = joblib.load(path)

    def detect(self, image_path: str) -> AnimalKind:
        image_tensor: np.ndarray = build_image_tensor(image_path)

        # кол-во объектов, кол-во признаков
        image_tensor = image_tensor.reshape(1, -1)
        image_tensor = image_tensor / 255.0

        result = self.model.predict(np.stack(image_tensor))

        return AnimalKind.CAT if result == 0 else AnimalKind.DOG


if __name__ == "__main__":
    # tests
    detector = AnimalDetector(str(MODEL_PATH))

    result = detector.detect(str(DOG_DIR / "5.jpg"))

    print(result)
