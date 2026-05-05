import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.impute import SimpleImputer
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.feature_selection import mutual_info_regression
from sklearn.linear_model import LinearRegression
from sklearn.compose import ColumnTransformer
from sklearn.metrics import r2_score

# Load data
df = pd.read_csv('house_price.csv')

# Split features and target
X = df.drop('price', axis=1)
y = df['price']

# Split FIRST (to avoid data leakage)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Identify columns
num_cols = X_train.select_dtypes(include=np.number).columns
cat_cols = X_train.select_dtypes(include='object').columns

# Handle missing values (fit on train only)
imp_num = SimpleImputer(strategy='mean')
imp_cat = SimpleImputer(strategy='most_frequent')

X_train[num_cols] = imp_num.fit_transform(X_train[num_cols])
X_test[num_cols] = imp_num.transform(X_test[num_cols])

X_train[cat_cols] = imp_cat.fit_transform(X_train[cat_cols])
X_test[cat_cols] = imp_cat.transform(X_test[cat_cols])

# -------------------------------
# FEATURE SELECTION (Mutual Info)
# -------------------------------
mi = mutual_info_regression(X_train[num_cols], y_train, random_state=42)

mi_series = pd.Series(mi, index=num_cols)

selected_num = mi_series[mi_series > 0.1].index

# Keep selected numerical + ALL categorical
selected_features = list(selected_num) + list(cat_cols)

X_train = X_train[selected_features]
X_test = X_test[selected_features]

# Update categorical columns after selection
cat_cols = X_train.select_dtypes(include='object').columns

# -------------------------------
# ENCODING
# -------------------------------
ct = ColumnTransformer(
    transformers=[('cat', OneHotEncoder(handle_unknown='ignore'), cat_cols)],
    remainder='passthrough'
)

X_train = ct.fit_transform(X_train)
X_test = ct.transform(X_test)

# -------------------------------
# SCALING
# -------------------------------
scaler = StandardScaler()

X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

# -------------------------------
# MODEL TRAINING
# -------------------------------
model = LinearRegression()
model.fit(X_train, y_train)

# Prediction
y_pred = model.predict(X_test)

print("Predicted:", y_pred[:5])

# Evaluation
print("R2 Score:", r2_score(y_test, y_pred) * 100)

# Feature importance
print("Feature Coefficients:", model.coef_)

# -------------------------------
# NEW DATA PREDICTION
# -------------------------------
new_record = pd.DataFrame({
    'number_of_bedrooms': [3],
    'square_footage': [1200],
    'locations': ['street no 04'],
    'age': [10]
})

# Apply SAME preprocessing
new_record = new_record[selected_features]
new_record = ct.transform(new_record)
new_record = scaler.transform(new_record)

prediction = model.predict(new_record)  

print("New House Predicted Price:", prediction[0])