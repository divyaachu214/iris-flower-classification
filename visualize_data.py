
import os
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import load_iris

# Create outputs folder if it does not exist
os.makedirs("outputs", exist_ok=True)

# Load dataset
iris = load_iris()
df = pd.DataFrame(iris.data, columns=iris.feature_names)
df["species"] = [iris.target_names[i] for i in iris.target]

sns.set_style("whitegrid")

# Graph 1: Scatter plot
plt.figure(figsize=(8, 5))
sns.scatterplot(data=df, x="petal length (cm)",
                y="petal width (cm)", hue="species")
plt.title("Petal Length vs Petal Width")
plt.tight_layout()
plt.savefig("outputs/petal_scatter.png")
plt.close()

# Graph 2: Histogram
plt.figure(figsize=(8, 5))
sns.histplot(data=df, x="sepal length (cm)",
             hue="species", kde=True)
plt.title("Sepal Length Distribution")
plt.tight_layout()
plt.savefig("outputs/sepal_histogram.png")
plt.close()

# Graph 3: Box plot
plt.figure(figsize=(8, 5))
sns.boxplot(data=df, x="species", y="petal length (cm)")
plt.title("Petal Length by Species")
plt.tight_layout()
plt.savefig("outputs/petal_boxplot.png")
plt.close()

print("SUCCESS! All 3 graphs have been saved.")
