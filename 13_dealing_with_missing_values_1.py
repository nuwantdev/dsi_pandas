import pandas as pd

customer_details = pd.read_excel("grocery_database.xlsx", sheet_name="customer_details")
print(customer_details)

# Address missing values 'ditance_from_store' in customer_details
# How to decide which method to follow, drop, impute, assign 0

# 1. Check the missing values of the df
print(customer_details.isna().sum())

# I can see missing values in 'distance_from_store' column
print(customer_details.loc[customer_details['distance_from_store'].isna()])

# How I can assign a value to these missing values? 
# Shall I fill with 0 -->  NO
# Shall I fill with a impute value --> YES
#   - Which impute value --> mean? median?...etc
#   - Sometimes assign with mean is not good, if the column have a OUTLIER with a LARGE value
# How to Decide it --> Lets see the statistical information of the column

print(customer_details['distance_from_store'].describe())

# I can see mean (average) is 2.614855, but max is 400.970000, which means there might be large outliers
# becuase of that, assign the mean is not good. Instead, assign median is better

impute_value = customer_details['distance_from_store'].median()
customer_details['distance_from_store'] = customer_details['distance_from_store'].fillna(value=impute_value)

print(customer_details['distance_from_store'].isna().sum())

# Lets do the same for 'credit_score'

print(customer_details['credit_score'].describe())

# In this case, we can assign mean as the impute value,since, mean is 0.597413 and max is 0.880000
impute_value_cs = customer_details['credit_score'].mean()
customer_details['credit_score'] = customer_details['credit_score'].fillna(value=impute_value_cs)
print(customer_details.isna().sum())