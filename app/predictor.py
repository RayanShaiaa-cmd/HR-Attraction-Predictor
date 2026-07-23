import joblib
import pandas as pd

from pathlib import Path


MODEL_PATH = Path(
    "models/employee_attrition.pkl"
)


class EmployeePredictor:


    def __init__(self):

        self.model = self.load_model()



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


        result = {

            "prediction": (
                "Will Leave"
                if prediction == 1
                else
                "Will Stay"
            ),

            "probability": round(
                float(probability),
                4
            )

        }


        return result



predictor = EmployeePredictor()