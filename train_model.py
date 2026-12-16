
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score


# -----------------------------------------
# 1. LOAD DATASET
# -----------------------------------------

data = pd.read_csv(
    "data/student-mat.csv",
    sep=";"
)

print("Dataset loaded successfully!")
print("Dataset shape:", data.shape)


# -----------------------------------------
# 2. DEFINE FEATURES AND TARGET
# -----------------------------------------

# G3 is the final grade we want to predict.
X = data.drop(columns=["G3"])

y = data["G3"]


# Identify numerical and categorical columns
numeric_features = X.select_dtypes(
    include=["int64", "float64"]
).columns.tolist()

categorical_features = X.select_dtypes(
    include=["object"]
).columns.tolist()


# -----------------------------------------
# 3. PREPARE DATA
# -----------------------------------------

preprocessor = ColumnTransformer(
    transformers=[
        (
            "categorical",
            OneHotEncoder(handle_unknown="ignore"),
            categorical_features
        )
    ],
    remainder="passthrough"
)


# -----------------------------------------
# 4. CREATE MACHINE LEARNING MODEL
# -----------------------------------------

model = Pipeline(
    steps=[
        ("preprocessor", preprocessor),
        (
            "regressor",
            RandomForestRegressor(
                n_estimators=200,
                random_state=42
            )
        )
    ]
)


# -----------------------------------------
# 5. SPLIT DATA INTO TRAINING AND TESTING
# -----------------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)


# -----------------------------------------
# 6. TRAIN THE MODEL
# -----------------------------------------

print("\nTraining machine learning model...")

model.fit(X_train, y_train)

print("Model training completed!")


# -----------------------------------------
# 7. MAKE PREDICTIONS
# -----------------------------------------

predictions = model.predict(X_test)


# -----------------------------------------
# 8. EVALUATE MODEL PERFORMANCE
# -----------------------------------------

mae = mean_absolute_error(
    y_test,
    predictions
)

mse = mean_squared_error(
    y_test,
    predictions
)

rmse = mse ** 0.5

r2 = r2_score(
    y_test,
    predictions
)


print("\nMODEL PERFORMANCE")
print("-------------------------")

print(f"Mean Absolute Error: {mae:.2f}")
print(f"Root Mean Squared Error: {rmse:.2f}")
print(f"R2 Score: {r2:.2f}")


# -----------------------------------------
# 9. SAVE TRAINED MODEL
# -----------------------------------------

joblib.dump(
    model,
    "student_performance_model.pkl"
)

print("\nTrained model saved successfully!")

print("\nMachine Learning Process Completed!")
