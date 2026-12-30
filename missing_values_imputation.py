
import pandas as pd
import numpy as np

# Create dataset
data = {
    "Name": ["Ravi", "Priya", "Arun", "Sneha", "Rahul"],
    "Age": [22, np.nan, 25, np.nan, 28],
    "Salary": [25000, 30000, np.nan, 40000, 45000]
}

# Convert into DataFrame
df = pd.DataFrame(data)

# Display dataset
print("Original Dataset:")
print(df)

# Identify missing values
print("\nMissing Values:")
print(df.isnull().sum())
# Step 5: Calculate Standard Deviation
print("\nStandard Deviation:")
print(df[["Age", "Salary"]].std())
# Step 6: Forward Fill
forward_filled = df.ffill()
print("\nForward Fill Result:")
print(forward_filled)
# Step 7: Backward Fill
backward_filled = df.bfill()
print("\nBackward Fill Result:")
print(backward_filled)
# Step 8: Input Validation
def validate_input(df):
    if not isinstance(df, pd.DataFrame):
        print("Error: Input must be a Pandas DataFrame!")
        return False
    if df.empty:
        print("Error: Dataset is empty!")
        return False
    required_columns = ["Age", "Salary"]
    if not all(col in df.columns for col in required_columns):
        print("Error: Required columns are missing!")
        return False
    print("Input validation successful!")
    return True

if validate_input(df):
    print("Dataset is ready for processing.")
validate_input("wrong data")
# Step 10: Final Dataset Check
final_df = df.ffill().bfill()
print("\nFinal Dataset After Imputation:")
print(final_df)
print("\nRemaining Missing Values:")
print(final_df.isnull().sum())