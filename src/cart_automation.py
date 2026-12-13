from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]

# Load abandoned carts
carts = pd.read_csv(
    ROOT / "data" / "abandoned_carts.csv"
)

# Identify unrecovered carts
pending = carts[
    carts["recovered"].astype(str).str.lower().str.strip() == "no"
].copy()

# Prioritize high-value carts
pending = pending.sort_values(
    "cart_value_sar", ascending=False
)

pending["priority"] = pending["cart_value_sar"].apply(
    lambda value: "High" if value >= 200 else "Standard"
)

# Generate personalized reminders
pending["message"] = pending["product_name"].apply(
    lambda product: (
        f"مرحباً بك في Anesthesia! "
        f"اختيارك {product} لا يزال في سلتك. "
        f"أكملي طلبك واستمتعي بإطلالة مميزة."
    )
)

pending["action"] = "Reminder Draft"
pending["status"] = "Pending Approval"

# Save automation results
output = ROOT / "outputs"
output.mkdir(exist_ok=True)

pending.to_csv(
    output / "automated_cart_recovery.csv",
    index=False,
    encoding="utf-8-sig"
)

print("Cart Automation Completed")
print("Total Carts:", len(carts))
print("Recovery Candidates:", len(pending))
print("High Priority:", (pending["priority"] == "High").sum())
print("Potential Cart Value:", round(pending["cart_value_sar"].sum(), 2), "SAR")
print("Reminder Drafts Generated:", len(pending))
print("Results saved successfully")