# ===============================================================================
# PIVOTING DATA
# ===============================================================================

import pandas as pd

transactions = pd.read_excel("grocery_database.xlsx", sheet_name="transactions")
product_areas = pd.read_excel("grocery_database.xlsx", sheet_name="product_areas")
df_all = pd.merge(transactions,product_areas, how='inner',on='product_area_id')
print(df_all)


summary_pivot = df_all.pivot_table(
    index='transaction_date',
    columns="product_area_name",
    values="sales_cost",
    aggfunc="sum"
)
print(summary_pivot)

summary_pivot_1= df_all.pivot_table(
    index=['transaction_date','profit_margin'],
    columns="product_area_name",
    values="sales_cost",
    aggfunc="sum",
    fill_value=0,
    margins=True,
    margins_name="Total"
)
print(summary_pivot_1)


