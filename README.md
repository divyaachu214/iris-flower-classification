# 🌸 Iris Flower Species Classification Using Machine Learning

## 📌 Project Overview

The **Iris Flower Species Classification** project is a Machine Learning-based classification system that predicts the species of an Iris flower based on its physical measurements.

The project uses the famous Iris dataset, which contains measurements of three different Iris flower species:

- Iris Setosa
- Iris Versicolor
- Iris Virginica

The main objective of this project is to develop and evaluate Machine Learning classification models that can accurately identify the species of an Iris flower using four important features:

1. Sepal Length (cm)
2. Sepal Width (cm)
3. Petal Length (cm)
4. Petal Width (cm)

A Streamlit web application is also developed to allow users to enter flower measurements and receive predictions interactively.

---

## 🎯 Project Objectives

The major objectives of this project are:

- To understand and explore a real-world dataset.
- To perform Exploratory Data Analysis (EDA).
- To identify patterns and relationships between flower measurements.
- To visualize the dataset using different graphical techniques.
- To preprocess and split the dataset into training and testing sets.
- To build Machine Learning classification models.
- To compare the performance of different classification algorithms.
- To evaluate the models using classification metrics.
- To save the trained Machine Learning model.
- To develop an interactive web application using Streamlit.

---

## 📊 Dataset Description

This project uses the **Iris dataset**, a well-known dataset in Machine Learning and statistical analysis.

The dataset contains:

| Dataset Information | Details |
| ------------------- | ------- |
| Total records       | 150     |
| Total features      | 4       |
| Target variable     | Species |
| Number of classes   | 3       |
| Missing values      | None    |

### Flower Species

The dataset contains three Iris flower species:

- **Setosa**
- **Versicolor**
- **Virginica**

### Input Features

| Feature      | Description                |
| ------------ | -------------------------- |
| Sepal Length | Length of the flower sepal |
| Sepal Width  | Width of the flower sepal  |
| Petal Length | Length of the flower petal |
| Petal Width  | Width of the flower petal  |

---

## 🛠️ Technologies and Libraries Used

### Programming Language

- Python

### Development Environment

- Visual Studio Code

### Libraries

| Library      | Purpose                                           |
| ------------ | ------------------------------------------------- |
| NumPy        | Numerical operations and array handling           |
| Pandas       | Data manipulation and analysis                    |
| Matplotlib   | Data visualization                                |
| Seaborn      | Statistical data visualization                    |
| Scikit-learn | Machine Learning model development and evaluation |
| Joblib       | Saving and loading trained models                 |
| Streamlit    | Developing the interactive web application        |

---

## 🔍 Project Workflow

### 1. Data Loading

The Iris dataset is loaded using Scikit-learn's built-in `load_iris()` function.

The dataset is converted into a Pandas DataFrame for easier data manipulation and analysis.

### 2. Exploratory Data Analysis (EDA)

Exploratory Data Analysis is performed to understand the dataset.

The following operations are carried out:

- Displaying the first five records.
- Checking the dataset dimensions.
- Identifying the distribution of flower species.
- Generating statistical summaries.
- Checking for missing values.

### 3. Data Visualization

Different visualization techniques are used to understand relationships and patterns in the dataset.

The following graphs are generated:

- **Scatter Plot:** Shows the relationship between petal length and petal width for different species.
- **Histogram:** Displays the distribution of sepal length.
- **Box Plot:** Compares petal length across different flower species.

The generated graphs are saved in the `outputs/` directory.

### 4. Data Preprocessing

The dataset is divided into:

- **Input Features (X):** Four flower measurements.
- **Target Variable (y):** Flower species.

The dataset is then divided into training and testing sets.

| Dataset       | Percentage | Records |
| ------------- | ---------: | ------: |
| Training Data |        80% |     120 |
| Testing Data  |        20% |      30 |

The `train_test_split()` function is used with stratification to maintain the species distribution in both sets.

### 5. Machine Learning Model Development

