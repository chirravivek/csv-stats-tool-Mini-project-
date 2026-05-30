import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv("data.csv")

print(df.head())

print("\nMean:")
print(df.mean(numeric_only=True))

print("\nMedian:")
print(df.median(numeric_only=True))

print("\nCorrelation:")
print(df.corr(numeric_only=True))

for col in df.select_dtypes(include=np.number).columns:
    plt.hist(df[col])
    plt.title(col)
    plt.show()