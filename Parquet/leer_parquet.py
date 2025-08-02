import pandas as pd

df_excel =r'C:\Users\Administrator\Desktop\ITVIS SPA\Data_python\z_pruebas_python\datos_random.xlsx'
#Leer archivo
df = pd.read_excel(df_excel)

print(df.tail(20))
 

#print(df.dtypes)
#print("Nombres originales de las columnas:", df.columns)

