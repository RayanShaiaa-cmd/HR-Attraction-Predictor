import matplotlib.pyplot as plt

from sklearn.metrics import accuracy_score
from sklearn.metrics import confusion_matrix
from sklearn.metrics import ConfusionMatrixDisplay
from sklearn.metrics import f1_score
from sklearn.metrics import precision_score
from sklearn.metrics import recall_score
from sklearn.metrics import roc_auc_score


def evaluate_model(model, X_test, y_test):

    predictions = model.predict(X_test)

    probabilities = model.predict_proba(X_test)[:, 1]

    metrics = {

        "accuracy": accuracy_score(y_test, predictions),

        "precision": precision_score(y_test, predictions),

        "recall": recall_score(y_test, predictions),

        "f1_score": f1_score(y_test, predictions),

        "roc_auc": roc_auc_score(y_test, probabilities)

    }

    return metrics


def save_confusion_matrix(model, X_test, y_test, save_path):

    predictions = model.predict(X_test)

    cm = confusion_matrix(y_test, predictions)

    disp = ConfusionMatrixDisplay(cm)

    disp.plot()

    plt.tight_layout()

    plt.savefig(save_path)

    plt.close()