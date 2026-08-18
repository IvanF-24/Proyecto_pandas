
# 📊 Sistema de Análisis Empresarial con Pandas

---

## 📋 Información del Proyecto

| Campo                   | Valor                                                                        |
| ----------------------- | ---------------------------------------------------------------------------- |
| **Módulo**       | Ciencia de Datos con Python                                                  |
| **Programa**      | Análisis y Desarrollo de Software (ADSO)                                    |
| **Sesión**       | 4 – Pandas: Series, DataFrames, lectura y escritura de archivos CSV y Excel |
| **Duración**     | 4 horas                                                                      |
| **Modalidad**     | Trabajo colaborativo – equipos de 2 a 3 aprendices                          |
| **Fecha límite** | Martes 18 de agosto de 2026, 5:00 PM                                         |
| **Instructor**    | Efren Moreno Valoyes                                                         |

---

## 🎯 Objetivo

Desarrollar una aplicación en Python utilizando Pandas para cargar, explorar, analizar y generar reportes a partir de información empresarial almacenada en archivos CSV y Excel, aplicando Series, DataFrames, filtros, funciones y buenas prácticas de programación.

---

## 🏢 Situación Problema

La empresa **DataAnalytics Colombia S.A.S.** tiene información de sus operaciones almacenada en diferentes archivos. Actualmente los empleados realizan los análisis manualmente en Excel, lo que genera:

- ❌ Errores en los cálculos
- ❌ Duplicidad de información
- ❌ Pérdida de tiempo
- ❌ Dificultad para generar indicadores
- ❌ Problemas para actualizar los reportes

La empresa desea implementar un pequeño sistema desarrollado en Python y Pandas que permita cargar, analizar y generar reportes automáticamente.

---

## 📁 Estructura del Proyecto

proyecto-pandas/
│
├── data/
│ ├── clientes.csv # 35 registros de clientes
│ ├── productos.xlsx # 25 registros de productos
│ └── ventas.csv # 120 registros de ventas
│
├── src/
│ └── analysis.py # Código principal del sistema
│
├── reports/
│ └── reporte_final.xlsx # Reporte generado automáticamente
│
├── generar_ventas.py # Script para generar datos de ventas
├── requirements.txt # Dependencias del proyecto
└── README.md # Documentación del proyecto

text

---

## 🚀 Requerimientos Funcionales

### 1. Carga de Información

- Lectura de los tres archivos utilizando Pandas
- Verificación de carga correcta de los datos
- Manejo de excepciones y validación de archivos
- Renombrar columnas automáticamente para estandarización

### 2. Exploración de Datos

- Cantidad de registros por archivo
- Número de columnas y nombres
- Tipos de datos de cada columna
- Primeros 5 y últimos 5 registros
- Cantidad de valores nulos por columna

### 3. Análisis de Ventas

- Total de ventas
- Promedio de venta
- Venta máxima
- Venta mínima
- Número de transacciones

### 4. Análisis de Clientes

- Cliente con mayor número de compras
- Cliente que más dinero ha gastado
- Ciudad con mayor número de clientes
- Promedio de compra por cliente

### 5. Análisis de Productos

- Producto más vendido
- Producto menos vendido
- Producto con mayor ingreso
- Producto con menor ingreso

### 6. Generación de Reporte

- Archivo `reporte_final.xlsx`
- Hojas: Resumen, Ventas, Clientes, Productos, Analisis Ventas

---

## 🔧 Requisitos Técnicos

- ✅ Python 3.8 o superior
- ✅ Pandas 1.5.3 o superior
- ✅ openpyxl 3.1.2 o superior
- ✅ Uso de Series y DataFrames
- ✅ Lectura de archivos CSV y Excel
- ✅ Generación de archivos Excel
- ✅ Modularización del código con funciones
- ✅ Validación de información cargada
- ✅ Nombres descriptivos de variables y funciones
- ✅ Comentarios en el código
- ✅ Buenas prácticas de programación

---

## 📊 Funciones de Pandas Investigadas

Se investigaron y aplicaron las siguientes funciones de Pandas:

| N° | Función                    | Descripción                                 | Uso en el Proyecto                                |
| --- | --------------------------- | -------------------------------------------- | ------------------------------------------------- |
| 1   | **value_counts()**    | Cuenta la frecuencia de valores únicos      | Distribución de ciudades y frecuencia de compras |
| 2   | **unique()**          | Retorna valores únicos de una columna       | Listar ciudades únicas de clientes               |
| 3   | **drop_duplicates()** | Elimina filas duplicadas                     | Obtener clientes únicos por ciudad               |
| 4   | **rename()**          | Renombra columnas de un DataFrame            | Estandarizar nombres de columnas                  |
| 5   | **astype()**          | Cambia el tipo de datos de una columna       | Convertir IDs a string                            |
| 6   | **groupby()**         | Agrupa datos para operaciones por categoría | Calcular ventas por ciudad, cliente y producto    |

---
