import pandas as pd

df = pd.read_csv("ventas.csv")
print(df)

print(df.info())
print(df.describe())

print(df.head())  # Primeras filas
print(df.tail())  # Últimas filas