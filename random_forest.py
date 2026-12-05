
import pandas as pd
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

# Step 1: Load the Iris dataset
iris = load_iris()

# Step 2: Create a DataFrame
df = pd.DataFrame(
    iris.data,
    columns=iris.feature_names
)

# Step 3: Add species names
df["species"] = [
    iris.target_names[i] for i in iris.target
]

# Step 4: Separate features and target
X = df.drop("species", axis=1)
y = df["species"]

# Step 5: Split the dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# Step 6: Create Random Forest model
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

# Step 7: Train the model
model.fit(X_train, y_train)

# Step 8: Predict flower species
y_pred = model.predict(X_test)

# Step 9: Evaluate the model
accuracy = accuracy_score(y_test, y_pred)

print("Random Forest Model Results")
print("----------------------------")
print("Accuracy:", accuracy * 100, "%")

print("\nClassification Report:")
print(classification_report(y_test, y_pred))

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred))

print("\nRandom Forest training completed successfully!")
