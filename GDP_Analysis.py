import pandas as pd  # pyright: ignore[reportMissingModuleSource]
import numpy as np  # pyright: ignore[reportMissingImports]
import matplotlib.pyplot as plt  # pyright: ignore[reportMissingModuleSource]

url = "https://web.archive.org/web/20230902185326/https://en.wikipedia.org/wiki/List_of_countries_by_GDP_%28nominal%29"
tables = pd.read_html(url)
df = tables[3]
df.columns = range(df.shape[1]) 
df = df[[0,2]]
df = df.iloc[1:11,:]
df.columns = ['Country', 'GDP (US$ million)']
df['GDP (US$ million)'] = df['GDP (US$ million)'].str.replace(',', '').astype(int)
df['GDP (US$ million)'] = df['GDP (US$ million)'] / 1000
df[['GDP (US$ million)']] = np.round(df[['GDP (US$ million)']], 2)
df.rename(columns = {'GDP (US$ million)' : 'GDP (Billion USD)'}, inplace=True)

df.to_csv("Largest_economies2023.csv", index=False)

print(df)