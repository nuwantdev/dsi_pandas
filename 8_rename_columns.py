# ===============================================================================
# RENAMING COLUMNS
# ===============================================================================
import pandas as pd

transactions = pd.read_excel("grocery_database.xlsx", sheet_name="transactions")
print(list(transactions))

# Method1: Uaing a dictionary
# Changing customer_id to friend_id
transactions.rename(columns={
    "customer_id":"friend_id"
},inplace=True)
print(list(transactions))

# Method2: Uaing a list
new_columns = ['friend_id', 'transaction_date', 'basket_id', 'product_group_id', 'num_items', 'sales_cost']
transactions.columns = new_columns
print(list(transactions))

# Way to add '_' to the column names

# Prepare the columns
transactions.columns = ['friend id', 'transaction date', 'basket id', 'product group id', 'num items', 'sales cost']
print(list(transactions))

# replace space with _
transactions.columns = transactions.columns.str.replace(" ","_")
print(list(transactions))