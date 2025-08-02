import pandas as pd

archivo = r'C:\Users\Administrator\Desktop\Transformacion\datos_random.xlsx'

df = pd.read_excel(archivo)

#Validar y convertir fechas a formato 'dd/mm/aaaa'
def convertir_fecha(
        fecha):
    if pd.isnull(fecha): #Si el campo está vacío
       return ''
    try: #Convertir a fecha 
        return pd.to_datetime(df[fecha], dayfirst=True).strftime('%d/%m/%Y')
    except ValueError:
        return '' #Si no es convertible dejar como cadena vacía
    
      #Limpiar los datos
for column in df.columns:
    #Quitar espacios en blanco al inicio y al final
    df[column] = df[column].astype(str).str.strip()

    #Convertir a minúsculas solo para columnas alfanumericas o texto
    if not pd.api.types.is_numeric_dtype(df[column]):
        df[column] = df[column].str.lower()

    #Reemplazar valores vacíos con 0 o ' '
    if pd.api.types.is_numeric_dtype(df[column]):
        df[column] = pd.to_numeric(df[column], errors='coerce').fillna(0).astype(int)
    else:
        df[column] = df[column].replace('nan', '').fillna('')

#Validar y convertir las fechas en la columna fecha_factura
if 'fecha_factura' in df.columns:
    df['fecha_factura'] = df['fecha_factura'].apply(convertir_fecha)

#'Valor-factura' , con 0 en campos vacios 
if 'Valor_factura' in df.columns:
    df['Valor_factura'] = pd.to_numeric(df['Valor_factura'], errors='coerce').fillna(0).astype(int)    

#Guardar archivo limpio
archivo_limpio = r'C:\Users\Administrator\Desktop\Transformacion\prueba_limpia.xlsx'

#EXCEL
df.to_excel(archivo_limpio, index=False) 
#CSV
df.to_csv('prueba_limpia.csv', index=False)
#PARQUET
df.to_parquet('prueba_limpia.parquet', index=False)


print("Archivo limpio guardado en: {archivo_limpio} y como 'prueba_limpia.csv' y 'prueba_limpia.parquet'")

