from sklearn.ensemble import IsolationForest, RandomForestClassifier

def train_models(X, y):
    anomaly_model = IsolationForest(
        n_estimators=100,
        contamination=0.3,
        random_state=42
    )
    anomaly_model.fit(X)

    clf_model = RandomForestClassifier(
        n_estimators=100,
        max_depth=None,
        min_samples_split=2,
        min_samples_leaf=1,
        n_jobs=1,
        random_state=42
    )
    clf_model.fit(X, y)

    return anomaly_model, clf_model
