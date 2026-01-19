import pandas as pd
from sklearn.preprocessing import StandardScaler

def load_and_preprocess(path, sample_size=3000):
    df = pd.read_csv(path)

    # Force binary classification labels
    df["attack"] = df["attack"].astype(int)

    # Sampling to avoid memory issues
    if len(df) > sample_size:
        df = df.sample(sample_size, random_state=42)

    y = df["attack"]

    # Select numeric features only
    X = df.select_dtypes(include=["int64", "float64"]).drop(columns=["attack"])

    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    return X_scaled, y, df
