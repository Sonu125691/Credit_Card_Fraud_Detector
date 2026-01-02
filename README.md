# 💳 Credit Card Fraud Detection

A Machine Learning classification project focused on detecting fraudulent credit card transactions from highly imbalanced data.  
The project covers exploratory data analysis, preprocessing, model comparison, evaluation using appropriate metrics, and an interactive Streamlit-based user interface.

---

## 📌 Problem Statement

Credit card fraud detection is a critical task due to the highly imbalanced nature of transaction data, where fraudulent transactions are extremely rare.  
This project aims to build an accurate classification model that can identify fraudulent transactions while maintaining a strong balance between **precision and recall**, and provide an easy-to-use Streamlit interface for interaction.

---

## 📊 Dataset

- The dataset contains **284,807 records** with **30 input features** and **1 target label**.
- Target variable: **Class**
  - `0`: Legitimate transaction  
  - `1`: Fraudulent transaction

### Class Distribution (Highly Imbalanced)

- Legitimate transactions `0`: **99.83%**
- Fraudulent transactions `1`: **0.17%**

---

### Columns
- `Time` – Time elapsed between transactions
- `V1` to `V28` – PCA-transformed features
- `Amount` – Transaction amount
- `Class` – Target label (fraud / non-fraud)

---

## 🔄 Project Workflow

### 1. Train–Test Split
- Dataset split into training and testing sets
- **EDA performed only on training data** to avoid data leakage

---

### 2. Exploratory Data Analysis (EDA)
- Analysis of class distribution to understand data imbalance
- Distribution analysis of numerical features
- Relationship between features and the target label (`Class`)

---

### 3. Data Preprocessing
- Removed the `Time` column as it was not relevant for prediction
- **Standard Scaling**
  - Applied only to the `Amount` column
- No scaling applied to `V1–V28` as they are PCA-transformed features

---

### 4. Model Training
The following classification models were trained and evaluated:

- Logistic Regression
- Support Vector Machine (SVM)
- Decision Tree Classifier
- Random Forest Classifier
- XGBoost Classifier
- Gaussian Naive Bayes

For each model:
- Hyperparameters were manually tuned
- Performance evaluated using **F1-score, Precision, and Recall**, considering class imbalance

---

### 5. Model Evaluation

Due to the highly imbalanced dataset, **F1-score, Precision, and Recall** were prioritized over accuracy.

After comparison, **XGBoost Classifier** achieved the best overall performance.

#### XGBoost Performance Metrics (Fraudulent Class)

- **F1 Score (Train Data):** 0.9056603773584906
- **F1 Score (Test Data):** 0.9042553191489362
- **Precision (Test Data):** 0.94
- **Recall (Test Data):** 0.87

---

### 6. Final Model
- XGBoost Classifier was selected as the final model
- The model was retrained on the **full dataset** using the same optimized hyperparameters
- The trained model, along with the scaler, was saved using **pickle** for use within the Streamlit application

---

## 🖥️ Streamlit User Interface
- An interactive Streamlit-based user interface was developed
- Users can input transaction details
- The application predicts whether the transaction is **fraudulent or legitimate**

---

## 🛠️ Tech Stack
- **Programming Language:** Python
- **Libraries & Tools:**
  - Pandas
  - Scikit-learn
  - XGBoost
  - Matplotlib
  - Seaborn
  - Streamlit
