import xgboost as xgb
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report
import joblib

def train_model(X_train, y_train):
    """Train the classification model (e.g., XGBoost)"""
    model = xgb.XGBClassifier()
    model.fit(X_train, y_train)
    return model

def evaluate_model(model, X_test, y_test):
    """Evaluate the model performance"""
    predictions = model.predict(X_test)
    accuracy = accuracy_score(y_test, predictions)
    report = classification_report(y_test, predictions)
    print(f"Accuracy: {accuracy}")
    print(f"Classification Report:\n{report}")
    return accuracy, report

def save_model(model, filename='model.joblib'):
    """Save trained model to file"""
    joblib.dump(model, filename)

def load_model(filename='model.joblib'):
    """Load a saved model"""
    return joblib.load(filename)
