# 💳 Credit Card Fraud Detection using Machine Learning, Deep Learning & Explainable AI

An end-to-end Credit Card Fraud Detection System built using Machine Learning, Deep Learning and Explainable AI. The project provides an interactive Streamlit dashboard for fraud prediction, model comparison, feature importance analysis, SHAP-based explainability and dataset exploration.

---

## Overview

Credit card fraud is a highly imbalanced binary classification problem where fraudulent transactions represent only a tiny fraction of all transactions.

This project demonstrates the complete machine learning workflow:

- Data preprocessing
- Exploratory Data Analysis (EDA)
- Feature engineering
- Multiple ML & DL models
- Model evaluation
- Explainable AI (SHAP)
- Interactive Streamlit deployment

The final deployed model is **Random Forest**, selected after comparing multiple machine learning and deep learning approaches.

---

## Dataset

**European Credit Card Transactions Dataset**

- Total Transactions: **284,807**
- Fraudulent Transactions: **492**
- Legitimate Transactions: **284,315**
- Fraud Rate: **0.172%**

Features:

- V1–V28 : PCA-transformed anonymous features
- Time : Seconds elapsed since first transaction
- Amount : Transaction amount
- Class : Target variable (0 = Legitimate, 1 = Fraud)

---

## Machine Learning & Deep Learning Models

The project compares multiple approaches before selecting the final model.

### Machine Learning

- Logistic Regression
- Decision Tree
- Random Forest ⭐ (Final Model)
- XGBoost
- Naive Bayes

### Deep Learning

- Artificial Neural Network (ANN)
- Autoencoder

---

## Explainable AI

The project integrates Explainable AI to make predictions transparent.

Features include:

- SHAP Explainability
- Feature Importance Analysis
- Prediction Confidence
- Probability Visualization
- Decision Interpretation

---

## Dashboard Features

### Home Dashboard

Overview of the entire fraud detection pipeline.

### Single Prediction

Predict whether an individual transaction is fraudulent.

Features:

- Manual transaction entry
- Sample legitimate transaction
- Sample fraudulent transaction
- Fraud probability
- Confidence score
- Decision explanation

### Batch Prediction

Upload CSV files containing multiple transactions.

Features:

- Bulk prediction
- Fraud detection
- Downloadable prediction results
- Summary statistics

### Model Comparison

Compare multiple machine learning and deep learning models using:

- Accuracy
- Precision
- Recall
- F1 Score
- ROC-AUC

Interactive visualizations are included.

### Feature Importance

Visualizes the most influential features learned by the Random Forest model.

### SHAP Explainability

Explains why an individual prediction was made using SHAP values.

### Dataset Analysis

Comprehensive exploratory data analysis including:

- Class distribution
- Transaction amount analysis
- Time analysis
- Statistical summary
- Correlation heatmap
- Dataset quality checks

---

## Technologies Used

### Programming

- Python

### Machine Learning

- Scikit-learn
- XGBoost

### Deep Learning

- TensorFlow
- Keras
- Autoencoder

### Explainability

- SHAP

### Data Analysis

- Pandas
- NumPy

### Visualization

- Plotly
- Matplotlib

### Deployment

- Streamlit

---

## Project Structure

```
Credit_Card_Fraud_Detection/
│
├── app.py
├── pages/
├── assets/
├── models/
├── notebooks/
├── utils/
├── data/
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Installation

Clone the repository

```bash
git clone https://github.com/raghavnim/Credit_Card_Fraud_Detection.git
```

Move into the project

```bash
cd Credit_Card_Fraud_Detection
```

Create virtual environment

```bash
python -m venv venv
```

Activate virtual environment

Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the application

```bash
streamlit run app.py
```

---

## Project Highlights

- End-to-End Machine Learning Pipeline
- Deep Learning Integration
- Explainable AI using SHAP
- Interactive Streamlit Dashboard
- Dataset Exploration
- Batch Prediction
- Feature Importance
- Professional User Interface
- Model Comparison
- Random Forest Final Model

---

## Future Improvements

Possible future enhancements include:

- Real-time API deployment
- Docker containerization
- Cloud deployment
- User authentication
- Model monitoring
- Continuous model retraining

---

## Developer

**Raghav Nimgaonkar**

Computer Science Engineering Student

Visvesvaraya National Institute of Technology (VNIT), Nagpur

GitHub:
https://github.com/raghavnim

LinkedIn:
https://www.linkedin.com/in/raghavnim/

Email:
raghavnimgaonkar2010@gmail.com

---

## License

This project is intended for educational, research and portfolio purposes.