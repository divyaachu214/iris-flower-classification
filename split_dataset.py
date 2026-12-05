
import pandas as pd
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split

# Step 1: Load the Iris dataset
iris = load_iris()

# Step 2: Convert dataset into a DataFrame
df = pd.DataFrame(
    iris.data,
    columns=iris.feature_names
)

# Step 3: Add flower species names
df["species"] = [
    iris.target_names[i] for i in iris.target
]

# Step 4: Separate input features (X) and target (y)
X = df.drop("species", axis=1)
y = df["species"]

# Step 5: Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# Step 6: Display the results
print("Original dataset:", df.shape)

print("\nTraining features:", X_train.shape)
print("Testing features:", X_test.shape)

print("\nTraining target:", y_train.shape)
print("Testing target:", y_test.shape)

print("\nData splitting completed successfully!")
