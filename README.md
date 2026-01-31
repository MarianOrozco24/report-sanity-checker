# Data Validator - Validador de Datos

Script en Python para validar archivos CSV y XLSX, detectando duplicados y valores nulos.

## 📋 Características

- ✅ Soporta archivos **CSV** y **XLSX/XLS**
- 🔍 Detecta **filas duplicadas** completas
- 📊 Identifica **valores nulos** por columna
- 📈 Genera reportes detallados con estadísticas
- 💾 Exporta problemas encontrados a archivos CSV
- 🌐 Maneja múltiples encodings para archivos CSV

## 🚀 Instalación

Primero, instala las dependencias necesarias:

```bash
pip install pandas openpyxl
```

## 📖 Uso

### Uso básico

Para analizar un archivo y ver el reporte en pantalla:

```bash
python data_validator.py archivo.csv
```

o con un archivo Excel:

```bash
python data_validator.py datos.xlsx
```

### Exportar resultados

Para exportar los duplicados y resumen de nulos a archivos CSV:

```bash
python data_validator.py archivo.csv --export
```

### Especificar directorio de salida

Para guardar los resultados en un directorio específico:

```bash
python data_validator.py archivo.csv --export --output-dir ./mis_resultados
```

## 📊 Ejemplo de Reporte

```
======================================================================
REPORTE DE VALIDACIÓN DE DATOS
======================================================================
Archivo: ejemplo_datos.csv
Formato: .CSV
======================================================================

📊 INFORMACIÓN GENERAL
   Total de filas: 10
   Total de columnas: 5
   Columnas: nombre, edad, ciudad, salario, departamento

🔍 ANÁLISIS DE DUPLICADOS
   Total de filas: 10
   Filas duplicadas: 3
   Filas únicas: 7
   Porcentaje de duplicados: 30.00%

   ⚠️  Se encontraron 3 filas duplicadas

🔍 ANÁLISIS DE VALORES NULOS
   Total de valores nulos: 4
   Porcentaje general de nulos: 8.00%
   Columnas afectadas: 3 de 5

   📋 Detalle por columna:
      • ciudad: 2 nulos (20.00%)
      • salario: 1 nulos (10.00%)
      • departamento: 1 nulos (10.00%)
======================================================================
```

## 🎯 Casos de Uso

Este script es útil para:

- **Validación de reportes** antes de presentarlos
- **Control de calidad** de datos
- **Limpieza de datos** identificando problemas
- **Auditoría** de bases de datos exportadas
- **Preparación de datos** para análisis

## 📁 Archivos Exportados

Cuando usas la opción `--export`, el script genera:

1. **`{archivo}_duplicates.csv`**: Todas las filas duplicadas encontradas
2. **`{archivo}_null_summary.csv`**: Resumen de valores nulos por columna

Por defecto, los archivos se guardan en `./validation_results/`

## 🔧 Opciones Disponibles

```
python data_validator.py --help
```

- `file`: Ruta al archivo a validar (requerido)
- `--export`, `-e`: Exportar problemas a archivos CSV
- `--output-dir`, `-o`: Directorio de salida para resultados

## 💡 Ejemplo Práctico

Incluido en este proyecto hay un archivo `ejemplo_datos.csv` con datos de prueba. Pruébalo:

```bash
python data_validator.py ejemplo_datos.csv --export
```

## 📝 Notas

- El script detecta automáticamente el encoding de archivos CSV
- Los duplicados se identifican comparando todas las columnas
- Los porcentajes se calculan sobre el total de filas/celdas
- Compatible con Python 3.6+

## 🤝 Contribuciones

¿Encontraste un bug o tienes una sugerencia? ¡Abre un issue!
