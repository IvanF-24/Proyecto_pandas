import pandas as pd
import os
from datetime import datetime

def obtener_rutas():
    """
    Detecta automáticamente la estructura del proyecto
    """
    # Obtener el directorio donde está este script
    script_dir = os.path.dirname(os.path.abspath(__file__))
    
    # Intentar diferentes ubicaciones para la carpeta data
    posibles_data_paths = [
        os.path.join(script_dir, '..', 'data'),  # src/../data
        os.path.join(script_dir, 'data'),        # src/data
        os.path.join(os.getcwd(), 'data'),       # directorio actual/data
        os.path.join(os.getcwd(), '..', 'data'), # directorio actual/../data
    ]
    
    data_path = None
    for path in posibles_data_paths:
        if os.path.exists(path):
            data_path = path
            break
    
    if data_path is None:
        raise Exception("No se encontró la carpeta 'data' en ninguna ubicación esperada")
    
    # La carpeta reports está al mismo nivel que data
    reports_path = os.path.join(os.path.dirname(data_path), 'reports')
    os.makedirs(reports_path, exist_ok=True)
    
    return data_path, reports_path

# Configurar rutas
DATA_PATH, REPORTS_PATH = obtener_rutas()

def cargar_datos():
    """
    Función para cargar los archivos de datos
    Returns: DataFrames de clientes, productos y ventas
    """
    try:
        # Definir rutas completas de los archivos
        clientes_file = os.path.join(DATA_PATH, 'clientes.csv')
        productos_file = os.path.join(DATA_PATH, 'productos.xlsx')
        ventas_file = os.path.join(DATA_PATH, 'ventas.csv')
        
        print(f"📁 Directorio de datos: {DATA_PATH}")
        print(f"📄 Buscando archivos...")
        
        # Verificar si los archivos existen
        for file_path in [clientes_file, productos_file, ventas_file]:
            if not os.path.exists(file_path):
                raise FileNotFoundError(f"No se encuentra: {file_path}")
        
        # Carga de archivos
        print("📂 Cargando clientes...")
        clientes = pd.read_csv(clientes_file)
        
        print("📂 Cargando productos...")
        productos = pd.read_excel(productos_file)
        
        print("📂 Cargando ventas...")
        ventas = pd.read_csv(ventas_file)
        
        # ============ OPCIÓN 2: RENOMBRAR COLUMNAS ============
        # Renombrar columnas en ventas
        if 'total_venta' in ventas.columns:
            ventas = ventas.rename(columns={'total_venta': 'total'})
            print("✅ Columna 'total_venta' renombrada a 'total'")
        
        if 'id_venta' in ventas.columns and 'id_venta' not in ventas.columns:
            ventas = ventas.rename(columns={'id_venta': 'id_venta'})
        
        # Renombrar columnas en clientes si es necesario
        if 'id_cliente' in clientes.columns:
            # Ya está bien, no hacer nada
            pass
        
        # Renombrar columnas en productos si es necesario
        if 'id_producto' in productos.columns:
            # Ya está bien, no hacer nada
            pass
        
        # Mostrar las columnas finales para verificación
        print("\n📋 Columnas después de renombrar:")
        print(f"   Clientes: {list(clientes.columns)}")
        print(f"   Productos: {list(productos.columns)}")
        print(f"   Ventas: {list(ventas.columns)}")
        # ======================================================
        
        # Verificación de carga
        print("\n✅ Datos cargados correctamente")
        print(f"📊 Clientes: {len(clientes)} registros")
        print(f"📊 Productos: {len(productos)} registros")
        print(f"📊 Ventas: {len(ventas)} registros")
        
        return clientes, productos, ventas
    
    except FileNotFoundError as e:
        print(f"❌ Error: {e}")
        print("\n💡 Verifica que los archivos estén en la carpeta 'data'")
        print(f"   Ruta esperada: {DATA_PATH}")
        print("   Archivos necesarios:")
        print("   - clientes.csv")
        print("   - productos.xlsx")
        print("   - ventas.csv")
        return None, None, None
    except Exception as e:
        print(f"❌ Error al cargar datos: {e}")
        return None, None, None

