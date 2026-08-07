import os
import joblib
import mlflow
import mlflow.sklearn

import pandas as pd

from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline

from sklearn.preprocessing import (
    OneHotEncoder,
    StandardScaler
)

from sklearn.impute import SimpleImputer

from sklearn.model_selection import (
    train_test_split,
    GridSearchCV
)

from sklearn.ensemble import RandomForestClassifier


from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score
)


# =====================================
# Dataset
# =====================================

DATA_PATH = (
    r"C:\Users\hp\Desktop\منوعات\MLOps\HR Model\data\WA_Fn-UseC_-HR-Employee-Attrition.csv"
)


df = pd.read_csv(DATA_PATH)



# =====================================
# Target Encoding
# =====================================

df["Attrition"] = df["Attrition"].map(
    {
        "Yes": 1,
        "No": 0
    }
)


X = df.drop(
    "Attrition",
    axis=1
)


y = df["Attrition"]



# =====================================
# Feature Types
# =====================================

numeric_features = X.select_dtypes(
    include=[
        "int64",
        "float64"
    ]
).columns


categorical_features = X.select_dtypes(
    include=[
        "object"
    ]
).columns



# =====================================
# Preprocessing
# =====================================

numeric_pipeline = Pipeline(

    steps=[

        (
            "imputer",
            SimpleImputer(
                strategy="median"
            )
        ),

        (
            "scaler",
            StandardScaler()
        )

    ]

)



categorical_pipeline = Pipeline(

    steps=[

        (
            "imputer",
            SimpleImputer(
                strategy="most_frequent"
            )
        ),

        (
            "encoder",
            OneHotEncoder(
                handle_unknown="ignore"
            )
        )

    ]

)



preprocessor = ColumnTransformer(

    transformers=[

        (
            "num",
            numeric_pipeline,
            numeric_features
        ),

        (
            "cat",
            categorical_pipeline,
            categorical_features
        )

    ]

)



# =====================================
# Model Pipeline
# =====================================

pipeline = Pipeline(

    steps=[

        (
            "preprocessor",
            preprocessor
        ),


        (
            "classifier",
            RandomForestClassifier(
                random_state=42
            )
        )

    ]

)



# =====================================
# Hyper Parameters
# =====================================

param_grid = {


    "classifier__n_estimators":

        [
            100,
            200
        ],


    "classifier__max_depth":

        [
            5,
            10,
            None
        ],


    "classifier__min_samples_split":

        [
            2,
            5
        ]

}



# =====================================
# Train Test Split
# =====================================

X_train, X_test, y_train, y_test = train_test_split(

    X,

    y,

    test_size=0.2,

    random_state=42,

    stratify=y

)



# =====================================
# MLflow
# =====================================

mlflow.set_tracking_uri(
    "http://localhost:5000"
)


mlflow.set_experiment(
    "Employee Attrition"
)



with mlflow.start_run():


    # Grid Search

    grid = GridSearchCV(

        estimator=pipeline,

        param_grid=param_grid,

        cv=5,

        scoring="f1",

        n_jobs=-1

    )


    grid.fit(
        X_train,
        y_train
    )


    best_model = grid.best_estimator_



    # Prediction

    predictions = best_model.predict(
        X_test
    )



    # Metrics

    accuracy = accuracy_score(
        y_test,
        predictions
    )


    precision = precision_score(
        y_test,
        predictions
    )


    recall = recall_score(
        y_test,
        predictions
    )


    f1 = f1_score(
        y_test,
        predictions
    )



    print("=" * 50)

    print("Best Parameters:"
    )

    print(
        grid.best_params_
    )


    print("-" * 50)

    print(
        f"Accuracy : {accuracy:.4f}"
    )

    print(
        f"Precision: {precision:.4f}"
    )

    print(
        f"Recall   : {recall:.4f}"
    )

    print(
        f"F1 Score : {f1:.4f}"
    )

    print("=" * 50)



    # =================================
    # Log Parameters
    # =================================

    mlflow.log_params(
        grid.best_params_
    )



    # =================================
    # Log Metrics
    # =================================

    mlflow.log_metric(
        "Accuracy",
        accuracy
    )


    mlflow.log_metric(
        "Precision",
        precision
    )


    mlflow.log_metric(
        "Recall",
        recall
    )


    mlflow.log_metric(
        "F1 Score",
        f1
    )



    # =================================
    # Save Local Model
    # =================================

    os.makedirs(
        "models",
        exist_ok=True
    )


    joblib.dump(

        best_model,

        "models/employee_attrition.pkl"

    )



    # =================================
    # Register Model in MLflow
    # =================================

    mlflow.sklearn.log_model(

        sk_model=best_model,

        artifact_path="model",

        registered_model_name=
        "Employee_Attrition_Model"

    )



print(
    "\nTraining Finished Successfully!"
)