
import joblib
import pandas as pd

# Load the trained machine learning model
model = joblib.load("student_performance_model.pkl")


def predict_student_performance(student_data):

    # Convert student information into a DataFrame
    student_df = pd.DataFrame([student_data])

    # Generate final grade prediction
    prediction = model.predict(student_df)[0]

    # Keep predicted grade between 0 and 20
    prediction = max(0, min(20, prediction))

    return round(float(prediction), 2)