def explorar_datos(df, nombre):
    """
    Función para explorar un DataFrame
    """
    print(f"\n📊 EXPLORANDO DATOS DE {nombre.upper()}")
    print("=" * 50)
    
    print(f"📌 Cantidad de registros: {len(df)}")
    print(f"📌 Cantidad de columnas: {len(df.columns)}")
    print(f"📌 Nombres de columnas: {list(df.columns)}")
    print(f"\n📌 Tipos de datos:")
    print(df.dtypes)
    print(f"\n📌 Primeros 5 registros:")
    print(df.head())
    print(f"\n📌 Últimos 5 registros:")
    print(df.tail())
    print(f"\n📌 Valores nulos por columna:")
    print(df.isnull().sum())
    print("=" * 50)

def analizar_ventas(ventas):
    """
    Análisis de ventas
    """
    print("\n💰 ANÁLISIS DE VENTAS")
    print("=" * 50)
    
    # Verificar que la columna 'total' existe
    if 'total' not in ventas.columns:
        print("❌ Error: No se encontró la columna 'total'")
        print(f"📋 Columnas disponibles: {list(ventas.columns)}")
        return {
            'total_ventas': 0,
            'promedio_venta': 0,
            'venta_maxima': 0,
            'venta_minima': 0,
            'num_transacciones': 0
        }
    
    total_ventas = ventas['total'].sum()
    promedio_venta = ventas['total'].mean()
    venta_maxima = ventas['total'].max()
    venta_minima = ventas['total'].min()
    num_transacciones = len(ventas)
    
    print(f"💰 Total de ventas: ${total_ventas:,.0f}")
    print(f"📊 Promedio de venta: ${promedio_venta:,.0f}")
    print(f"⬆️ Venta máxima: ${venta_maxima:,.0f}")
    print(f"⬇️ Venta mínima: ${venta_minima:,.0f}")
    print(f"📝 Número de transacciones: {num_transacciones}")
    
    return {
        'total_ventas': total_ventas,
        'promedio_venta': promedio_venta,
        'venta_maxima': venta_maxima,
        'venta_minima': venta_minima,
        'num_transacciones': num_transacciones
    }

def analizar_clientes(clientes, ventas):
    """
    Análisis de clientes
    """
    print("\n👥 ANÁLISIS DE CLIENTES")
    print("=" * 50)
    
    # Verificar columnas necesarias
    if 'id_cliente' not in clientes.columns:
        print("❌ Error: Columna 'id_cliente' no encontrada en clientes")
        return {}
    
    if 'id_cliente' not in ventas.columns:
        print("❌ Error: Columna 'id_cliente' no encontrada en ventas")
        return {}
    
    if 'total' not in ventas.columns:
        print("❌ Error: Columna 'total' no encontrada en ventas")
        return {}
    
    # Merge de ventas con clientes
    ventas_clientes = ventas.merge(clientes, left_on='id_cliente', right_on='id_cliente')
    
    # Cliente con mayor número de compras
    cliente_compras = ventas_clientes['id_cliente'].value_counts().idxmax()
    nombre_cliente_compras = clientes[clientes['id_cliente'] == cliente_compras]['nombre'].iloc[0]
    num_compras = ventas_clientes['id_cliente'].value_counts().max()
    
    # Cliente que más ha gastado
    cliente_gasto = ventas_clientes.groupby('id_cliente')['total'].sum().idxmax()
    nombre_cliente_gasto = clientes[clientes['id_cliente'] == cliente_gasto]['nombre'].iloc[0]
    total_gasto = ventas_clientes.groupby('id_cliente')['total'].sum().max()
    
    # Ciudad con mayor número de clientes
    ciudad_top = clientes['ciudad'].value_counts().idxmax()
    num_clientes_ciudad = clientes['ciudad'].value_counts().max()
    
    # Promedio de compra por cliente
    promedio_compra_cliente = ventas_clientes.groupby('id_cliente')['total'].mean().mean()
    
    print(f"👤 Cliente con más compras: {nombre_cliente_compras} ({num_compras} compras)")
    print(f"💰 Cliente que más gastó: {nombre_cliente_gasto} (${total_gasto:,.0f})")
    print(f"🏙️ Ciudad con más clientes: {ciudad_top} ({num_clientes_ciudad} clientes)")
    print(f"📊 Promedio de compra por cliente: ${promedio_compra_cliente:,.0f}")
    
    return {
        'cliente_mas_compras': nombre_cliente_compras,
        'cliente_mas_gasto': nombre_cliente_gasto,
        'ciudad_top': ciudad_top,
        'promedio_compra_cliente': promedio_compra_cliente
    }

