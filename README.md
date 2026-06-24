# 🏠Smart Bangalore House Price Prediction

An end-to-end Machine Learning project that predicts house prices in Bangalore based on various property features such as location, total square feet, number of bedrooms, bathrooms, and balconies.

The project includes complete data preprocessing, exploratory data analysis, feature engineering, outlier detection, model building, and deployment using Streamlit.

## 📌 Project Overview

Real estate prices in Bangalore vary significantly depending on multiple factors. This project aims to build a Machine Learning model capable of estimating house prices accurately by learning patterns from historical housing data.

The final solution is deployed as an interactive web application using Streamlit.

---
🚀 Live Demo

Application:
https://smart-bangalore-house-price-predictor-bgavmpdkaqblkpmo5xgbng.streamlit.app/

GitHub Repository:
https://github.com/khushbukumari-dev/smart-bangalore-house-price-predictor

---

## 🎯 Problem Statement

Predict the price of residential properties in Bangalore using property-related features and historical housing data.

This is a **Supervised Machine Learning Regression Problem**, where the target variable is the house price.

---

## 🚀 Features

* Predict house prices based on user inputs
* Interactive and user-friendly Streamlit web application
* Real-time price estimation
* Dark-themed professional UI
* Supports multiple Bangalore locations

---

## 🛠️ Tech Stack

### Programming Language

* Python

### Libraries & Frameworks

* Pandas
* NumPy
* Scikit-learn
* Matplotlib
* Seaborn
* Streamlit
* Joblib

---

## ⚙️ Machine Learning Workflow

### 1. Data Collection

* Collected Bangalore housing dataset.

### 2. Data Preprocessing

* Handling missing values
* Removing unnecessary features
* Data cleaning

### 3. Feature Engineering

* Extracted BHK information from the size feature
* Converted total square feet values into numerical format

### 4. Outlier Detection & Removal

* Price per square foot analysis
* BHK-based outlier removal
* Bathroom outlier removal

### 5. Dimensionality Reduction

* Grouped rare locations into a single category ("other")

### 6. Feature Encoding

* Applied One-Hot Encoding on categorical features

### 7. Model Building

* Trained a Linear Regression model

### 8. Model Evaluation

* Train-Test Split
* R² Score Evaluation
* Cross Validation using ShuffleSplit

---

## 🤖 Machine Learning Algorithm Used

* Linear Regression

---

## 📈 Model Performance

| Metric                 | Score |
| ---------------------- | ----- |
| R² Score               | ~0.80 |
| Cross Validation Score | ~0.84 |

The model demonstrates good generalization capability and performs consistently across different train-test splits.

---

## 📂 Project Structure

Bangalore-House-Price-Prediction/
│
├── app.py
├── requirements.txt
├── README.md
│
├── models/
├── notebooks/
├── data/
│
├── screenshots/
│   ├── home_page.png
│   ├── prediction_result.png


## 🌐 Deployment

The application is deployed using Streamlit Cloud.

## 💡 Key Learnings

* Data Cleaning and Preprocessing
* Feature Engineering
* Outlier Detection Techniques
* Machine Learning Model Building
* Model Evaluation and Validation
* Streamlit Application Development
* Model Deployment
* Git & GitHub Workflow

## ❤️ Developed By

**Khushbu Kumari**
