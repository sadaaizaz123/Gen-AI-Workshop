import pandas as pd
data = {"Name": ["Abhishek", "John", "Alice"], "Age": [25, 30, 22]}
df = pd.DataFrame(data)
df = pd.read_csv('test.csv')
print(df.head())