Two classification algorithms are implemented.

#### Logistic Regression

Logistic Regression is a supervised Machine Learning classification algorithm used to predict the category of a given input.

It learns relationships between flower measurements and their corresponding species.

#### Random Forest Classifier

Random Forest is an ensemble learning algorithm that combines multiple decision trees to make predictions.

Each decision tree produces a prediction, and the forest combines these predictions to determine the final class.

### 6. Model Evaluation

The trained models are evaluated using the testing dataset.

The following evaluatioif i copy paste is i got unneccesary allignment

n metrics are used:

- Accuracy
- Precision
- Recall
- F1-score
- Confusion Matrix

These metrics help evaluate the classification performance of each model.

### 7. Model Comparison and Saving

The performance of Logistic Regression and Random Forest is compared using test accuracy.

The model with the higher test accuracy is selected and saved using the Joblib library.

The trained model is stored as:

`models/best_iris_model.pkl`

### 8. Web Application Development

An interactive web application is developed using Streamlit.

Users can enter the following measurements:

- Sepal Length
- Sepal Width
- Petal Length
- Petal Width

After clicking the **Predict Flower Species** button, the application uses the saved Machine Learning model to predict the flower species.

The predicted species is displayed on the webpage.

---

## 📁 Project Structure

```text
IRIS_FLOWER_CLASSIFICATION/
│
├── datasets/
│
├── models/
│   └── best_iris_model.pkl
│
├── outputs/
│   ├── petal_scatter.png
│   ├── sepal_histogram.png
│   └── petal_boxplot.png
│
├── src/
│   ├── explore_data.py
│   ├── visualize_data.py
│   ├── prepare_data.py
│   ├── split_dataset.py
│   ├── train_model.py
│   ├── random_forest.py
│   ├── compare_models.py
│   └── app.py
│
├── .gitignore
├── README.md
└── requirements.txt
```

*Note: The structure above shows the intended project files. Keep only the filenames that actually exist in your repository.*

---

## ⚙️ Installation and Setup

Follow these steps to run the project locally.

### Step 1: Clone the Repository

```bash
git clone https://github.com/YOUR-USERNAME/iris-flower-classification.git
```

### Step 2: Navigate to the Project Folder

```bash
cd iris-flower-classification
```

### Step 3: Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 4: Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 5: Install Required Libraries

```bash
pip install -r requirements.txt
```

### Step 6: Run the Streamlit Application

```bash
python -m streamlit run src/app.py
```

The application will open in your default web browser.

---

## 📈 Results

The project implements and compares two Machine Learning classification algorithms:

1. Logistic Regression
2. Random Forest Classifier

Both models are trained using the Iris dataset and evaluated using a separate testing dataset.

The best-performing model is selected based on test accuracy and saved for future predictions.

The Streamlit application uses the saved model to predict the species of a flower based on user-provided measurements.

---

## 🌐 Application Features

- Simple and user-friendly interface.
- Interactive flower measurement inputs.
- Machine Learning-based species prediction.
- Instant prediction results.
- Easy-to-use web application.

---

## 🚀 Future Enhancements

The project can be improved further by implementing:

- Additional Machine Learning algorithms.
- Hyperparameter tuning for improved performance.
- More advanced data visualizations.
- Model performance comparison dashboards.
- Improved user interface and design.
- Deployment of the application on Streamlit Community Cloud.

---

## 🎓 Learning Outcomes

Through this project, I gained practical experience in:

- Python programming.
- Data cleaning and manipulation.
- Exploratory Data Analysis.
- Data visualization.
- Supervised Machine Learning.
- Classification algorithms.
- Model evaluation and comparison.
- Model serialization using Joblib.
- Building interactive applications using Streamlit.
- Organizing and managing a Machine Learning project using Git and GitHub.

---

## 👩‍💻 Author

Divya Akshaya S

Machine Learning Project

**Project Title:** Iris Flower Species Classification Using Machine Learning

---

## 📜 License

This project is created for educational and learning purposes.

