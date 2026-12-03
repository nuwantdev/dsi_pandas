# ===============================================================================
# Dealing with Duplicate Data
# ===============================================================================

import pandas as pd

my_dict = {
    "customer_id":[1,1,2,2,3],
    "transaction_id":[101,102,103,103,104]
}

my_df = pd.DataFrame(my_dict)
print(my_df)

print()
print(my_df.duplicated())
print('Duplicated count: ',my_df.duplicated().sum())

# targeting the column
print()
print(my_df['customer_id'].duplicated())

# Retrieve duplicate rows
condition = my_df.duplicated()
print()
print(my_df.loc[condition])

# Keep the first record as duplicate
my_df.duplicated(keep='first')
# Keep the last record as duplicate
my_df.duplicated(keep='last')
# consider both as duplicates
# Keep the first record as duplicate
my_df.duplicated(keep=False)


# DROPING DUPLICATES    

my_df.drop_duplicates(inplace=True)
print()
print(my_df)

