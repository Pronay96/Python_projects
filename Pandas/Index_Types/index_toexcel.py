import pandas as pd
import openpyxl
from Index_Types import (numeric_index, categorical_index, interval_index, multi_index, datetime_index, timedelta_index,
                         period_index)

df1 = numeric_index.df
df2 = categorical_index.df
df3 = interval_index.df
df4 = multi_index.df
df5 = datetime_index.df
df6 = timedelta_index.df
df7 = period_index.df

if __name__ == "__main__":
    # Writing to excel
    with pd.ExcelWriter('Index.xlsx', engine='openpyxl') as writer:
        print("Writing into Excel...")
        df1.to_excel(writer, sheet_name='Numeric_Index')
        df2.to_excel(writer, sheet_name='Categorical_Index')
        df3.to_excel(writer, sheet_name='Interval_Index')
        df4.to_excel(writer, sheet_name='Multi_Index')
        df5.to_excel(writer, sheet_name='Datetime_Index')
        df6.to_excel(writer, sheet_name='Timedelta_Index')
        df7.to_excel(writer, sheet_name='Period_Index')
        print("Excel write completed...")
