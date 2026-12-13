"""
Anesthesia AI prototype - synthetic demonstration only.
Requirements: pandas, scikit-learn
Run from project root: python src/analyze.py
"""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
OUT = ROOT / "outputs"
OUT.mkdir(exist_ok=True)

orders = pd.read_csv(DATA / "orders.csv", parse_dates=["order_date"])
carts = pd.read_csv(DATA / "abandoned_carts.csv", parse_dates=["cart_date"])
campaigns = pd.read_csv(DATA / "campaigns.csv")

# 1) Business KPIs (completed orders only)
completed = orders[orders["order_status"] == "Completed"].copy()
kpis = {
    "completed_orders": int(len(completed)),
    "revenue_sar": round(float(completed["order_value_sar"].sum()), 2),
    "average_order_value_sar": round(float(completed["order_value_sar"].mean()), 2),
    "unique_customers": int(completed["customer_id"].nunique()),
}
pd.DataFrame([kpis]).to_csv(OUT / "kpis.csv", index=False)

# 2) Best-selling products
best = (completed.groupby("product_name", as_index=False)
        .agg(units_sold=("quantity", "sum"), revenue_sar=("order_value_sar", "sum"))
        .sort_values("units_sold", ascending=False))
best.to_csv(OUT / "product_performance.csv", index=False)

# 3) Simple monthly demand forecast baseline (moving average)
monthly = (completed.assign(month=completed["order_date"].dt.to_period("M").astype(str))
           .groupby("month", as_index=False)["quantity"].sum()
           .rename(columns={"quantity":"units_sold"}))
monthly["next_month_baseline_forecast"] = monthly["units_sold"].rolling(3, min_periods=1).mean().shift(1)
monthly.to_csv(OUT / "monthly_demand_baseline.csv", index=False)

# 4) Rule-based suspicious order flags (not a trained fraud model)
# Flag unusually high quantity/value or unusually large discount.
orders["risk_reason"] = ""
orders.loc[orders["quantity"] >= 4, "risk_reason"] += "High quantity; "
orders.loc[orders["discount_pct"] >= 25, "risk_reason"] += "High discount; "
orders.loc[orders["order_value_sar"] >= 450, "risk_reason"] += "High order value; "
orders["risk_flag"] = orders["risk_reason"].ne("")
orders[orders["risk_flag"]].to_csv(OUT / "flagged_orders_review.csv", index=False)

# 5) Abandoned cart recovery candidate list (consent and contact rules must be checked)
carts["recovery_message_draft"] = (
    "مرحبًا! لاحظنا أن سلتك ما زالت بانتظارك. يمكنك العودة لإكمال طلبك متى رغبتِ."
)
carts[carts["recovered"] == "No"].to_csv(OUT / "cart_recovery_candidates.csv", index=False)

# 6) Campaign performance metrics
campaigns["ROAS"] = (campaigns["attributed_revenue_sar"] / campaigns["ad_spend_sar"]).round(2)
campaigns["CPC_SAR"] = (campaigns["ad_spend_sar"] / campaigns["clicks"]).round(2)
campaigns["CPA_SAR"] = (campaigns["ad_spend_sar"] / campaigns["conversions"]).round(2)
campaigns.to_csv(OUT / "campaign_metrics.csv", index=False)

print("Done. Check the outputs folder.")
print("Note: all input records are synthetic; risk flags are rules for human review, not proof of fraud.")
