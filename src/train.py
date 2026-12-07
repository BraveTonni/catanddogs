import joblib
import numpy as np

from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.model_selection import train_test_split

from config import (
    CAT_LABEL,
    DATASET_PATH,
    DOG_LABEL,
    LOGREG_C,
    LOGREG_MAX_ITER,
    MODEL_PATH,
    RANDOM_STATE,
    TEST_SIZE,
)

def load_dataset(path):
    data = np.load(path)

    # Тензоры картинок с кошками и собаками
    cat_tensors = data["cat"]  # Кошка - 0
    dog_tensors = data["dog"]  # Собака - 1

    # Признаки
    X = np.concatenate((cat_tensors, dog_tensors))
    # делаем Y
    y = [CAT_LABEL] * len(cat_tensors) + [DOG_LABEL] * len(dog_tensors)

    # сверка, что конкатенация массивов и результатов правильна (по длине)
    print(len(X), len(cat_tensors), len(dog_tensors), len(y))

    return X, y

def train():
    X, y = load_dataset(DATASET_PATH)

    print(X.shape, y[:10])

    # Т.к sklearn ждёт в матрице X 2 измерения, а не 4 нам нужно подготовить новую матрицу в формате X = [кол-во объектов, кол-во признаков]
    # для расчета признаков нужно перемножить width * height * rgb_channels
    X = X.reshape(X.shape[0], -1)
    X = X / 255.0
    print(X.shape, y[:10])

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=TEST_SIZE, random_state=RANDOM_STATE)

    model = LogisticRegression(max_iter=LOGREG_MAX_ITER, C=LOGREG_C)
    # Learning
    model.fit(X_train, y_train)

    # Save
    joblib.dump(model, MODEL_PATH)
    print("Model has been trained!")

    # Metrics
    y_pred = model.predict(X_test)

    print(confusion_matrix(y_test, y_pred))
    print(accuracy_score(y_test, y_pred))
    print(classification_report(y_test, y_pred))

    # for c in [0.000001, 0.00001, 0.0001, 0.001, 0.01]:
    #     model = LogisticRegression(C=c, max_iter=1000)
    #     model.fit(X_train, y_train)

    #     print(
    #         c,
    #         model.score(X_train, y_train),
    #         model.score(X_test, y_test)
    #     )

if __name__ == "__main__":
    train()
