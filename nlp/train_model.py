# ==========================================
# Train Intent Classification Model
# ==========================================

import pandas as pd
import joblib
import os

import sys

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(PROJECT_ROOT)

from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.svm import SVC
from sklearn.calibration import CalibratedClassifierCV
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

from nlp.preprocess import preprocess_text


DATA_PATH = os.path.join(PROJECT_ROOT, "data", "training_data.csv")
MODEL_PATH = os.path.join(PROJECT_ROOT, "nlp", "model.pkl")

# ==========================================
# Load Dataset
# ==========================================

print("Loading training data...")

data = pd.read_csv(
    DATA_PATH
)

# ==========================================
# Preprocess Text
# ==========================================

print("Preprocessing text...")

data["text"] = data["text"].apply(
    preprocess_text
)

X = data["text"]

y = data["intent"]

# ==========================================
# Train Test Split
# ==========================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    stratify=y,
    random_state=42
)

# ==========================================
# Create Pipeline
# ==========================================

model = Pipeline(
    [
        (
            "tfidf",
            TfidfVectorizer(
                ngram_range=(1, 3),
                sublinear_tf=True
            )
        ),
        (
            "classifier",
            CalibratedClassifierCV(
                SVC(
                    kernel="linear",
                    C=10.0,
                    random_state=42
                ),
                cv=3,
                ensemble=False
            )
        )
    ]
)

# ==========================================
# Train Model
# ==========================================

print("Training model...")

model.fit(
    X_train,
    y_train
)

# ==========================================
# Evaluate Model
# ==========================================

predictions = model.predict(
    X_test
)

accuracy = accuracy_score(
    y_test,
    predictions
)

print(
    f"Model Accuracy: {accuracy:.2%}"
)

# ==========================================
# Save Model
# ==========================================

joblib.dump(
    model,
    MODEL_PATH
)

print(
    "Model trained successfully."
)

print(
    f"Model saved as {MODEL_PATH}"
)

# ==========================================
# Test Prediction
# ==========================================

while True:

    command = input(
        "\nTest Command (type exit to quit): "
    )

    if command.lower() == "exit":
        break

    processed_command = preprocess_text(
        command
    )

    predicted_intent = model.predict(
        [processed_command]
    )[0]

    confidence = max(
        model.predict_proba(
            [processed_command]
        )[0]
    )

    print(
        f"Intent: {predicted_intent}"
    )

    print(
        f"Confidence: {confidence:.2f}"
    )