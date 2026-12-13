from pathlib import Path
from datetime import datetime
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "outputs"

kpis = pd.read_csv(OUT / "kpis.csv")
products = pd.read_csv(OUT / "product_performance.csv")
marketing = pd.read_csv(OUT / "marketing_performance.csv")
fraud = pd.read_csv(OUT / "ml_flagged_orders.csv")
carts = pd.read_csv(OUT / "automated_cart_recovery.csv")
sentiment = pd.read_csv(OUT / "sentiment_summary.csv")

report = f"""
ANESTHESIA
AUTOMATED BUSINESS REPORT
========================================
Generated: {datetime.now():%Y-%m-%d %H:%M}

1. SALES PERFORMANCE
----------------------------------------
Completed Orders: {kpis['completed_orders'].iloc[0]}
Total Revenue: {kpis['revenue_sar'].iloc[0]:,.2f} SAR
Average Order Value: {kpis['average_order_value_sar'].iloc[0]:,.2f} SAR

2. PRODUCT PERFORMANCE
----------------------------------------
{products.to_string(index=False)}

3. MARKETING PERFORMANCE
----------------------------------------
{marketing.to_string(index=False)}

4. FRAUD RISK MONITORING
----------------------------------------
Flagged Orders: {len(fraud)}
Action: Review flagged orders manually.

5. ABANDONED CART RECOVERY
----------------------------------------
Recovery Candidates: {len(carts)}
Action: Review and send approved reminders.

6. CUSTOMER SENTIMENT
----------------------------------------
{sentiment.to_string(index=False)}

7. BUSINESS RECOMMENDATIONS
----------------------------------------
- Monitor best-selling products and inventory.
- Review marketing channels based on ROAS.
- Prioritize abandoned cart recovery.
- Investigate negative customer feedback.
- Review unusual orders before fulfillment.

DISCLAIMER
----------------------------------------
This report uses synthetic demonstration data.
Flagged orders are not confirmed fraud.
Model accuracy requires independent validation.
"""

report_path = OUT / "automated_business_report.txt"

report_path.write_text(report, encoding="utf-8")

print(report)
print("Automated Report Generated Successfully")
print("Saved to:", report_path)