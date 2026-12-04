# ===============================================================================
# Exporting Data
# ===============================================================================

import pandas as pd
import numpy as np

my_df = pd.DataFrame(
    {
        "A": [1, 2, 3],
        "B": ["one", np.nan, "three"],
        "C": ["useless1", "useless2", "useless3"],
    }
)

print(my_df)

# EXPORT TO CSV
# ---------------
my_df.to_csv("mydf_csv.csv", index=False)

# save specific columns
my_df.to_csv("mydf_csv.csv", index=False, columns=["A", "B"])

# removing columns/headers from the csv
my_df.to_csv("mydf_csv.csv", columns=["A", "B"], index=False, header=False)

# Adding a value for NaN
my_df.to_csv(
    "mydf_csv.csv", columns=["A", "B"], index=False, header=False, na_rep="MISSING"
)

# save as a text file
my_df.to_csv("mydf.txt", index=False, na_rep="null", columns=["A", "B"])

# save as a tab seperated text file
my_df.to_csv("mydf_tab.txt", index=False, na_rep="null", columns=["A", "B"], sep="\t")

# EXPORT TO EXCEL
# ---------------

my_df.to_excel(
    "mydf_excel.xlsx",
    sheet_name="mydf_123",
    columns=["A", "B"],
    na_rep="null",
    index=False,
)

# save to multiple sheets
my_new_df = 3 * my_df

with pd.ExcelWriter("new_excel.xlsx") as file_writer:
    my_df.to_excel(
        file_writer,
        sheet_name="mydf_123",
        columns=["A", "B"],
        na_rep="null",
        index=False,
    )
    my_new_df.to_excel(
        file_writer,
        sheet_name="mydf_467",
        columns=["A", "B"],
        na_rep="null",
        index=False,
    )
