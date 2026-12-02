# ===============================================================================
# AGGREGATING DATA USING GROUPBY
#
# Aggregating is finding summarized information in a data set
# We are using groupby to group based on a feature/property and get the summarized 
# information of that grouped data 
# ===============================================================================

import pandas as pd


transactions = pd.read_excel("grocery_database.xlsx", sheet_name="transactions")
print(transactions)
product_areas = pd.read_excel("grocery_database.xlsx", sheet_name="product_areas")
print(product_areas)


# sum
print('Sum of sales cost: ',transactions["sales_cost"].sum())


df_all = pd.merge(transactions,product_areas, how='inner',on='product_area_id')
print(df_all)

print(df_all.groupby('product_area_name')[['sales_cost']].sum())

# see the quatiles
print(df_all.groupby('product_area_name')['sales_cost'].quantile([0.25,0.50,0.75]))

# Group by multiple properties
print(df_all.groupby(['product_area_name','transaction_date'])['sales_cost'].sum().reset_index())

