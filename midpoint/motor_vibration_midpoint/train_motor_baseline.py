import numpy as np
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report


def load_axes(filename):
    """
    Load one CSV file and return ax, ay, az, mag as numeric data.
    Expected CSV header:
    time_ms,ax,ay,az,mag
    """
    df = pd.read_csv(filename)

    # Clean column names in case there are spaces
    df.columns = [c.strip() for c in df.columns]

    # Convert sensor columns to numbers
    for col in ["ax", "ay", "az", "mag"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    # Drop broken/incomplete rows
    df = df.dropna(subset=["ax", "ay", "az", "mag"])

    return df[["ax", "ay", "az", "mag"]].to_numpy()


def make_windows(data, label, window_size=50, step=25):
    """
    Split sensor data into overlapping windows.
    For each window, extract 5 features from each signal:
    mean, RMS, max, min, standard deviation.

    4 signals x 5 features = 20 features per window.
    """
    X = []
    y = []

    for start in range(0, len(data) - window_size, step):
        window = data[start:start + window_size]

        features = []

        # Columns: ax, ay, az, mag
        for c in range(window.shape[1]):
            signal = window[:, c]

            features.extend([
                np.mean(signal),
                np.sqrt(np.mean(signal ** 2)),  # RMS
                np.max(signal),
                np.min(signal),
                np.std(signal),
            ])

        X.append(features)
        y.append(label)

    return X, y


# Load real pilot data
idle_data = load_axes("idle.csv")
normal_data = load_axes("normal.csv")
abnormal_data = load_axes("abnormal.csv")

# Labels:
# 0 = idle
# 1 = normal motor running
# 2 = abnormal vibration/load
X0, y0 = make_windows(idle_data, 0)
X1, y1 = make_windows(normal_data, 1)
X2, y2 = make_windows(abnormal_data, 2)

X = np.array(X0 + X1 + X2)
y = np.array(y0 + y1 + y2)

print("Rows:")
print("Idle rows:", len(idle_data))
print("Normal rows:", len(normal_data))
print("Abnormal rows:", len(abnormal_data))
print()

print("Windows:")
print("Idle windows:", len(X0))
print("Normal windows:", len(X1))
print("Abnormal windows:", len(X2))
print("Total windows:", len(X))
print()

print("Features per window:", X.shape[1])
print()

# Train/test split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.25,
    random_state=0,
    stratify=y,
)

print("Split:")
print("Train windows:", len(X_train))
print("Test windows:", len(X_test))
print()

# Standardize features using training set statistics only
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# Small MLP baseline
model = MLPClassifier(
    hidden_layer_sizes=(16,),
    activation="relu",
    max_iter=5000,
    random_state=0,
)

model.fit(X_train_scaled, y_train)

y_pred = model.predict(X_test_scaled)

accuracy = accuracy_score(y_test, y_pred)

print("Results:")
print("Accuracy:", round(accuracy, 4))
print()

print("Confusion matrix:")
print(confusion_matrix(y_test, y_pred))
print()

print("Classification report:")
print(classification_report(
    y_test,
    y_pred,
    target_names=["idle", "normal", "abnormal"]
))

# Parameter count:
# Input features = 20
# Hidden layer = 16
# Output classes = 3
# Dense 1: 20*16 + 16 = 336
# Dense 2: 16*3 + 3 = 51
# Total = 387
print("Parameter count: 387")