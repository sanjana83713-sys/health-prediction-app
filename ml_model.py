from sklearn.tree import DecisionTreeClassifier
import numpy as np

X = np.array([
    [90, 14, 180],
    [160, 11, 250],
    [130, 13, 220],
    [85, 15, 170],
    [180, 10, 300],
    [100, 14, 190]
])

y = [
    "Healthy",
    "High Diabetes Risk",
    "Moderate Risk",
    "Healthy",
    "High Diabetes Risk",
    "Healthy"
]

model = DecisionTreeClassifier()
model.fit(X, y)


def predict_health(glucose, haemoglobin, cholesterol):
    result = model.predict(
        [[glucose, haemoglobin, cholesterol]]
    )

    return result[0]