import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from xgboost import XGBRegressor
from sklearn.metrics import mean_squared_error, r2_score
import tkinter as tk
from tkinter import messagebox
from sklearn.preprocessing import StandardScaler

# Load data (Updated Paths)
config_df = pd.read_csv(r"D:\Processed Data\config.csv")
price_history_df = pd.read_csv(r"D:\Processed Data\price_history.csv")
products_df = pd.read_csv(r"D:\Processed Data\products.csv")
tracking_df = pd.read_csv(r"D:\Processed Data\tracking.csv")

# Data Preprocessing
def preprocess_data():
    # Merge the dataframes (using products and price history)
    data = pd.merge(price_history_df, products_df, on='product_id', how='left')

    # Handle missing values (mean for numerical columns)
    data.fillna(data.select_dtypes(include=[np.number]).mean(), inplace=True)

    # Encode categorical columns
    data = pd.get_dummies(data, drop_first=True)

    # Normalize/Scale numerical columns
    numerical_cols = data.select_dtypes(include=[np.number]).columns
    scaler = StandardScaler()
    data[numerical_cols] = scaler.fit_transform(data[numerical_cols])

    return data

processed_data = preprocess_data()

# EDA
def perform_eda():
    # Summary
    print(processed_data.describe())

    # Histograms
    processed_data.hist(figsize=(10, 8))
    plt.tight_layout()
    plt.show()

    # Boxplot
    plt.figure(figsize=(10, 8))
    sns.boxplot(data=processed_data)
    plt.tight_layout()
    plt.show()

    # Correlation heatmap
    plt.figure(figsize=(12, 10))
    sns.heatmap(processed_data.corr(), annot=True, cmap='coolwarm', fmt='.2f')
    plt.tight_layout()
    plt.show()

perform_eda()

# Features and target
X = processed_data.drop('price', axis=1)
y = processed_data['price']

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Models
models = {
    'Linear Regression': LinearRegression(),
    'Decision Tree': DecisionTreeRegressor(),
    'Random Forest': RandomForestRegressor(),
    'Gradient Boosting': GradientBoostingRegressor(),
    'XGBoost': XGBRegressor()
}

# Train and evaluate
model_results = {}
for model_name, model in models.items():
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)
    mse = mean_squared_error(y_test, y_pred)
    r2 = r2_score(y_test, y_pred)
    model_results[model_name] = {'MSE': mse, 'R2': r2}

    print(f"{model_name} Results:")
    print(f"Mean Squared Error: {mse}")
    print(f"R^2 Score: {r2}")
    print("-" * 50)

# GUI Display
def display_gui(results):
    root = tk.Tk()
    root.title("Model Results")

    message = "Model Evaluation Results:\n"
    for model_name, result in results.items():
        message += f"{model_name} - MSE: {result['MSE']:.2f}, R^2: {result['R2']:.2f}\n"

    label = tk.Label(root, text=message, font=('Helvetica', 12))
    label.pack(padx=20, pady=20)

    button = tk.Button(root, text="Close", command=root.quit, font=('Helvetica', 12))
    button.pack(padx=10, pady=10)

    root.mainloop()

display_gui(model_results)
