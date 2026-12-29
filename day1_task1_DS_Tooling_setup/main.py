import numpy as np
import pandas as pd
import scipy
import sklearn

print("Data Science Environment Setup Successful!")

print("NumPy Version:", np.__version__)
print("Pandas Version:", pd.__version__)
print("SciPy Version:", scipy.__version__)
print("Scikit-learn Version:", sklearn.__version__)

data = {
    "Name": ["Ram", "Ravi", "Sita"],
    "Age": [21, 22, 20],
    "Marks": [85, 90, 95]
}

df = pd.DataFrame(data)

print("\nSample Dataset:")
print(df)

print("\nAverage Marks:", np.mean(df["Marks"]))