# Bank Customer Churn Prediction

This project predicts whether a banking customer is likely to stay or churn using machine learning. The model uses customer details such as credit score, geography, gender, age, tenure, account balance, number of products, credit card ownership, active member status, and estimated salary. Along with the final prediction, the project also returns a churn probability and assigns a risk band as Low Churn Risk, Medium Churn Risk, or High Churn Risk.

The purpose of this project is to support customer retention in the banking domain. Banks can use churn prediction to identify customers who are more likely to leave and take early action through personalized offers, customer outreach, or improved service support.

## Tools Used

Python, pandas, scikit-learn, FastAPI, Uvicorn, joblib, and Jupyter Notebook.

## Dataset

The dataset contains banking customer information. The target column is `Exited`.

`Exited = 0` means the customer stayed.

`Exited = 1` means the customer churned.

The main input columns are `CreditScore`, `Geography`, `Gender`, `Age`, `Tenure`, `Balance`, `NumOfProducts`, `HasCrCard`, `IsActiveMember`, and `EstimatedSalary`.

## Project Structure

```text
bank-customer-churn-prediction/
│
├── app/
│   └── main.py
│
├── data/
│   ├── raw/
│   └── processed/
│
├── models/
│   └── churn_model.pkl
│
├── notebooks/
│   └── churn_analysis.ipynb
│
├── reports/
│   └── figures/
│
├── src/
│   ├── data_cleaning.py
│   ├── predict.py
│   ├── risk_bands.py
│   └── train_model.py
│
├── README.md
├── requirements.txt
└── .gitignore
How the Project Works

The project starts with the raw customer churn dataset stored in data/raw/Churn_Modelling.csv. The data_cleaning.py script removes unnecessary columns such as customer ID, surname, and unnamed index columns, then saves the cleaned dataset as data/processed/cleaned_churn_data.csv.

The train_model.py script loads the cleaned dataset, separates the input features from the target column, splits the data into training and testing sets, applies preprocessing, trains the machine learning model, evaluates the model, and saves the final trained model as models/churn_model.pkl.

The model uses preprocessing for both numeric and categorical data. Numeric columns are scaled using StandardScaler, and categorical columns such as Geography and Gender are converted into numeric format using OneHotEncoder.

Three models were tested: Logistic Regression, Random Forest, and Gradient Boosting. Gradient Boosting was selected as the best model because it gave the strongest overall performance.

Model Performance
Model	Accuracy	ROC-AUC	Churn Recall	Churn F1
Logistic Regression	0.81	0.7747	0.19	0.28
Random Forest	0.86	0.8522	0.46	0.58
Gradient Boosting	0.87	0.8708	0.49	0.60

The final selected model was Gradient Boosting Classifier with 87% accuracy and 0.8708 ROC-AUC.

Risk Band Logic

The model returns a churn probability between 0 and 1. This probability is converted into a business-friendly churn risk band.

Churn Probability	Risk Band
0.00 - 0.29	Low Churn Risk
0.30 - 0.59	Medium Churn Risk
0.60 - 1.00	High Churn Risk

For example, if a customer receives a churn probability of 0.939, the system classifies that customer as High Churn Risk.

How to Run the Project

First, install the required dependencies.

pip install -r requirements.txt

Place the dataset file inside the following folder:

data/raw/Churn_Modelling.csv

Run the data cleaning script:

python src/data_cleaning.py

Run the model training script:

python src/train_model.py

Run a sample prediction:

cd src
python predict.py

Return to the main project folder:

cd ..

Run the FastAPI app:

python -m uvicorn app.main:app --reload

Open the API documentation in your browser:

http://127.0.0.1:8000/docs
API Input Example
{
  "CreditScore": 550,
  "Geography": "Germany",
  "Gender": "Female",
  "Age": 58,
  "Tenure": 2,
  "Balance": 150000,
  "NumOfProducts": 1,
  "HasCrCard": 1,
  "IsActiveMember": 0,
  "EstimatedSalary": 90000
}
API Output Example
{
  "prediction": "Churn",
  "churn_probability": 0.939,
  "risk_band": "High Churn Risk"
}
Input Rules

Geography should be one of: France, Germany, or Spain.

Gender should be either Male or Female.

HasCrCard should be 1 for Yes and 0 for No.

IsActiveMember should be 1 for Yes and 0 for No.

NumOfProducts should usually be 1, 2, 3, or 4.

Input values are case-sensitive. For example, use France instead of france, and use Female instead of female.

Business Value

This project helps banks identify customers who may leave. By using churn probability and risk bands, banking teams can focus on high-risk customers and take retention actions earlier. This can support customer outreach, targeted offers, and better customer relationship management.

Key Skills Demonstrated

This project demonstrates data cleaning, supervised machine learning, classification model evaluation, preprocessing pipelines, model saving with joblib, business risk banding, and API deployment using FastAPI.

Resume Bullets

Developed a banking customer churn prediction system using Python, pandas, scikit-learn, and FastAPI to identify high-risk customers based on credit score, age, tenure, balance, product usage, and activity status.

Compared Logistic Regression, Random Forest, and Gradient Boosting models, achieving 87% accuracy and 0.8708 ROC-AUC with churn risk bands to support customer retention strategy.