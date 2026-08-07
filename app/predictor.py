import joblib
import pandas as pd

from pathlib import Path


MODEL_PATH = Path(
    "models/employee_attrition.pkl"
)


class EmployeePredictor:

    def __init__(self):

        self.model = self.load_model()

    def get_model(self):
        return self.model

    def load_model(self):

        if not MODEL_PATH.exists():

            raise FileNotFoundError(
                "Model file not found. Train the model first."
            )

        return joblib.load(MODEL_PATH)


    def predict(self, employee_data: dict):

        data = pd.DataFrame(
            [employee_data]
        )


        prediction = self.model.predict(
            data
        )[0]


        probability = self.model.predict_proba(
            data
        )[0][1]


        if probability >= 0.7:
            risk = "High"

        elif probability >= 0.4:
            risk = "Medium"

        else:
            risk = "Low"


        return {

            "prediction":
                "Will Leave"
                if prediction == 1
                else
                "Will Stay",


            "probability":
                round(
                    float(probability),
                    4
                ),


            "risk":
                risk
        }



predictor = EmployeePredictor()