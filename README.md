# Anesthesia AI – Starter Project

## Important
All records in `data/` are synthetic sample data created for a skills assessment. They are not real Anesthesia customer or sales records. Do not present sample metrics as actual business performance.

## Folder structure
- `data/`: CSV files for Power BI and Python.
- `src/analyze.py`: prototype that calculates KPIs, product performance, a simple demand baseline, campaign metrics, abandoned-cart candidates, and rule-based suspicious-order flags.
- `outputs/`: generated after running the script.

## 1) Run the Python prototype
Install Python 3.10+ then in Terminal / VS Code:
```bash
python -m pip install pandas scikit-learn
python src/analyze.py
```
The current prototype uses pandas; scikit-learn is listed for future model extensions. The demand estimate is a simple moving-average baseline, not a validated predictive model. The suspicious-order logic is rule-based and only flags records for human review.

## 2) Build the Power BI dashboard
1. Open Power BI Desktop.
2. Home > Get data > Text/CSV.
3. Import `orders.csv`, `products.csv`, `customers.csv`, `campaigns.csv`, `abandoned_carts.csv`, and `reviews.csv`.
4. In Power Query, check data types: dates as Date, quantities/clicks/conversions as Whole Number, prices/spend/revenue as Decimal Number.
5. Create relationships:
   - `customers[customer_id]` 1-to-many `orders[customer_id]`
   - `products[product_name]` 1-to-many `orders[product_name]`
   If Power BI warns about duplicates in products, ensure product_name is unique.
6. Create these measures in Modeling > New measure:
```DAX
Total Sales = CALCULATE(SUM(orders[order_value_sar]), orders[order_status] = "Completed")
Completed Orders = CALCULATE(DISTINCTCOUNT(orders[order_id]), orders[order_status] = "Completed")
Units Sold = CALCULATE(SUM(orders[quantity]), orders[order_status] = "Completed")
Average Order Value = DIVIDE([Total Sales], [Completed Orders])
Unique Customers = DISTINCTCOUNT(orders[customer_id])
Ad Spend = SUM(campaigns[ad_spend_sar])
Attributed Revenue = SUM(campaigns[attributed_revenue_sar])
ROAS = DIVIDE([Attributed Revenue], [Ad Spend])
Abandoned Carts = COUNTROWS(abandoned_carts)
Cart Recovery Rate = DIVIDE(CALCULATE(COUNTROWS(abandoned_carts), abandoned_carts[recovered] = "Yes"), [Abandoned Carts])
```
7. Suggested visuals:
   - Cards: Total Sales, Completed Orders, Average Order Value, Unique Customers.
   - Line chart: order_date by month vs Total Sales.
   - Bar chart: product_name vs Units Sold.
   - Donut: acquisition_channel by Completed Orders.
   - Bar chart: campaign channel vs ROAS.
   - Card or gauge: Cart Recovery Rate.
   - Slicers: order_date, category, acquisition_channel, city.
8. Add a text box: “Synthetic demonstration data – not actual store data”.
9. Save as `Anesthesia_Dashboard.pbix`.

## 3) Suggested report structure
1. Executive summary.
2. Scope and data limitations.
3. Website review and UX opportunities.
4. Data analysis plan and KPIs.
5. AI marketing opportunities.
6. Automation proposal: abandoned-cart recovery.
7. Python prototype and fraud-risk rules.
8. Expected business impact and measurement plan.
9. Risks, privacy, and next steps.

## 4) GitHub
1. Create a new repository named `anesthesia-ai-analytics-demo`.
2. Upload `data/`, `src/`, and this README.
3. Do not upload any real customer data, phone numbers, emails, passwords, API keys, or private company information.
4. Add a short repository description: “Synthetic-data prototype for e-commerce analytics, marketing automation and risk flagging.”
