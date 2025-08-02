import os
import pandas as pd
import random  # Genera valores aleatorios
from datetime import datetime
import locale

locale.setlocale(locale.LC_TIME, 'Spanish_Spain')

# Declarar Lista vacía para almacenar las filas generadas
lista = []

# Lista Fechas
fechas_factura = ["12-10-24", "08/02/2020","", "mayo-2023", "2023/06/24"]

# Función para convertir fechas a formato yyyy-mm-dd
def convertir_fecha(fecha, row_num):
    try:
        # Manejo de fechas vacías
        if fecha.strip() == "":
            return ""  # Representar fecha vacía con ""
        # Verificar y convertir según formatos comunes
        if "-" in fecha and len(fecha.split("-")[0]) == 2:  # Caso dd-mm-yy
            return datetime.strptime(fecha, "%d-%m-%y").strftime("%Y-%m-%d")
        
        elif "/" in fecha and len(fecha.split("/")[0]) == 4:  # Caso yyyy/mm/dd
            return datetime.strptime(fecha, "%Y/%m/%d").strftime("%Y-%m-%d")
        
        elif "/" in fecha:  # Caso dd/mm/yyyy o yyyy/mm/dd
            return datetime.strptime(fecha, "%d/%m/%Y").strftime("%Y-%m-%d")
        
        elif "-" in fecha and any(mes in fecha.lower() for mes in [
            "enero", "febrero", "marzo", "abril", "mayo", "junio",
            "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"
        ]):
            return "" 
        else:  # Manejar otros casos
            raise ValueError(f"Formato de fecha no reconocido: {fecha}")
    except ValueError as e:
        print(f"Error en la fila {row_num}: {str(e)}")
        raise  # Detener la ejecución

# Función para validar valores de factura
def validar_valor_factura(valor, row_num):
    try:
        valor = valor.strip()  # Eliminar espacios
        if valor == "":
            return 0  # Representar valor vacío con 0
        valor_numerico = int(valor)
        if valor_numerico < 0:
            raise ValueError(f"El valor de la factura no puede ser negativo: {valor}")
        return valor_numerico
    except ValueError as e:
        print(f"Error en la fila {row_num}: Valor no válido: '{valor}' no se pudo convertir a entero.") 
        raise ValueError(f"Error en la fila {row_num}: Valor no válido: '{valor}' no se pudo convertir a entero.")
 
# Lista facturas
valores_factura = ["5200", " ", "3520", "4870", "840", "1200"]

try:
    # Recorrer la lista y crear 200 filas y guardar datos aleatorios
    for i in range(200):
        # Crear nombre aleatorio
        nombres = ["Gabriela", "pedro", "IngrId", "marta", "JUAN"]
        apellido = ["Ramirez", "GONZALEZ", "lOpez", "Oyarzun", "gomez"]
        nombre = f"{random.choice(nombres)} {random.choice(apellido)}"

        # Crear dominios de mail
        dominio = ["gmail.com", "hotmail.com", "live.cl", "yahoo.com", "outlook.com"]
        email = f"{nombre.replace(' ', '.')}@{random.choice(dominio)}"  # Reemplazar espacios por puntos

        # Crear productos aleatorios
        productos = ["eSTUCHE", "LAPIZ", "agenda", "plumon", "CUaderno"]
        producto = random.choice(productos)

        # Seleccionar fecha aleatoria
        fecha_seleccionada = random.choice(fechas_factura)
        fecha_factura = convertir_fecha(fecha_seleccionada, i + 1)

        # Seleccionar valor aleatorio
        valor_seleccionado = random.choice(valores_factura)
        valor_factura = validar_valor_factura(valor_seleccionado, i + 1)

        # Crear la lista con valores aleatorios
        lista.append([nombre, email, producto, fecha_factura, valor_factura])

    # Crear el DataFrame
    df = pd.DataFrame(lista, columns=['Nombre', 'Email', 'Producto', 'Fecha_Factura', 'Valor_Factura'])

    for column in df.columns:
        df[column] = df[column].astype(str).str.strip()  # Quitando los espacios al inicio y final del registro
        if column != 'Valor_Factura':
            df[column] = df[column].str.lower()
    df['Valor_Factura'] = pd.to_numeric(df["Valor_Factura"], errors='coerce').fillna(0).astype(int)

    # Guardar el DataFrame como archivo CSV
    archivo_parquet = r"C:\Users\Administrator\Desktop\ITVIS SPA\Data_python\Parquet\datos_limpios2.parquet"

     #Verificar si la carpeta existe
    carpeta = os.path.dirname(archivo_parquet)
    if not os.path.exists(carpeta):
        raise FileNotFoundError(f"La ruta '{carpeta}' no existe. Crear ruta correcta antes de guardar el archivo")
    
    #Validar la extensión del archivo
    if not archivo_parquet.endswith('.parquet'):
        raise ValueError(f"La extensión del archivo '{archivo_parquet}' no es válida. Use '.csv'")  

    try:
        df.to_parquet(archivo_parquet, index=False)
        print(f"Archivo Parquet generado: {archivo_parquet}")

    except PermissionError:
        print(f"Error: No se tienen permisos para escribir en la ruta '{archivo_parquet}'.")    

except Exception as e:
    print(f"Se encontró un error y el programa se detuvo: {str(e)}")

