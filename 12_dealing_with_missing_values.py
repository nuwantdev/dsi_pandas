# ===============================================================================
# DEALING WITH MISSING VALUES
#
# Oneway is to drop missing rows -> dropna()
# Another way is to insert/impute some placeholder value ->
# ===============================================================================

import pandas as pd

customer_details = pd.read_excel("grocery_database.xlsx", sheet_name="customer_details")
print(customer_details)

print("Not availables")
print(customer_details.isna().sum())

print()
print("Aailables")
print(customer_details.notna().sum())


# lets consider column 'distance_from_store'
condition = customer_details["distance_from_store"].isna()
print(customer_details.iloc[condition])

print(customer_details.iloc[~condition])

# Droping rows
customer_details.dropna(how="any", subset=["distance_from_store"], inplace=True)
customer_details.dropna(
    how="any", subset=["distance_from_store", "gender", "credit_score"], inplace=True
)
print(customer_details.isna().sum())

# INSERT PLACEHOLDER VALUE, INSTEAD OF DROPPING

# Creating a mock dataframe
import numpy as np

df = pd.DataFrame(
    data=[
        [1, 4],
        [2, np.nan],
        [4, 7],
        [np.nan, np.nan],
        [5, 1],
        [np.nan, np.nan],
        [7, 2],
    ],
    columns=["A", "B"],
)
print(df)
print()
print(df.isna().sum())

# apply 0 to all missing value in column A (BUT, KEEING IN MIND ASSIGNING 0 without any reason is not good)
#df["A"] = df["A"].fillna(value=0)
#print()
#print(df)

# Instead of assigning 0, lets assign a impute value

impute_value = df['A'].mean()
df['A'] = df['A'].fillna(value=impute_value)
print()
print(df)


