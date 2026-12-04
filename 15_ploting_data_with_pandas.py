# ===============================================================================
# Ploting Data With Pandas
# ===============================================================================

import pandas as pd
import matplotlib.pyplot as plt

transactions = pd.read_excel("grocery_database.xlsx", sheet_name="transactions")
customer_details = pd.read_excel("grocery_database.xlsx", sheet_name="customer_details")
product_areas = pd.read_excel("grocery_database.xlsx", sheet_name="product_areas")

print()
print(transactions)

print()
print()
print(customer_details)

print()
print()
print(product_areas)

# customer_details.plot() # this is a useless plot, becuase customer_id,...etc data is not suited for a line chart
# plt.show()

daily_sales_summary = (
    transactions.groupby("transaction_date")[["sales_cost", "num_items"]]
    .sum()
    .reset_index()
)
print()
print()
print(daily_sales_summary)

daily_sales_summary.plot(x="transaction_date", y="sales_cost", kind="line")
plt.show()

daily_sales_summary.plot(x="num_items", y="sales_cost", kind="scatter")
plt.show()

daily_sales_summary.plot(y="sales_cost", kind="box")
plt.show()

daily_sales_summary.plot(y="sales_cost", kind="hist", bins=25)
plt.show()

product_areas.plot(kind='bar', x='product_area_name', y='profit_margin')
plt.show()