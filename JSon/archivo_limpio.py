 import pandas as pd
import random #Genera valores aleatorios
from datetime import datetime
import locale

locale.setlocale(locale.LC_TIME, 'Spanish_Spain') 

 
#Declarar  Lista vacía para almacenar las filas generadas
lista = []

#Lista Fechas 
fechas_factura = ["12-10-24", "08/02/2020", "", "mayo-2023", "2023/06/24"]

# Función para convertir fechas a formato yyyy-mm-dd
def convertir_fecha(fecha):
    try:
        #Comprobar si la fecha está vacía eliminando espacios al comienzo y al final(strip)
        #  y devuelve un 0 cuando el campo o fecha es inválido
        if fecha.strip() == "":
            return "0" 
        # Verificar y convertir según formatos comunes
        if "-" in fecha and len(fecha.split("-")[0]) == 2:  # Caso dd-mm-yy
            return datetime.strptime(fecha, "%d-%m-%y").strftime("%Y-%m-%d")
        elif "/" in fecha:  # Caso dd/mm/yyyy o yyyy/mm/dd
            return datetime.strptime(fecha, "%d/%m/%Y").strftime("%Y-%m-%d")
        elif "-" in fecha and "mayo" in fecha.lower():  # Caso texto-mes-yyyy
            #Asignar día por defecto si falta
            fecha_completa = f"01-{fecha}"
            return datetime.strptime(fecha_completa, "%d-%B-%Y").strftime("%Y-%m-%d")
        else:  # Manejar otros casos o vacíos
            return "0"
    except ValueError:
        return "0"  # Retornar vacío si el formato es inválido

#Lista facturas
valores_factura = [" 5200", " ", "3520", "4870 ", "840"]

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
    
    #Seleccionar fecha aleatoria
    fecha_factura = convertir_fecha(random.choice(fechas_factura))

    #Seleccionar valor aleatorio
    valor_factura = random.choice(valores_factura)  

    #Crear la lista con valores aleatorios
    lista.append([nombre, email, producto, fecha_factura, valor_factura])

    #Crear el DataFrame
df = pd.DataFrame(lista,columns=['Nombre', 'Email','Producto','Fecha_Factura', 'Valor_Factura'])

for column in df.columns:
   df[column] = df[column].astype(str).str.strip() #Quitando los espacios al inicio y final del registro

   if column != 'Valor_Factura':
      df[column] = df[column].str.lower()
df['Valor_Factura'] = pd.to_numeric(df["Valor_Factura"], errors='coerce').fillna(0).astype(int)        

#Guardar el dataframe como archivo JSON
archivo_json = r"C:\Users\Administrator\Desktop\ITVIS SPA\Data_python\JSon\facturas_random_limpio.json"

df.to_json(archivo_json, orient="records", indent=4, force_ascii=False)

print("Archivo JSON generado : {archivo_json}")
