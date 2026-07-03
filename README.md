# Bank Customer Churn Prediction

A machine learning project that predicts whether a banking customer is likely to leave the bank. This project uses customer profile and account information to classify customers as either staying or churning, and also assigns a churn risk band to support customer retention decisions.

## Project Purpose

Customer churn is a major business problem in banking because losing customers can reduce revenue and increase acquisition costs. This project helps identify customers who are more likely to leave so the bank can take action earlier through targeted outreach, better service, or personalized retention offers.

The goal of this project is to demonstrate a complete machine learning workflow:

- Data cleaning
- Exploratory analysis
- Feature preprocessing
- Model training
- Model comparison
- Risk band classification
- Model saving
- FastAPI deployment
- Real-time prediction testing

This project is designed as a portfolio project for data analyst, business analyst, risk analyst, and banking-related co-op roles.

## Key Features

### Customer Churn Prediction

The model predicts whether a customer is likely to:

- Stay
- Churn

The target column is `Exited`.

```text
0 = Customer stayed
1 = Customer churned
Churn Probability

The model also returns a churn probability between 0 and 1.

Example:

0.939 = 93.9% chance of churn
Risk Band Classification

The churn probability is converted into a business-friendly risk band:

Churn Probability	Risk Band
0.00 - 0.29	Low Churn Risk
0.30 - 0.59	Medium Churn Risk
0.60 - 1.00	High Churn Risk

This makes the model easier to understand for customer retention and business teams.

FastAPI Deployment

The final trained model is deployed using FastAPI. Users can enter customer details through the API documentation page and receive a real-time prediction.

The API returns:

Prediction
Churn probability
Risk band
Tech Stack
Area	Tools
Programming Language	Python
Data Processing	pandas, NumPy
Machine Learning	scikit-learn
Model Saving	joblib
API Framework	FastAPI
API Server	Uvicorn
Development	Jupyter Notebook, VS Code
Version Control	Git, GitHub
Dataset

The dataset contains banking customer information.

Main columns:

Column	Description
CreditScore	Customer credit score
Geography	Customer country
Gender	Customer gender
Age	Customer age
Tenure	Number of years with the bank
Balance	Customer account balance
NumOfProducts	Number of bank products used
HasCrCard	Whether the customer has a credit card
IsActiveMember	Whether the customer is active
EstimatedSalary	Estimated yearly salary
Exited	Churn target
Project Architecture
Raw Customer Dataset
        |
        v
Data Cleaning
        |
        v
Cleaned Dataset
        |
        v
Feature Preprocessing
        |
        |-- Numeric Scaling
        |-- Categorical Encoding
        |
        v
Model Training
        |
        |-- Logistic Regression
        |-- Random Forest
        |-- Gradient Boosting
        |
        v
Model Evaluation
        |
        v
Best Model Selection
        |
        v
Saved Model
        |
        v
FastAPI Prediction Endpoint
        |
        v
Churn Prediction + Probability + Risk Band
Folder Structure
bank-customer-churn-prediction/
│
├── app/
│   └── main.py
│
├── data/
│   ├── raw/
│   │   └── Churn_Modelling.csv
│   └── processed/
│       └── cleaned_churn_data.csv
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
Module Breakdown
src/data_cleaning.py

Loads the raw dataset, removes unnecessary columns such as customer ID, surname, and unnamed index columns, then saves the cleaned dataset.

src/train_model.py

Loads the cleaned dataset, applies preprocessing, trains the final model, evaluates performance, and saves the trained model.

src/predict.py

Loads the saved model and runs a sample customer prediction from the command line.

src/risk_bands.py

Contains the logic for converting churn probability into Low, Medium, or High Churn Risk.

app/main.py

Runs the FastAPI application and exposes the /predict endpoint for real-time churn prediction.

notebooks/churn_analysis.ipynb

Contains the notebook-based development workflow, including data loading, cleaning, model testing, and evaluation.

Models Tested

Three machine learning models were tested and compared.

Model	Accuracy	ROC-AUC	Churn Recall	Churn F1
Logistic Regression	0.81	0.7747	0.19	0.28
Random Forest	0.86	0.8522	0.46	0.58
Gradient Boosting	0.87	0.8708	0.49	0.60

The best-performing model was:

Gradient Boosting Classifier

Final performance:

Accuracy: 87%
ROC-AUC: 0.8708
Churn Recall: 0.49
Churn F1-score: 0.60

Gradient Boosting was selected because it achieved the strongest overall performance among the tested models.

How to Run Locally
1. Clone the repository
git clone <your-repository-url>
cd bank-customer-churn-prediction
2. Install dependencies
pip install -r requirements.txt
3. Add the dataset

Place the dataset file here:

data/raw/Churn_Modelling.csv

The filename must be exactly:

Churn_Modelling.csv
4. Clean the data
python src/data_cleaning.py

Expected output:

Data cleaning completed successfully.
Cleaned dataset saved to data/processed/cleaned_churn_data.csv
5. Train the model
python src/train_model.py

Expected output includes:

Confusion Matrix
Classification Report
ROC-AUC Score
Model trained and saved successfully.

The trained model is saved here:

models/churn_model.pkl
6. Run a sample prediction
cd src
python predict.py

Expected output:

Prediction: Churn
Churn Probability: 0.939
Risk Band: High Churn Risk

Return to the main project folder:

cd ..
7. Run the FastAPI app
python -m uvicorn app.main:app --reload

The API will run at:

http://127.0.0.1:8000

Open the API documentation:

http://127.0.0.1:8000/docs
API Usage

Open the FastAPI documentation page and use:

POST /predict

Click:

Try it out

Enter customer details and click:

Execute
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

Use the same format as the training data.

Valid Geography values:

France
Germany
Spain

Valid Gender values:

Male
Female

Binary fields:

HasCrCard:
1 = Yes
0 = No

IsActiveMember:
1 = Yes
0 = No

NumOfProducts should usually be:

1, 2, 3, or 4

Important: input values are case-sensitive.

Correct:

France
Female

Incorrect:

france
female
Business Value

This project helps banks identify customers who may leave. By using churn probability and risk bands, customer retention teams can focus on high-risk customers first.

Possible business actions include:

Contacting high-risk customers
Offering personalized retention plans
Improving customer engagement
Reviewing inactive customers
Creating targeted retention campaigns
Reducing customer acquisition cost by retaining existing customers
Current Limitations

The current API expects exact category values such as France, Germany, Spain, Male, and Female. Lowercase values such as france or female may cause errors unless input validation is added.

The model is trained on a sample banking dataset, so it should be treated as a portfolio project and not as a production banking model.

Future Improvements

Planned improvements include:

Add input validation for lowercase values
Add better API error messages
Add SHAP explainability
Add MLflow experiment tracking
Add feature importance charts
Add a Streamlit dashboard
Deploy the API to a cloud platform
Add automated testing
Portfolio Value

This project demonstrates practical machine learning and banking analytics skills, including:

Data cleaning
Feature preprocessing
Classification modeling
Model comparison
Evaluation using accuracy, recall, F1-score, and ROC-AUC
Risk band classification
Model saving and loading
FastAPI deployment
Real-time prediction testing

It is especially relevant for roles such as:

Data Analyst Co-op
Business Analyst Co-op
Risk Analyst Co-op
Banking Technology Co-op
Machine Learning Intern
Business Intelligence Co-op
Interview Explanation

A clear way to explain this project:

I built a banking customer churn prediction project using Python and scikit-learn. The project uses customer information such as credit score, age, balance, tenure, number of products, and active member status to predict whether a customer is likely to churn. I tested Logistic Regression, Random Forest, and Gradient Boosting models, and selected Gradient Boosting as the best model based on ROC-AUC and classification performance. I also added churn risk bands to make the output more useful for business users and deployed the final model using FastAPI for real-time predictions.

Status

Current version: Working machine learning MVP completed.

Completed features:

Data cleaning script
Jupyter notebook analysis
Logistic Regression model
Random Forest model
Gradient Boosting model
Model comparison
Saved final model
Risk band logic
Sample prediction script
FastAPI app
API testing through Swagger UI
GitHub-ready README
