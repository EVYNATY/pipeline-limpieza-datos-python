import pandas as pd

df_parquet =r'C:\Users\Administrator\Desktop\Transformacion\prueba_limpia.parquet'
#Leer archivo
df = pd.read_parquet(df_parquet)

print(df.head(10))
  