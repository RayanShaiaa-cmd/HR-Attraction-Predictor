from pathlib import Path

import joblib
import pandas as pd

from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder
from sklearn.preprocessing import StandardScaler


class DataPreprocessor:

    def __init__(self):

        self.numeric_features = [

            "Age",
            "DailyRate",
            "DistanceFromHome",
            "Education",
            "EnvironmentSatisfaction",
            "HourlyRate",
            "JobInvolvement",
            "JobLevel",
            "JobSatisfaction",
            "MonthlyIncome",
            "MonthlyRate",
            "NumCompaniesWorked",
            "PercentSalaryHike",
            "PerformanceRating",
            "RelationshipSatisfaction",
            "StockOptionLevel",
            "TotalWorkingYears",
            "TrainingTimesLastYear",
            "WorkLifeBalance",
            "YearsAtCompany",
            "YearsInCurrentRole",
            "YearsSinceLastPromotion",
            "YearsWithCurrManager"

        ]

        self.categorical_features = [

            "BusinessTravel",
            "Department",
            "EducationField",
            "Gender",
            "JobRole",
            "MaritalStatus",
            "OverTime"

        ]

        self.pipeline = None

    def build_pipeline(self):

        numeric_pipeline = Pipeline(

            steps=[

                ("imputer", SimpleImputer(strategy="median")),

                ("scaler", StandardScaler())

            ]

        )

        categorical_pipeline = Pipeline(

            steps=[

                ("imputer", SimpleImputer(strategy="most_frequent")),

                (

                    "encoder",

                    OneHotEncoder(

                        handle_unknown="ignore",

                        sparse_output=False

                    )

                )

            ]

        )

        self.pipeline = ColumnTransformer(

            transformers=[

                (

                    "numeric",

                    numeric_pipeline,

                    self.numeric_features

                ),

                (

                    "categorical",

                    categorical_pipeline,

                    self.categorical_features

                )

            ]

        )

        return self.pipeline

    def fit_transform(self, dataframe):

        if self.pipeline is None:

            self.build_pipeline()

        return self.pipeline.fit_transform(dataframe)

    def transform(self, dataframe):

        return self.pipeline.transform(dataframe)

    def save(self, path):

        joblib.dump(self.pipeline, path)

    def load(self, path):

        self.pipeline = joblib.load(path)

        return self.pipeline