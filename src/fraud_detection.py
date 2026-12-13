from pathlib import Path
import pandas as pd
from sklearn.ensemble import IsolationForest

# Load data
ROOT = Path(__file__).resolve().parents[1]
orders = pd.read_csv(ROOT / "data" / "orders.csv")

# Select features
features = [
    "order_value_sar",
    "quantity",
    "discount_pct"
]

X = orders[features].apply(
    pd.to_numeric, errors="coerce"
).fillna(0)

# Train anomaly detection model
model = IsolationForest(
    n_estimators=100,
    contamination=0.05,
    random_state=42
)

orders["prediction"] = model.fit_predict(X)
orders["risk_score"] = -model.score_samples(X)

# Classify orders
orders["risk_status"] = orders["prediction"].map({
    -1: "Needs Review",
    1: "Normal"
})

# Extract unusual orders
flagged = orders[
    orders["prediction"] == -1
].sort_values("risk_score", ascending=False)

# Save results
output = ROOT / "outputs"
output.mkdir(exist_ok=True)

flagged.to_csv(
    output / "ml_flagged_orders.csv",
    index=False
)

# Display results
print("Machine Learning Model Completed")
print("Total Orders:", len(orders))
print("Normal Orders:", len(orders) - len(flagged))
print("Flagged Orders:", len(flagged))
print("Results saved to ml_flagged_orders.csv")