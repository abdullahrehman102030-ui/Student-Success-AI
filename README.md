
# Student Success AI

Student Success AI is a Python-based academic analytics application designed to analyze student performance, identify students who may be academically at risk, and provide personalized recommendations.

The project combines data analysis, rule-based risk detection, data visualization, PDF reporting, and an experimental machine learning model.

## Features

- **CSV Data Upload:** Upload student academic records for analysis.
- **Academic Dashboard:** View student statistics and performance metrics.
- **Data Visualization:** Explore student scores, attendance, and score distributions through interactive charts.
- **Academic Risk Detection:** Identify students at risk based on attendance, academic scores, and assignment completion.
- **Personalized Recommendations:** Generate suggestions to help students improve their academic performance.
- **PDF Reports:** Generate and download student performance reports.
- **Student Search and Filtering:** Search students and filter them by academic risk status.
- **Machine Learning Prediction:** Estimate students' final grades using a Random Forest Regression model.

## Technologies Used

- Python
- Streamlit
- Pandas
- NumPy
- Plotly
- Scikit-learn
- Joblib
- ReportLab

## Machine Learning

The project uses a Random Forest Regression model trained on the UCI Student Performance dataset.

The model predicts students' final grades using academic, demographic, and social features.

The model is experimental and its predictions should not be considered guaranteed academic outcomes. Its training dataset represents students from Portuguese schools and has not been validated for Pakistani students.

## Project Structure

```text
Student success AI/
│
├── data/
│   ├── sample_students.csv
│   ├── student-mat.csv
│   └── student-por.csv
│
├── app.py
├── train_model.py
├── predict.py
├── student_performance_model.pkl
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation and Setup

1. Clone or download the project.
2. Open the project folder in the terminal.
3. Create a virtual environment:

```bash
python -m venv venv
```

4. Activate the virtual environment on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

5. Install the required libraries:

```bash
pip install -r requirements.txt
```

6. Run the application:

```bash
streamlit run app.py
```

## Training the Machine Learning Model

To retrain the model using the Mathematics dataset, run:

```bash
python train_model.py
```

This generates the updated `student_performance_model.pkl` file.

## Sample Dataset

Use `sample_students.csv` to test the main dashboard. The UCI dataset files are used for machine learning model training and are not intended for direct upload to the dashboard.

## Project Purpose

The purpose of Student Success AI is to demonstrate how data analysis, visualization, rule-based classification, and machine learning can be combined to support academic performance monitoring and student improvement.
