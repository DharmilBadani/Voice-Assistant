# ==========================================
# Intent Prediction Module
# ==========================================

import joblib
import os
from nlp.preprocess import preprocess_text


MODEL_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "nlp", "model.pkl")

class IntentPredictor:

    def __init__(self):

        self.model = joblib.load(
            MODEL_PATH
        )

    def predict(self, text):

        processed_text = preprocess_text(
            text
        )

        predicted_intent = self.model.predict(
            [processed_text]
        )[0]

        confidence = max(
            self.model.predict_proba(
                [processed_text]
            )[0]
        )

        return {
            "intent": predicted_intent,
            "confidence": round(
                float(confidence),
                2
            )
        }


predictor = IntentPredictor()


def predict_intent(text):

    return predictor.predict(text)


# ==========================================
# Testing
# ==========================================

if __name__ == "__main__":

    print(
        "Intent Prediction Test"
    )

    while True:

        command = input(
            "\nEnter command: "
        )

        if command.lower() in [
            "exit",
            "quit"
        ]:
            break

        result = predict_intent(
            command
        )

        print(
            f"Intent: {result['intent']}"
        )

        print(
            f"Confidence: {result['confidence']}"
        )