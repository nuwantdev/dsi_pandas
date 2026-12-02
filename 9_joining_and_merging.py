# ===============================================================================
# JOINING & MERGING
# ===============================================================================
import pandas as pd

df_a = pd.DataFrame({
    "A":[1,2,3],
    "B":[4,5,6]
})

df_b = pd.DataFrame({
    "C":[1,2,3],
    "D":[4,5,6]
})


print(df_a)
print()
print(df_b)

# JOINING

df_c = pd.concat([df_a,df_b], axis=1) # column-wise, operationally it means row-wise
print(df_c)
print()

df_c = pd.concat([df_a,df_b], axis=0) # row-wise, operationally it means column-wise
print(df_c)
print()

# MERGING

df_1 = pd.DataFrame({
    "user_id":[1,2,3,5,7],
    "age":[41,15,60,18,29]
})

df_2= pd.DataFrame({
    "user_id":[1,2,3,4,5],
    "gender":['m','f','f','f','m']
})

print(df_1)
print()
print(df_2)


# INNER MERGE
df_3=pd.merge(df_1,df_2, how='inner',on='user_id')
print(df_3)

# OUTER JOIN
df_5=pd.merge(df_1,df_2, how='outer', on='user_id')
print(df_5)

# LEFT JOIN
df_4=pd.merge(df_1,df_2, how='left', on='user_id')
print(df_4)

# JOIN ON MULTIPLE COLUMNS
# df_4=pd.merge(df_1,df_2, how='left', on=['user_id','column_name'])


# What if the merging column names have different names?
# renaming the df_2 user_id column to customer_id 

df_2.rename(columns={
    "user_id":"customer_id"
}, inplace=True)

print(df_2)

df_6 = pd.merge(df_1,df_2,how='inner',left_on='user_id', right_on="customer_id")
print(df_6)

