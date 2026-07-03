import pandas as pd


# Load raw data
df = pd.read_csv("data/raw/Churn_Modelling.csv")

# Remove unnamed/blank first column if it exists
df = df.loc[:, ~df.columns.str.contains("^Unnamed")]

# Remove columns not useful for prediction
columns_to_drop = ["CustomerId", "Surname"]

df = df.drop(columns=columns_to_drop, axis=1)

# Save cleaned data
df.to_csv("data/processed/cleaned_churn_data.csv", index=False)

print("Data cleaning completed successfully.")
print("Cleaned dataset saved to data/processed/cleaned_churn_data.csv")