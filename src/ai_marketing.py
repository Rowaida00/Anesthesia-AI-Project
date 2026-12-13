from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "outputs"
OUT.mkdir(exist_ok=True)

# Load data
orders = pd.read_csv(
    ROOT / "data" / "orders.csv",
    parse_dates=["order_date"]
)

campaigns = pd.read_csv(
    ROOT / "data" / "campaigns.csv"
)

# Completed orders
completed = orders[
    orders["order_status"] == "Completed"
].copy()

# RFM customer analysis
reference_date = (
    completed["order_date"].max()
    + pd.Timedelta(days=1)
)

rfm = completed.groupby("customer_id").agg(
    recency=("order_date",
             lambda x: (reference_date - x.max()).days),
    frequency=("order_id", "nunique"),
    monetary=("order_value_sar", "sum")
).reset_index()

# Customer scoring
rfm["R"] = rfm["recency"].rank(
    pct=True, ascending=False
)
rfm["F"] = rfm["frequency"].rank(pct=True)
rfm["M"] = rfm["monetary"].rank(pct=True)

rfm["customer_score"] = (
    rfm["R"] + rfm["F"] + rfm["M"]
) / 3

# Customer segmentation
def segment(row):
    if row["customer_score"] >= 0.75:
        return "High Value"
    elif row["recency"] >= 90:
        return "At Risk"
    elif row["frequency"] == 1:
        return "New or One-time"
    return "Regular"

rfm["segment"] = rfm.apply(segment, axis=1)

strategies = {
    "High Value": "VIP offers and loyalty rewards",
    "At Risk": "Personalized win-back campaign",
    "New or One-time": "Second purchase incentive",
    "Regular": "Product recommendations"
}

rfm["marketing_strategy"] = rfm["segment"].map(
    strategies
)

rfm.to_csv(
    OUT / "customer_segments.csv",
    index=False
)

# Marketing campaign analysis
performance = campaigns.groupby("channel")[
    ["ad_spend_sar", "attributed_revenue_sar",
     "clicks", "conversions"]
].sum().reset_index()

performance["ROAS"] = (
    performance["attributed_revenue_sar"]
    / performance["ad_spend_sar"].replace(0, float("nan"))
).round(2)

performance["CPA"] = (
    performance["ad_spend_sar"]
    / performance["conversions"].replace(0, float("nan"))
).round(2)

performance["Conversion_Rate"] = (
    performance["conversions"]
    / performance["clicks"].replace(0, float("nan"))
    * 100
).round(2)

performance = performance.sort_values(
    "ROAS", ascending=False
)

performance.to_csv(
    OUT / "marketing_performance.csv",
    index=False
)

print("AI Marketing Analysis Completed")
print("Customers Analyzed:", len(rfm))
print("\nCustomer Segments:")
print(rfm["segment"].value_counts())
print("\nMarketing Performance:")
print(performance.to_string(index=False))
print("\nResults saved successfully")