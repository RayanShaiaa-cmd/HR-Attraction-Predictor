from fastapi import FastAPI, HTTPException

from app.schemas import EmployeeInput

from app.predictor import predictor



app = FastAPI(

    title="Employee Attrition Prediction API",

    description=
    """
    Machine Learning API for predicting
    employee attrition probability.

    Powered by:
    - Scikit-learn
    - MLflow
    - FastAPI
    """,

    version="1.0.0"

)



@app.get("/")
def home():

    return {

        "message":
        "Employee Attrition API is running"

    }



@app.get("/health")
def health():

    return {

        "status":
        "healthy"

    }



@app.post("/predict")
def predict(employee: EmployeeInput):

    try:

        result = predictor.predict(
            employee.model_dump()
        )


        return result


    except Exception as e:

        raise HTTPException(

            status_code=500,

            detail=str(e)

        )