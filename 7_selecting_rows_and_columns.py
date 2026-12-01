#########################################################################
## LOC & ILOC
#########################################################################

import pandas as pd

customer_details = pd.read_excel("grocery_database.xlsx", sheet_name="customer_details")
print(customer_details)


# ILOC : Selecting rows using index or selecting rows and columns both using indexes
# df.iloc[rows_indexes,column_indexes]

print(customer_details.iloc[0])
print(customer_details.iloc[0:4])
print(customer_details.iloc[[10, 50, 150]])

print(customer_details.iloc[0:4, [1, -1]])

# LOC: Selecting rows using labels or selecting rows and columns both using labels
# df.iloc[rows_labels,column_labels]
# df.iloc[rows_labels as a conditional logic,column_labels]
print(customer_details.loc[0])

print(
    customer_details.set_index("customer_id", inplace=True)
)  # set the customer_id as the index column
print(customer_details.loc[372])

customer_details.reset_index(inplace=True)
print(customer_details)

# see all column names
print(list(customer_details))
print(customer_details.loc[0:10, "customer_id"])
print(customer_details.loc[0:10, ["customer_id", "gender"]])

# CONDITIONAL LOGIC
customer_details["customer_id"] == 3  # returns True and False values only
print(customer_details.loc[customer_details["customer_id"] == 3])
print(
    customer_details.loc[
        customer_details["customer_id"] == 3, ["customer_id", "gender"]
    ]
)

# '&' is working element wise operations in Pandas Seriess
# 'and' works with single boolean values
condition_1=(customer_details["customer_id"] == 3) & (customer_details["gender"] == 'F') 
print(customer_details.loc[condition_1])

condition_2 = customer_details["customer_id"].isin([3,10])
print(customer_details.loc[condition_2])

# Filtering other customers except customer id 3,10
print(customer_details.loc[~condition_2])