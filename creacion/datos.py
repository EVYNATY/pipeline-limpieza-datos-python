import pandas as pd
import random #Genera valores aleatorios
from datetime import datetime, timedelta #Manejar y calcular fecha aleatorias dentro de un rango

#Declarar  Lista vacía para almacenar las filas generadas
lista = []
 
#Recorrer la lista y crear 200 filas y guardar datos aleatorios
for _ in range(200):
    #Crear nombre aleatorio
    nombres= ["Gabriela", "pedro","IngrId","marta","JUAN"]
    apellido=["Ramirez","GONZALEZ", "lOpez","Oyarzun","gomez"]
    nombre = f"{random.choice(nombres)} {random.choice(apellido)}"

    #Crear dominios de mail
    dominio=["gmail.com","hotmail.com","live.cl","yahoo.com","outlook.com"]
    email= f"{nombre.replace(' ','.')}@{random.choice(dominio)}" #Reemplazar espacios por puntos

    #Crear productos aleatorios
    productos =["eSTUCHE", "LAPIZ", "agenda", "plumon", "CUaderno"]
    producto = random.choice(productos)
    
    #Crear fecha aleatoria y con formato aaaa/mm/dd
    start_date = datetime(2020, 1, 1) #Objeto que representa el 1 de enero
    end_date = datetime(2024,12,31) #Objeto que representa el 31 de diciembre
    random_days = random.randint(0,(end_date-start_date).days)#Calcula el numero total de dias entre la fecha de inicio y termino
    fecha_factura =(start_date + timedelta(days=random_days)).strftime('%Y/%m/%d')

    #Crear valor factura aleatorio
    valor_factura =random.randint(100,10000)

    #Crear la lista con valores aleatorios
    lista.append([nombre, email, producto, fecha_factura, valor_factura])

    #Crear el DataFrame
df = pd.DataFrame(lista,columns=['Nombre', 'Email','Producto','Fecha_Factura', 'Valor_Factura'])

#Validaciones y limpieza
#for column in df.columns:
   #df[column] = df[column].astype(str).str.strip() #Quitando los espacios al inicio y final del registro

    #if column != 'Valor_Factura':
     #   df[column] = df[column].str.lower()
#df['Valor_Factura'] = pd.to_numeric(df["Valor_Factura"], errors='coerce').fillna(0).astype(int)        

#Guardar archivo como xlsx,csv, txt
archivo_excel = r'C:\Users\Administrator\Desktop\Transformacion\datos_random.xlsx'
df.to_excel(archivo_excel, index=False)

archivo_csv = r'C:\Users\Administrator\Desktop\Transformacion\datos_random.csv'
df.to_csv(archivo_csv, index=False)

archivo_txt = r'C:\Users\Administrator\Desktop\Transformacion\datos_random.txt'
df.to_csv(archivo_txt, index=False, sep='\t')

print(f"Archivos generados con exito en las siguientes rutas: \n - Excel: {archivo_excel} \n -CSV: {archivo_csv} \n -TXT: {archivo_txt}")