def analizar_productos(productos, ventas):
    """
    Análisis de productos
    """
    print("\n📦 ANÁLISIS DE PRODUCTOS")
    print("=" * 50)
    
    # Verificar columnas necesarias
    if 'id_producto' not in productos.columns:
        print("❌ Error: Columna 'id_producto' no encontrada en productos")
        return {}
    
    if 'id_producto' not in ventas.columns:
        print("❌ Error: Columna 'id_producto' no encontrada en ventas")
        return {}
    
    if 'total' not in ventas.columns:
        print("❌ Error: Columna 'total' no encontrada en ventas")
        return {}
    
    # Merge de ventas con productos
    ventas_productos = ventas.merge(productos, left_on='id_producto', right_on='id_producto')
    
    # Producto más vendido (por cantidad)
    producto_mas_vendido = ventas_productos.groupby('id_producto')['cantidad'].sum().idxmax()
    nombre_producto_mas_vendido = productos[productos['id_producto'] == producto_mas_vendido]['nombre_producto'].iloc[0]
    cantidad_mas_vendido = ventas_productos.groupby('id_producto')['cantidad'].sum().max()
    
    # Producto menos vendido
    producto_menos_vendido = ventas_productos.groupby('id_producto')['cantidad'].sum().idxmin()
    nombre_producto_menos_vendido = productos[productos['id_producto'] == producto_menos_vendido]['nombre_producto'].iloc[0]
    cantidad_menos_vendido = ventas_productos.groupby('id_producto')['cantidad'].sum().min()
    
    # Producto con mayor ingreso
    ventas_productos['ingreso_total'] = ventas_productos['cantidad'] * ventas_productos['precio']
    producto_mayor_ingreso = ventas_productos.groupby('id_producto')['ingreso_total'].sum().idxmax()
    nombre_producto_mayor_ingreso = productos[productos['id_producto'] == producto_mayor_ingreso]['nombre_producto'].iloc[0]
    mayor_ingreso = ventas_productos.groupby('id_producto')['ingreso_total'].sum().max()
    
    # Producto con menor ingreso
    producto_menor_ingreso = ventas_productos.groupby('id_producto')['ingreso_total'].sum().idxmin()
    nombre_producto_menor_ingreso = productos[productos['id_producto'] == producto_menor_ingreso]['nombre_producto'].iloc[0]
    menor_ingreso = ventas_productos.groupby('id_producto')['ingreso_total'].sum().min()
    
    print(f"📈 Producto más vendido: {nombre_producto_mas_vendido} ({cantidad_mas_vendido} unidades)")
    print(f"📉 Producto menos vendido: {nombre_producto_menos_vendido} ({cantidad_menos_vendido} unidades)")
    print(f"💰 Producto con mayor ingreso: {nombre_producto_mayor_ingreso} (${mayor_ingreso:,.0f})")
    print(f"💸 Producto con menor ingreso: {nombre_producto_menor_ingreso} (${menor_ingreso:,.0f})")
    
    return {
        'producto_mas_vendido': nombre_producto_mas_vendido,
        'producto_menos_vendido': nombre_producto_menos_vendido,
        'producto_mayor_ingreso': nombre_producto_mayor_ingreso,
        'producto_menor_ingreso': nombre_producto_menor_ingreso
    }

