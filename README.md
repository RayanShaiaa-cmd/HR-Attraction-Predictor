# 🤖 Employee Attrition Prediction System
## AI-Powered HR Decision Support System using Machine Learning & MLOps


![Python](https://img.shields.io/badge/Python-3.10+-blue)
![Machine Learning](https://img.shields.io/badge/Machine-Learning-orange)
![MLflow](https://img.shields.io/badge/MLflow-MLOps-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-API-green)
![NiceGUI](https://img.shields.io/badge/UI-NiceGUI-purple)


---

# 📌 Overview

Employee Attrition Prediction System is an AI-powered HR analytics platform designed to predict whether an employee is likely to leave the company.

The system uses Machine Learning models to analyze employee information and provide:

- Employee leaving prediction.
- Probability score.
- Risk level classification.
- Visual analytics.
- Model performance tracking.
- Explainable insights.

The project follows a complete MLOps workflow by integrating:

- Machine Learning Pipeline.
- MLflow Experiment Tracking.
- MLflow Model Registry.
- FastAPI Backend.
- NiceGUI Professional Dashboard.


---

# 🎯 Project Goal

Employee turnover is one of the biggest challenges for organizations.

The goal of this project is to help HR departments:

- Identify high-risk employees early.
- Understand factors affecting employee retention.
- Support data-driven decisions.
- Reduce unexpected employee loss.


The system transforms raw employee data into actionable insights.


---

# 🏗️ System Architecture
            Employee Data

                   |
                   |

          Data Preprocessing

                   |
                   |

          Machine Learning Pipeline

                   |
    --------------------------------
    |                              |
    Random Forest                 MLflow Tracking
    |                              |
    |                              |
    Prediction API              Model Registry
    |
    |
    FastAPI Backend
    |
    |
    NiceGUI Dashboard
    |
    |
    HR Decision Support

---

# 🚀 Features


## 🤖 Machine Learning

- Random Forest Classifier.
- Feature preprocessing pipeline.
- Numerical feature scaling.
- Categorical feature encoding.
- Hyperparameter optimization using GridSearchCV.


---

## 📊 Prediction System

The system predicts:
Will Stay
or
Will Leave

with probability:
Example:
Prediction:
Will Leave

Risk:
High

Probability:
82.5%

---

# 📈 Analytics Dashboard


The dashboard provides:

## Risk Gauge

Displays employee attrition probability.


## Employee Profile Chart

Visualizes:

- Income level.
- Experience.
- Satisfaction.
- Work-life balance.
- Career growth.


## Factor Analysis

Shows the most influential features affecting the model decision.


---

# ⚙️ MLOps Implementation


## MLflow Integration


MLflow is used for:

### Experiment Tracking

Tracking:

- Parameters.
- Metrics.
- Model versions.


Example:
Experiment:
Employee Attrition

Metrics:

Accuracy
Precision
Recall
F1 Score

---

## Model Registry


The trained model is registered in MLflow:

    Employee_Attrition_Model
    |
    |
    version 1

Benefits:

- Version control.
- Model deployment management.
- Reproducibility.


---

# 🧠 Machine Learning Pipeline

The model workflow:

    Dataset

    |

    Cleaning

    |

    Feature Separation

    |

    Preprocessing

    |

    ColumnTransformer

    |

    Random Forest

    |

    Evaluation

    |

    MLflow Logging

    |

    Model Saving

---

# 🛠️ Technologies Used


## Programming

- Python


## Machine Learning

- Scikit-learn
- Pandas
- NumPy


## MLOps

- MLflow
- Joblib


## Backend

- FastAPI


## Frontend

- NiceGUI
- Plotly


## Development

- Git
- GitHub
- VS Code



---

# 📂 Project Structure
Employee-Attrition-AI/

│
├── app/
│   │
│   ├── predictor.py
│   ├── ui.py
│   ├── charts.py
│   |-- __init__
|   |-- dashboard.py
│
├── data/
│   └── employee_dataset.csv
│
│
├── models/
│   └── employee_attrition.pkl
│
│
├── train.py
│
├── run.py
│
├── requirements.txt
│
├── README.md
│
└── mlflow.db


---

# 📌 File Description


## train.py

Responsible for:

- Loading dataset.
- Building ML pipeline.
- Training model.
- Hyperparameter tuning.
- Logging results to MLflow.
- Saving trained model.


---

## predictor.py

Responsible for:

- Loading trained model.
- Receiving employee data.
- Running prediction.
- Returning result.


Example:


```python
{
"prediction":"Will Leave",
"probability":0.82
}

ui.py

Responsible for:

Building the AI dashboard.
User inputs.
Prediction interaction.
Visualization.

⸻

charts.py

Contains:

Gauge charts.
Employee profile charts.
Feature importance charts.

⸻

⚡ Installation

Clone repository:
    https://github.com/RayanShaiaa-cmd/HR-Attraction-Predictor.git

Go to project:
    cd HR Model

⸻

▶️ Running The Project

1. Start MLflow Server:
    mlflow server --backend-store-uri sqlite:///mlflow.db --default-artifact-root ./mlruns --host 127.0.0.1 --port 5000
Open :
    http://localhost:5000

⸻

2. Train Model:
    python run train.py

The model will be:

Saved locally.
Registered in MLflow.

⸻

3. Run Application:
    python run.py

Open:
    http://localhost:8080

📊 Model Evaluation

The model is evaluated using:

Accuracy

Measures overall correctness.

Precision

Measures correctness of positive predictions.

Recall

Measures how many leaving employees were detected.

F1 Score

Balances precision and recall.

⸻

🔐 Production Considerations

For real deployment:

Add authentication.
Deploy FastAPI using Docker.
Use PostgreSQL for MLflow backend.
Use cloud storage for artifacts.
Add CI/CD pipeline.
Monitor model drift.

⸻

🧩 Challenges Solved

Feature mismatch problem

Problem:

Prediction failed because input columns did not match training columns.

Solution:

Used the same preprocessing pipeline during training and inference.

⸻

Model versioning

Problem:

Updating models manually is risky.

Solution:

Integrated MLflow Model Registry.

⸻

Explainability

Problem:

Prediction alone is not enough.

Solution:

Added visualization and feature importance analysis.

⸻

🔮 Future Improvements

SHAP Explainable AI integration.
Real-time employee monitoring.
Docker deployment.
Kubernetes deployment.
Cloud ML deployment.
Automated retraining pipeline.
CI/CD with GitHub Actions.

⸻

👨‍💻 Author

AI Engineer / Machine Learning Developer

⸻

⭐ If you find this project useful

Give it a star ⭐ and feel free to contribute.