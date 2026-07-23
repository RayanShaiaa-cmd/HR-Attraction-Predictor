from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data"

MODEL_DIR = BASE_DIR / "models"

DATASET_PATH = DATA_DIR / "WA_Fn-UseC_-HR-Employee-Attrition.csv"

MODEL_PATH = MODEL_DIR / "best_model.pkl"

PREPROCESSOR_PATH = MODEL_DIR / "preprocessor.pkl"

EXPERIMENT_NAME = "Employee Attrition Prediction"

RANDOM_STATE = 42

TEST_SIZE = 0.20