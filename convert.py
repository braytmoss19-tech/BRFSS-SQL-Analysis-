import pyreadstat
import pandas as pd

df, meta = pyreadstat.read_xport('/Users/bray-yonmoss/Downloads/LLCP2023.XPT', encoding='latin1')

df.to_csv('/Users/bray-yonmoss/Downloads/brfss_2023.csv', index=False)
print("Done! Rows:", len(df))
