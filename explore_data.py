
import pandas as pd
from sklearn.datasets import load_iris

# Load the built-in Iris dataset
iris = load_iris()

# Convert the flower measurements into a table
df = pd.DataFrame(
    iris.data,
    columns=iris.feature_names
)

# Add the actual species names
df["species"] = [
    iris.target_names[i] for i in iris.target
]

# Display the first five records
print(df.head())

# Display the total number of rows and columns
print("\nDataset shape:", df.shape)

import pandas as pd
from sklearn.datasets import load_iris

# Load the built-in Iris dataset
iris = load_iris()

# Convert the flower measurements into a table
df = pd.DataFrame(
    iris.data,
    columns=iris.feature_names
)

# Add the actual species names
df["species"] = [
    iris.target_names[i] for i in iris.target
]

# Display the first five records
print(df.head())

# Display the total number of rows and columns
print("\nDataset shape:", df.shape)

# Display the number of samples belonging to each species
print("\nSpecies distribution:")
print(df["species"].value_counts())

# Display basic statistical information
print("\nStatistical summary:")
print(df.describe())

# Check whether the dataset contains missing values
print("\nMissing values:")
print(df.isnull().sum())

# --------------------------------
# EXPLORATORY DATA ANALYSIS (EDA)
# --------------------------------

# 1. Count flowers belonging to each species
print("\nSpecies Distribution:")
print(df["species"].value_counts())

# 2. Display statistical information
print("\nStatistical Summary:")
print(df.describe())

# 3. Check for missing values
print("\nMissing Values:")
print(df.isnull().sum())
