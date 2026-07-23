from pathlib import Path

import pandas as pd


def load_dataset(path):

    return pd.read_csv(path)


def split_features_target(df):

    X = df.drop("Attrition", axis=1)

    y = df["Attrition"]

    return X, y


def encode_target(target):

    return target.map(

        {

            "Yes": 1,

            "No": 0

        }

    )