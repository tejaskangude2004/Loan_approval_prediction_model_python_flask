# Loan_approval_prediction_model_python_flask
The primary goals of this project is to find whether a customer qualified for loan approval and how much amount is allocated as loan.
# Loan Prediction System using Machine Learning & Flask

## Project Overview

The Loan Prediction System is a web-based machine learning application that predicts:

*  Whether a loan application will be Approved or Rejected
*  The estimated loan amount for approved applicants

The application is built using Python, Flask, and Scikit-learn, providing a simple and interactive interface where users can enter applicant details and receive instant predictions.

---

## Features

* Predicts loan approval status.
* Estimates loan amount for eligible applicants.
* Interactive web interface built with Flask.
* Machine learning pipelines for preprocessing and prediction.
* Handles both categorical and numerical input features.
* Fast and easy-to-use prediction system.

---

## Technologies Used

* Python
* Flask
* Scikit-learn
* Pandas
* NumPy
* HTML
* CSS

---

## Machine Learning Models

### 1. Loan Approval Prediction

* Model Type: Classification
* Output:

  * Approved
  * Rejected

### 2. Loan Amount Prediction

* Model Type: Regression
* Output:

  * Estimated loan amount

Both models are stored as serialized pipeline files (`pipe1.pkl` and `pipe2.pkl`) and loaded directly by the Flask application.

---

## Input Features

The prediction uses the following applicant information:

* Age
* Gender
* Marital Status
* Employment Status
* Annual Income
* Credit Score
* Number of Dependents
* Existing Loan Count

---

## Installation

### Clone the repository

```bash
git clone https://github.com/tejaskangude2004/Loan_approval_prediction_model_python_flask.git
```

### Navigate to the project folder

```bash
cd Loan_approval_prediction_model_python_flask
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Run the Flask application

```bash
python app.py
```

Open your browser and visit:

```
http://127.0.0.1:5000
```

---

## Workflow

1. User enters applicant details.
2. Flask receives the input.
3. Data is preprocessed using the trained pipelines.
4. Classification model predicts loan approval.
5. If approved, the regression model estimates the loan amount.
6. Results are displayed on the webpage.

---

## Future Improvements

* User authentication
* Database integration
* Loan eligibility explanation
* Prediction confidence score
* Deployment on Render or PythonAnywhere
* Responsive mobile-friendly interface

---

## Author

Tejas Kangude

Aspiring Data Analyst | Machine Learning Enthusiast | Python Developer

### Skills

* Python
* SQL
* Power BI
* Excel
* Machine Learning
* Flask
* Statistics
* Data Visualization

---

## ⭐ If you found this project useful

Please consider giving it a ⭐ on GitHub.
