
# 🧼 Generación y Limpieza de Datos Simulados

Este proyecto simula un flujo completo de trabajo de ingeniería de datos, desde la creación de un dataset sucio hasta su limpieza, transformación y exportación en múltiples formatos. El objetivo es demostrar habilidades en manipulación de datos usando Python y pandas.

---

## 📁 Estructura del proyecto

```
📂 datos-limpieza/
├── datos.py                  # Genera dataset sucio con datos aleatorios
├── data_prueba.py           # Limpia y transforma el dataset
├── leer.ipynb               # Exploración inicial en Jupyter Notebook
├── /csv                     # Salidas limpias en formato .csv
├── /xlsx                    # Salidas limpias en formato .xlsx
├── /json                    # (Opcional) Salidas en .json
├── /txt                     # Salidas limpias en .txt (tabulado)
├── README.md                # Este archivo
```

---

## 🧪 1. Generación de datos sucios (`datos.py`)

Este script genera un archivo con 200 registros ficticios que simulan una tabla de ventas.  
Incluye campos como:
- Nombre del cliente
- Correo electrónico
- Producto comprado
- Fecha de la factura (en distintos formatos)
- Monto de la factura

Los datos se guardan inicialmente en formatos:
- `.xlsx`
- `.csv`
- `.txt` (separado por tabulaciones)

---

## 🧹 2. Limpieza y transformación (`data_prueba.py`)

Este script toma el archivo generado y realiza las siguientes transformaciones:
- Elimina espacios en blanco al inicio y fin de cada campo
- Convierte todos los textos a minúsculas
- Corrige fechas al formato `dd/mm/yyyy`
- Reemplaza valores vacíos con 0 o cadenas vacías según corresponda
- Valida tipos de datos (números y fechas)
- Exporta el archivo limpio a:
  - `.xlsx`
  - `.csv`
  - `.parquet`

---

## 📒 3. Exploración inicial (`leer.ipynb`)

El notebook se utilizó para realizar una prueba de concepto, inspección inicial de los datos, identificar errores y planificar reglas de limpieza.

---

## 💡 Tecnologías utilizadas

- Python 3
- pandas
- Jupyter Notebook (para pruebas)
- openpyxl (para archivos Excel)
- parquet (opcional)

---

## 🚀 Cómo ejecutar

1. Asegúrate de tener Python y las siguientes librerías:
```bash
pip install pandas openpyxl pyarrow
```

2. Ejecuta el script para generar los datos:
```bash
python datos.py
```

3. Luego, ejecuta el script para limpiar los datos:
```bash
python data_prueba.py
```

4. Los archivos limpios aparecerán en sus respectivas carpetas (`csv`, `xlsx`, etc.).

---

## 📌 Notas

- El proyecto fue creado con fines de práctica y aprendizaje en ingeniería de datos.
- Puede ser expandido fácilmente para integrarse con AWS S3, bases de datos, o pipelines automatizados.

---

## ✍️ Autor

**Evelyn Paz Fernández**  
Técnico en Informática | Data Engineer  
[LinkedIn](https://www.linkedin.com/in/evelynpazfernandez/) | [GitHub](https://github.com/EVYNATY)
