# src/train_model.py
import os
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
import joblib
from feature_extraction import extract_features

# Ensure models directory exists
os.makedirs("models", exist_ok=True)

# Load dataset
df = pd.read_csv("data/sample_urls.csv")

# Feature extraction
X = pd.DataFrame([extract_features(u) for u in df['url']])
y = df['label']

# Fill missing values if any
X = X.fillna(-1)

# Train / test split (stratify removed for tiny dataset)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train Random Forest model
clf = RandomForestClassifier(n_estimators=100, class_weight="balanced", random_state=42)
clf.fit(X_train, y_train)

# Evaluate
y_pred = clf.predict(X_test)
print("Classification report:\n", classification_report(y_test, y_pred))

# Save model and feature order
model_path = "models/phish_model.pkl"
features_path = "models/features.txt"
joblib.dump(clf, model_path)
# Save feature order cleanly as comma-separated
with open(features_path, "w") as f:
    f.write(",".join(X.columns))


print(f"Saved model -> {model_path}")
print(f"Saved feature order -> {features_path}")
