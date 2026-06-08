# ======================================
# DECODELABS PROJECT 2
# DATA CLASSIFICATION USING AI
# ======================================

from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, classification_report

# Load the Iris dataset
iris = load_iris()

X = iris.data      # Features
y = iris.target    # Labels

print("Dataset Loaded Successfully")
print("Number of Samples:", len(X))
print("Number of Features:", len(X[0]))
print("Target Classes:", iris.target_names)

# ----------------------------
# Split Dataset
# ----------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42
)

print("\nTraining Samples:", len(X_train))
print("Testing Samples:", len(X_test))

# ----------------------------
# Train Model
# ----------------------------
model = DecisionTreeClassifier(random_state=42)
model.fit(X_train, y_train)

# ----------------------------
# Make Predictions
# ----------------------------
y_pred = model.predict(X_test)

# ----------------------------
# Evaluate Model
# ----------------------------
accuracy = accuracy_score(y_test, y_pred)

print("\nModel Accuracy:", round(accuracy * 100, 2), "%")

print("\nClassification Report:")
print(classification_report(
    y_test,
    y_pred,
    target_names=iris.target_names
))

# ----------------------------
# Test with Custom Input
# ----------------------------
print("\n=== Predict New Flower ===")

sepal_length = float(input("Sepal Length (cm): "))
sepal_width = float(input("Sepal Width (cm): "))
petal_length = float(input("Petal Length (cm): "))
petal_width = float(input("Petal Width (cm): "))

prediction = model.predict(
    [[sepal_length, sepal_width, petal_length, petal_width]]
)

print("\nPredicted Flower Species:",
      iris.target_names[prediction[0]])