def generar_reporte(clientes, productos, ventas, analisis_ventas, analisis_clientes, analisis_productos):
    """
    Genera el archivo reporte_final.xlsx con múltiples hojas
    """
    print("\n📄 GENERANDO REPORTE FINAL")
    print("=" * 50)
    
    # Crear el directorio reports si no existe
    os.makedirs(REPORTS_PATH, exist_ok=True)
    
    reporte_file = os.path.join(REPORTS_PATH, 'reporte_final.xlsx')
    
    try:
        with pd.ExcelWriter(reporte_file, engine='openpyxl') as writer:
            # Hoja: Resumen
            resumen = pd.DataFrame({
                'Métrica': ['Total Ventas', 'Promedio Venta', 'Venta Máxima', 'Venta Mínima', 
                           'Número Transacciones', 'Cliente más compras', 'Cliente más gasto',
                           'Ciudad más clientes', 'Promedio compra/cliente', 'Producto más vendido',
                           'Producto menos vendido', 'Producto mayor ingreso', 'Producto menor ingreso'],
                'Valor': [
                    f"${analisis_ventas['total_ventas']:,.0f}",
                    f"${analisis_ventas['promedio_venta']:,.0f}",
                    f"${analisis_ventas['venta_maxima']:,.0f}",
                    f"${analisis_ventas['venta_minima']:,.0f}",
                    f"{analisis_ventas['num_transacciones']}",
                    analisis_clientes.get('cliente_mas_compras', 'N/A'),
                    analisis_clientes.get('cliente_mas_gasto', 'N/A'),
                    analisis_clientes.get('ciudad_top', 'N/A'),
                    f"${analisis_clientes.get('promedio_compra_cliente', 0):,.0f}",
                    analisis_productos.get('producto_mas_vendido', 'N/A'),
                    analisis_productos.get('producto_menos_vendido', 'N/A'),
                    analisis_productos.get('producto_mayor_ingreso', 'N/A'),
                    analisis_productos.get('producto_menor_ingreso', 'N/A')
                ]
            })
            resumen.to_excel(writer, sheet_name='Resumen', index=False)
            
            # Hoja: Ventas
            ventas.to_excel(writer, sheet_name='Ventas', index=False)
            
            # Hoja: Clientes
            clientes.to_excel(writer, sheet_name='Clientes', index=False)
            
            # Hoja: Productos
            productos.to_excel(writer, sheet_name='Productos', index=False)
            
            # Hoja: Análisis de Ventas
            analisis_ventas_df = pd.DataFrame(list(analisis_ventas.items()), columns=['Indicador', 'Valor'])
            analisis_ventas_df.to_excel(writer, sheet_name='Analisis Ventas', index=False)
        
        print(f"✅ Reporte generado exitosamente en: {reporte_file}")
    
    except Exception as e:
        print(f"❌ Error al generar el reporte: {e}")

