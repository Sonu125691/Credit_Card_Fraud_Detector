import streamlit as st
import pickle
import pandas as pd


with open("scaler.pkl", "rb") as file:
   scaler = pickle.load(file)

with open("model.pkl", "rb") as file:
   model = pickle.load(file)


st.sidebar.header("About this App")
st.sidebar.info("""
This app predicts whether a credit card transaction is fraudulent or legitimate.
It uses a machine learning model trained on historical transaction data to help prevent financial fraud. 
Several models were tested, including Logistic Regression, Support Vector Classifier, Decision Tree, Random Forest, XGBoost, and Gaussian Naive Bayes. 
The **XGBoost model** performed high F1 score, so it has been selected as the final model. 
The app is designed to be simple and user-friendly: just provide the transaction details, and it will instantly tell you whether it is **Fraudulent** or **Legitimate**.
""")

st.title("Credit Card Fraud Detector")
st.subheader("""  
             Please enter the transaction details
             """)
    
V_columns = ["V1","V2","V3","V4","V5","V6","V7","V8",
             "V9","V10","V11","V12","V13","V14","V15","V16","V17","V18",
             "V19","V20","V21","V22","V23","V24","V25","V26","V27","V28"]

input_dict = {}

for v in V_columns:
    value = st.number_input(v, value= 1.00, format="%.6f")
    input_dict[v] = value

amount = st.number_input("Amount", 0, 100000, 100)
input_dict["Amount"] = amount
                    
if st.button("Predict"):
    user_df = pd.DataFrame([input_dict])
    user_df["Amount"] = scaler.transform(user_df[["Amount"]])
    prediction = model.predict(user_df)

    if prediction[0] == 1:
       st.error("⚠️ This Transaction is likely FRAUDULENT")
    else:
       st.success("✅ This Transaction appears LEGITIMATE.")