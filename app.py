from flask import Flask, render_template, request
import pandas as pd
import pickle
import mysql.connector
import os

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Tejas@123",
    database="loan_db"
)

cursor = db.cursor()


app = Flask(__name__)

# Load models
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

with open(os.path.join(BASE_DIR, "pipe1.pkl"), "rb") as f:
    loan_approval_pipeline = pickle.load(f)

with open(os.path.join(BASE_DIR, "pipe2.pkl"), "rb") as f:
    loan_amount_pipeline = pickle.load(f)

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():

    age = int(request.form["age"])
    gender = request.form["gender"]
    marital_status = request.form["marital_status"]
    annual_income = float(request.form["annual_income"])
    credit_score = int(request.form["credit_score"])
    num_dependents = int(request.form["num_dependents"])
    existing_loans_count = int(request.form["existing_loans_count"])
    employment_status = request.form["employment_status"]

    input_data = pd.DataFrame({
        "age":[age],
        "gender":[gender],
        "marital_status":[marital_status],
        "annual_income":[annual_income],
        "credit_score":[credit_score],
        "num_dependents":[num_dependents],
        "existing_loans_count":[existing_loans_count],
        "employment_status":[employment_status]
    })

    approval = loan_approval_pipeline.predict(input_data)

    if approval[0] == 1:

        input_data["loan_approved"] = 1
        amount = loan_amount_pipeline.predict(input_data)

        result = f"Loan Approved! Predicted Loan Amount: ₹ {round(amount[0],2)}"

    else:

        amount = [None]
        result = "Loan Rejected"

    query = """
    INSERT INTO loan_applications
    (age, gender, marital_status, annual_income, credit_score,
    num_dependents, existing_loans_count, employment_status,
    loan_approved, predicted_amount)
    VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
    """

    values = (
        int(age),
        gender,
        marital_status,
        float(annual_income),
        int(credit_score),
        int(num_dependents),
        int(existing_loans_count),
        employment_status,
        int(approval[0]),  
        float(amount[0]) if approval[0] == 1 else None
        )

    cursor.execute(query, values)
    db.commit()

    return render_template("index.html", prediction=result)

   
if __name__ == "__main__":
    app.run(debug=True)




