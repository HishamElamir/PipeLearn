# PipeLearn Examples

This document provides practical examples of using PipeLearn to build various sklearn pipelines.

## Example 1: Simple Classification Pipeline

### Goal
Create a basic classification pipeline with scaling and a Random Forest classifier.

### Steps
1. Drag **StandardScaler** from Preprocessing
2. Drag **RandomForestClassifier** from Estimators
3. Connect StandardScaler → RandomForestClassifier
4. Configure RandomForestClassifier:
   - n_estimators: 100
   - random_state: 42
5. Click "Build Pipeline"

### Generated Code
```python
from sklearn.ensemble import RandomForestClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

pipeline = make_pipeline(
    StandardScaler(),
    RandomForestClassifier(n_estimators=100, random_state=42)
)
```

### Usage
```python
# Load your data
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split

X, y = load_iris(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# Use the pipeline
pipeline.fit(X_train, y_train)
accuracy = pipeline.score(X_test, y_test)
print(f"Accuracy: {accuracy:.2f}")
```

---

## Example 2: Advanced Feature Engineering Pipeline

### Goal
Build a pipeline with imputation, scaling, feature selection, and dimensionality reduction.

### Steps
1. Drag **SimpleImputer** from Imputation
2. Drag **StandardScaler** from Preprocessing
3. Drag **SelectKBest** from Feature Selection
4. Drag **PCA** from Decomposition
5. Drag **LogisticRegression** from Estimators
6. Connect them in order
7. Configure components:
   - SimpleImputer: strategy = "mean"
   - SelectKBest: k = 10
   - PCA: n_components = 5
   - LogisticRegression: C = 1.0, max_iter = 1000

### Generated Code
```python
from sklearn.decomposition import PCA
from sklearn.feature_selection import SelectKBest
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

pipeline = make_pipeline(
    SimpleImputer(strategy='mean'),
    StandardScaler(),
    SelectKBest(k=10),
    PCA(n_components=5),
    LogisticRegression(C=1.0, max_iter=1000)
)
```

---

## Example 3: Polynomial Regression Pipeline

### Goal
Create a regression pipeline with polynomial features.

### Steps
1. Drag **PolynomialFeatures** from Preprocessing
2. Drag **StandardScaler** from Preprocessing
3. Drag **LinearRegression** from Estimators
4. Connect them in order
5. Configure PolynomialFeatures:
   - degree: 2
   - include_bias: False

### Generated Code
```python
from sklearn.linear_model import LinearRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import PolynomialFeatures, StandardScaler

pipeline = make_pipeline(
    PolynomialFeatures(degree=2, include_bias=False),
    StandardScaler(),
    LinearRegression()
)
```

### Usage
```python
import numpy as np
import matplotlib.pyplot as plt

# Generate sample data
X = np.linspace(0, 10, 100).reshape(-1, 1)
y = 3*X**2 + 2*X + 1 + np.random.randn(100, 1) * 5

# Fit the pipeline
pipeline.fit(X, y)

# Make predictions
X_test = np.linspace(0, 10, 300).reshape(-1, 1)
y_pred = pipeline.predict(X_test)

# Plot
plt.scatter(X, y, alpha=0.5, label='Data')
plt.plot(X_test, y_pred, 'r-', label='Prediction')
plt.legend()
plt.show()
```

---

## Example 4: Robust Scaling for Outlier-Heavy Data

### Goal
Create a pipeline that's robust to outliers.

### Steps
1. Drag **RobustScaler** from Preprocessing
2. Drag **SVC** from Estimators
3. Connect them
4. Configure SVC:
   - C: 1.0
   - kernel: "rbf"

### Generated Code
```python
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import RobustScaler
from sklearn.svm import SVC

pipeline = make_pipeline(
    RobustScaler(),
    SVC(C=1.0, kernel='rbf')
)
```

---

## Example 5: Gradient Boosting with Feature Selection

### Goal
Build a high-performance classification pipeline with feature selection.

### Steps
1. Drag **StandardScaler** from Preprocessing
2. Drag **VarianceThreshold** from Feature Selection
3. Drag **GradientBoostingClassifier** from Estimators
4. Connect them in order
5. Configure components:
   - VarianceThreshold: threshold = 0.01
   - GradientBoostingClassifier:
     - n_estimators: 200
     - learning_rate: 0.1
     - max_depth: 3
     - random_state: 42

### Generated Code
```python
from sklearn.ensemble import GradientBoostingClassifier
from sklearn.feature_selection import VarianceThreshold
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

pipeline = make_pipeline(
    StandardScaler(),
    VarianceThreshold(threshold=0.01),
    GradientBoostingClassifier(
        n_estimators=200,
        learning_rate=0.1,
        max_depth=3,
        random_state=42
    )
)
```

### Complete Example with Cross-Validation
```python
from sklearn.datasets import make_classification
from sklearn.model_selection import cross_val_score

# Generate data
X, y = make_classification(
    n_samples=1000,
    n_features=20,
    n_informative=15,
    n_redundant=5,
    random_state=42
)

# Evaluate with cross-validation
scores = cross_val_score(pipeline, X, y, cv=5, scoring='accuracy')
print(f"Cross-validation scores: {scores}")
print(f"Mean accuracy: {scores.mean():.3f} (+/- {scores.std() * 2:.3f})")
```

---

## Example 6: KNN Imputation Pipeline

### Goal
Handle missing values with KNN imputation for better accuracy.

### Steps
1. Drag **KNNImputer** from Imputation
2. Drag **MinMaxScaler** from Preprocessing
3. Drag **RandomForestRegressor** from Estimators
4. Connect them in order
5. Configure components:
   - KNNImputer: n_neighbors = 5
   - MinMaxScaler: feature_range = [0, 1]
   - RandomForestRegressor: n_estimators = 150, random_state = 42

### Generated Code
```python
from sklearn.ensemble import RandomForestRegressor
from sklearn.impute import KNNImputer
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import MinMaxScaler

pipeline = make_pipeline(
    KNNImputer(n_neighbors=5),
    MinMaxScaler(feature_range=(0, 1)),
    RandomForestRegressor(n_estimators=150, random_state=42)
)
```

---

## Tips for Building Effective Pipelines

1. **Always scale your data** before using distance-based algorithms (KNN, SVC, etc.)
2. **Handle missing values first** with imputers at the beginning of the pipeline
3. **Feature selection** can improve performance and reduce overfitting
4. **Dimensionality reduction** (PCA, SVD) helps with high-dimensional data
5. **Only one estimator** should be at the end of the pipeline
6. **Set random_state** for reproducible results
7. **Use cross-validation** to evaluate your pipeline's performance

## Next Steps

After generating your pipeline:

1. **Save the code** to a .py file
2. **Import your data** and preprocess it as needed
3. **Split into train/test** sets
4. **Fit the pipeline** on training data
5. **Evaluate** on test data
6. **Tune hyperparameters** using GridSearchCV or RandomizedSearchCV
7. **Deploy** your model to production

Happy pipeline building!
