import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report
import pickle

def train_logistic_regression(X_train, y_train):
    model = LogisticRegression(max_iter=1000)
    model.fit(X_train, y_train)
    return model

def evaluate_model(model, X_test, y_test):
    y_pred = model.predict(X_test)
    metrics = {
        "accuracy": accuracy_score(y_test, y_pred),
        "confusion_matrix": confusion_matrix(y_test, y_pred),
        "classification_report": classification_report(y_test, y_pred, output_dict=False, zero_division=0)
    }
    return metrics

def predict_loan_approval(new_applicant, model):
    input_df = pd.DataFrame([new_applicant])
    prediction = model.predict(input_df)[0]
    return "Approved" if prediction == 1 else "Not Approved"

if __name__ == '__main__':
    from sklearn.model_selection import train_test_split
    from sklearn.preprocessing import LabelEncoder, MinMaxScaler
    from sklearn.impute import SimpleImputer

    df = pd.read_csv('model/loan_approval_dataset.csv')

    numerical_cols = df.select_dtypes(include=['int64', 'float64']).columns.tolist()
    categorical_cols = df.select_dtypes(include=['object']).columns.tolist()

    df[numerical_cols] = SimpleImputer(strategy='mean').fit_transform(df[numerical_cols])
    df[categorical_cols] = SimpleImputer(strategy='most_frequent').fit_transform(df[categorical_cols])

    le = LabelEncoder()
    for col in categorical_cols:
        df[col] = le.fit_transform(df[col])

    df[numerical_cols] = MinMaxScaler().fit_transform(df[numerical_cols])

    y = df['loan_status']
    X = df.drop(columns=['loan_id', 'loan_status'])

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # Train model
    model = train_logistic_regression(X_train, y_train)

    # SAVE MODEL HERE (Pickle)
    pickle.dump(model, open("loan_model.pkl", "wb"))
    print(">> Model saved as loan_model.pkl")

    # Evaluation
    print("Target distribution:\n", y.value_counts())
    results = evaluate_model(model, X_test, y_test)
    print("Accuracy:", results['accuracy'])