import openpyxl
import pandas as pd

df = pd.read_excel('sample1.xlsx')

col1 = df.iloc[:,0]
col2 = df.iloc[:,1]
col3 = df.iloc[:,2]

seperator = col1.isna() & col2.isna() & col3.isna()

blocks = []
start = 0

for idx, is_sep in enumerate(seperator):
    if is_sep:
        block = df.iloc[start:idx,:].dropna(how='all')
        if not block.empty:
            blocks.append(block)
        start = idx + 1

for i in blocks:
    print(i.to_string())