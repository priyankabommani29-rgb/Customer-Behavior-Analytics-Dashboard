import pandas as pd
df = pd.read_csv('customer_shopping_behavior.csv')
print(df.head())
print(df.info())
print(df.describe()) #summary statics of only numerical columns
print(df.describe(include = 'all')) #summary statics of both numerical and categorical columns
print(df.isnull().sum()) #checking null values
df['Review Rating'] = df.groupby('Category')['Review Rating'].transform(
    lambda x: x.fillna(x.median())
)

print(df['Review Rating'])