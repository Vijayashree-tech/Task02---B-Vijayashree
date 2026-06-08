# 🌸 Iris Flower Classification using Machine Learning

## 📌 Project Overview

This project demonstrates a basic supervised machine learning classification model using the Iris Flower Dataset. The model is trained to classify iris flowers into one of three species:

* Setosa
* Versicolor
* Virginica

The project covers the complete machine learning workflow, including dataset loading, data splitting, model training, prediction, and performance evaluation.

## 🎯 Objectives

* Load and understand a dataset
* Split data into training and testing sets
* Train a classification model
* Evaluate model performance
* Predict flower species using user input

## 🛠️ Technologies Used

* Python 3
* Scikit-Learn
* Machine Learning
* Decision Tree Classifier

## 📂 Project Structure

```text
Task-2 Data Classification/
│
├── classify.py
└── README.md
```

## 📊 Dataset

The project uses the built-in Iris Dataset provided by Scikit-Learn.

Features:

* Sepal Length
* Sepal Width
* Petal Length
* Petal Width

Target Classes:

* Setosa
* Versicolor
* Virginica

## ⚙️ Installation

Install the required library:

```bash
pip install scikit-learn
```

## ▶️ Run the Project

```bash
python classify.py
```

## 🤖 Machine Learning Workflow

### 1. Load Dataset

The Iris dataset is loaded using Scikit-Learn.

### 2. Split Dataset

The data is divided into:

* Training Set (80%)
* Testing Set (20%)

### 3. Train Model

A Decision Tree Classifier is trained using the training data.

### 4. Test Model

The model predicts flower species using testing data.

### 5. Evaluate Performance

The following metrics are calculated:

#### Accuracy

Accuracy = (TP + TN) / (TP + TN + FP + FN)

#### Precision

Precision = TP / (TP + FP)

#### Recall

Recall = TP / (TP + FN)

#### F1 Score

F1 Score = 2 × (Precision × Recall) / (Precision + Recall)

Where:

* TP = True Positive
* TN = True Negative
* FP = False Positive
* FN = False Negative

## 📈 Results

Model Accuracy Achieved:

```text
100.0%
```

Classification metrics:

* Precision: 1.00
* Recall: 1.00
* F1-Score: 1.00

## 💡 Sample Prediction

Input:

```text
Sepal Length: 5.1
Sepal Width: 3.5
Petal Length: 1.4
Petal Width: 0.2
```

Output:

```text
Predicted Flower Species: setosa
```

## 🎓 Learning Outcomes

Through this project, I learned:

* Data preprocessing
* Supervised learning concepts
* Classification algorithms
* Model evaluation techniques
* Performance metrics in Machine Learning

## 👨‍💻 Author

Developed as part of the DecodeLabs Artificial Intelligence Internship Program.
