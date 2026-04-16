from sklearn.ensemble import IsolationForest

def train_model(df):
    model = IsolationForest(contamination=0.2)

    features = df[["failed", "hour", "fail_count"]]

    model.fit(features)

    df["anomaly"] = model.predict(features)

    return df