def funciones_investigadas(ventas, clientes, productos):
    """
    Muestra ejemplos de funciones de Pandas investigadas
    """
    print("\n🔍 FUNCIONES DE PANDAS INVESTIGADAS")
    print("=" * 50)
    
    # 1. value_counts() - Cuenta frecuencias de valores
    print("\n1️⃣ value_counts() - Frecuencia de ciudades:")
    print(clientes['ciudad'].value_counts())
    
    # 2. unique() - Valores únicos
    print("\n2️⃣ unique() - Ciudades únicas:")
    print(clientes['ciudad'].unique())
    
    # 3. drop_duplicates() - Eliminar duplicados
    print("\n3️⃣ drop_duplicates() - Clientes únicos por ciudad:")
    print(f"Total: {len(clientes['ciudad'].drop_duplicates())}")
    
    # 4. rename() - Renombrar columnas
    ventas_renamed = ventas.rename(columns={'total': 'valor_total'})
    print("\n4️⃣ rename() - Columna 'total' renombrada a 'valor_total'")
    print(ventas_renamed.columns.tolist())
    
    # 5. astype() - Cambiar tipo de datos
    ventas_copy = ventas.copy()
    ventas_copy['id_cliente'] = ventas_copy['id_cliente'].astype(str)
    print("\n5️⃣ astype() - ID cliente convertido a string:")
    print(f"Tipo de dato: {ventas_copy['id_cliente'].dtype}")
    
    # 6. groupby() - Agrupaciones (ya usada en análisis)
    print("\n6️⃣ groupby() - Ventas por ciudad:")
    ventas_ciudad = ventas.merge(clientes, on='id_cliente')
    print(ventas_ciudad.groupby('ciudad')['total'].sum().sort_values(ascending=False))
    
    # Explicación de cada función
    print("\n📝 EXPLICACIÓN DE FUNCIONES INVESTIGADAS:")
    print("=" * 50)
    print("""
    1. value_counts():
       - Qué hace: Cuenta la frecuencia de cada valor único en una columna
       - Sintaxis: df['columna'].value_counts()
       - Problema que resuelve: Identificar distribución de categorías
       - Uso en el proyecto: Para contar frecuencia de compras por cliente y distribución de ciudades

    2. unique():
       - Qué hace: Retorna un array con los valores únicos de una columna
       - Sintaxis: df['columna'].unique()
       - Problema que resuelve: Identificar valores únicos sin contar frecuencias
       - Uso en el proyecto: Para listar todas las ciudades únicas de clientes

    3. drop_duplicates():
       - Qué hace: Elimina filas duplicadas basadas en una o más columnas
       - Sintaxis: df.drop_duplicates(subset=['columna'])
       - Problema que resuelve: Limpieza de datos duplicados
       - Uso en el proyecto: Para obtener clientes únicos por ciudad

    4. rename():
       - Qué hace: Renombra columnas de un DataFrame
       - Sintaxis: df.rename(columns={'viejo': 'nuevo'})
       - Problema que resuelve: Estandarización de nombres de columnas
       - Uso en el proyecto: Para renombrar 'total_venta' a 'total'

    5. astype():
       - Qué hace: Cambia el tipo de datos de una columna
       - Sintaxis: df['columna'].astype(tipo)
       - Problema que resuelve: Conversión de tipos para operaciones específicas
       - Uso en el proyecto: Para convertir IDs a string cuando es necesario

    6. groupby():
       - Qué hace: Agrupa datos para realizar operaciones por categoría
       - Sintaxis: df.groupby('columna')['otra_columna'].sum()
       - Problema que resuelve: Análisis agregado por categorías
       - Uso en el proyecto: Para calcular ventas por ciudad, cliente, producto
    """)

def main():
    """
    Función principal del programa
    """
    print("=" * 60)
    print("🚀 SISTEMA DE ANÁLISIS EMPRESARIAL CON PANDAS")
    print("=" * 60)
    print(f"📅 Fecha de ejecución: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"📁 Directorio de trabajo: {os.getcwd()}")
    
    # 1. Carga de datos
    clientes, productos, ventas = cargar_datos()
    
    if clientes is not None and productos is not None and ventas is not None:
        # 2. Exploración de datos
        explorar_datos(clientes, 'clientes')
        explorar_datos(productos, 'productos')
        explorar_datos(ventas, 'ventas')
        
        # 3. Análisis
        analisis_ventas = analizar_ventas(ventas)
        analisis_clientes = analizar_clientes(clientes, ventas)
        analisis_productos = analizar_productos(productos, ventas)
        
        # 4. Generar reporte
        generar_reporte(clientes, productos, ventas, analisis_ventas, analisis_clientes, analisis_productos)
        
        # 5. Funciones investigadas
        funciones_investigadas(ventas, clientes, productos)
        
        print("\n✅ PROCESO COMPLETADO EXITOSAMENTE")
        print("=" * 60)
    else:
        print("\n❌ Error: No se pudieron cargar todos los archivos")

# Ejecutar el programa
if __name__ == "__main__":
    main()