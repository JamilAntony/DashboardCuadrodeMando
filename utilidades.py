"""
🔧 UTILIDADES Y VALIDACIÓN DE DATOS
Script auxiliar para verificar integridad de datos y generar reportes adicionales
"""

import pandas as pd
from datetime import datetime
import os

def validar_datamart():
    """Valida la integridad del Datamart"""
    print("=" * 70)
    print("🔍 VALIDACIÓN DE INTEGRIDAD DEL DATAMART")
    print("=" * 70)
    
    archivos_requeridos = [
        "Datamart/powerbi_datos_principal.csv",
        "Datamart/powerbi_dim_autores.csv",
        "Datamart/powerbi_dim_origenes.csv",
        "Datamart/powerbi_dim_fechas.csv"
    ]
    
    errores = []
    
    # Verificar existencia de archivos
    print("\n Verificando archivos...")
    for archivo in archivos_requeridos:
        if os.path.exists(archivo):
            print(f" {archivo}")
        else:
            print(f" {archivo} - NO ENCONTRADO")
            errores.append(f"Archivo faltante: {archivo}")
    
    if errores:
        print("\n ERRORES ENCONTRADOS:")
        for error in errores:
            print(f"  • {error}")
        return False
    
    # Cargar y validar datos
    print("\n📊 Cargando datos para validación...")
    
    try:
        hechos = pd.read_csv("Datamart/powerbi_datos_principal.csv")
        autores = pd.read_csv("Datamart/powerbi_dim_autores.csv")
        origenes = pd.read_csv("Datamart/powerbi_dim_origenes.csv")
        fechas = pd.read_csv("Datamart/powerbi_dim_fechas.csv")
        
        print(f" Tabla de Hechos: {len(hechos):,} registros")
        print(f" Dim Autores: {len(autores):,} registros")
        print(f" Dim Orígenes: {len(origenes):,} registros")
        print(f" Dim Fechas: {len(fechas):,} registros")
        
        # Renombrar columnas para validación
        hechos_renamed = hechos.rename(columns={
            'autor_y': 'autor',
            'origen_x': 'origen'
        })
        
        # Validar integridad referencial
        print("\n🔗 Validando integridad referencial...")
        
        # Validar autor_id
        autores_hechos = set(hechos['autor_id'].unique())
        autores_dim = set(autores['autor_id'].unique())
        autores_faltantes = autores_hechos - autores_dim
        
        if autores_faltantes:
            print(f"Autores en hechos sin dimensión: {len(autores_faltantes)}")
        else:
            print(f"Integridad autor_id correcta")
        
        # Validar origen_id
        origenes_hechos = set(hechos['origen_id'].unique())
        origenes_dim = set(origenes['origen_id'].unique())
        origenes_faltantes = origenes_hechos - origenes_dim
        
        if origenes_faltantes:
            print(f"Orígenes en hechos sin dimensión: {len(origenes_faltantes)}")
        else:
            print(f"Integridad origen_id correcta")
        
        # Validar valores nulos
        print("\n🔍 Validando valores nulos...")
        columnas_criticas = ['titulo', 'autor', 'origen', 'imagen_valida']
        tiene_nulos = False
        
        for col in columnas_criticas:
            if col in hechos_renamed.columns:
                nulos = hechos_renamed[col].isnull().sum()
                if nulos > 0:
                    print(f"  ⚠️  Columna '{col}': {nulos} valores nulos")
                    tiene_nulos = True
        
        if not tiene_nulos:
            print(f"  ✅ No se encontraron valores nulos en columnas críticas")
        
        # Estadísticas generales
        print("\n📈 ESTADÍSTICAS GENERALES:")
        print(f"  • Total de noticias: {len(hechos):,}")
        print(f"  • Autores únicos: {len(autores):,}")
        print(f"  • Fuentes activas: {len(origenes):,}")
        print(f"  • Tasa de imágenes válidas: {hechos['imagen_valida'].mean() * 100:.1f}%")
        print(f"  • Longitud promedio títulos: {hechos['longitud_titulo'].mean():.0f} caracteres")
        print(f"  • Palabras promedio: {hechos['palabras_titulo'].mean():.1f}")
        
        print("\n VALIDACIÓN COMPLETADA CON ÉXITO")
        return True
        
    except Exception as e:
        print(f"\n ERROR AL VALIDAR DATOS: {e}")
        return False

def generar_reporte_completo():
    """Genera un reporte completo en formato texto"""
    print("\n" + "=" * 70)
    print(" GENERANDO REPORTE COMPLETO")
    print("=" * 70)
    
    try:
        # Cargar datos
        hechos = pd.read_csv("Datamart/powerbi_datos_principal.csv")
        autores = pd.read_csv("Datamart/powerbi_dim_autores.csv")
        origenes = pd.read_csv("Datamart/powerbi_dim_origenes.csv")
        
        # Renombrar columnas para consistencia
        hechos = hechos.rename(columns={
            'autor_y': 'autor',
            'origen_x': 'origen'
        })
        
        # Generar reporte
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        
        reporte = f"""
{'='*80}
 REPORTE COMPLETO - ANÁLISIS DE NOTICIAS DIGITALES
{'='*80}
Fecha de generación: {timestamp}

{'─'*80}
1. RESUMEN EJECUTIVO
{'─'*80}

Total de noticias analizadas: {len(hechos):,}
Fuentes activas: {len(origenes)}
Autores únicos: {len(autores)}
Tasa de calidad (imágenes válidas): {hechos['imagen_valida'].mean() * 100:.2f}%

{'─'*80}
2. DISTRIBUCIÓN POR FUENTE
{'─'*80}
"""
        
        for _, row in origenes.iterrows():
            porcentaje = (row['total_noticias'] / len(hechos)) * 100
            reporte += f"""
{row['origen'].upper()}:
  • Noticias: {row['total_noticias']:,} ({porcentaje:.1f}%)
  • Autores únicos: {row['autores_unicos']}
  • Tasa imágenes válidas: {row['porcentaje_imagenes_validas']:.1f}%
  • Longitud promedio títulos: {row['longitud_promedio_titulo']:.0f} caracteres
"""
        
        # Top 10 autores
        top_10 = autores.nlargest(10, 'total_noticias')
        
        reporte += f"""
{'─'*80}
3. TOP 10 AUTORES MÁS PROLÍFICOS
{'─'*80}
"""
        
        for i, (_, row) in enumerate(top_10.iterrows(), 1):
            reporte += f"""
{i}. {row['autor']}
   • Total noticias: {row['total_noticias']:,}
   • Longitud promedio: {row['longitud_promedio_titulo']:.0f} caracteres
   • Fuente principal: {row['origen_principal']}
"""
        
        # Estadísticas de títulos
        reporte += f"""
{'─'*80}
4. ANÁLISIS DE TÍTULOS
{'─'*80}

Longitud de Títulos (caracteres):
  • Mínimo: {hechos['longitud_titulo'].min():.0f}
  • Máximo: {hechos['longitud_titulo'].max():.0f}
  • Promedio: {hechos['longitud_titulo'].mean():.0f}
  • Mediana: {hechos['longitud_titulo'].median():.0f}

Palabras por Título:
  • Mínimo: {hechos['palabras_titulo'].min():.0f}
  • Máximo: {hechos['palabras_titulo'].max():.0f}
  • Promedio: {hechos['palabras_titulo'].mean():.1f}
  • Mediana: {hechos['palabras_titulo'].median():.0f}

{'─'*80}
5. RECOMENDACIONES ESTRATÉGICAS
{'─'*80}

• Mantener el alto estándar de calidad en imágenes ({hechos['imagen_valida'].mean() * 100:.1f}%)
• Diversificar las fuentes de contenido si es necesario
• Monitorear autores con baja productividad
• Optimizar longitud de títulos para mejor engagement
• Implementar sistema de seguimiento de tendencias

{'='*80}
FIN DEL REPORTE
{'='*80}
"""
        
        # Guardar reporte
        nombre_archivo = f"reporte_completo_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        with open(nombre_archivo, 'w', encoding='utf-8') as f:
            f.write(reporte)
        
        print(f"\n Reporte generado: {nombre_archivo}")
        print("\n" + reporte)
        
        return reporte
        
    except Exception as e:
        print(f"\n ERROR AL GENERAR REPORTE: {e}")
        return None

def generar_estadisticas_detalladas():
    """Genera estadísticas detalladas por autor y fuente"""
    print("\n" + "=" * 70)
    print("📊 GENERANDO ESTADÍSTICAS DETALLADAS")
    print("=" * 70)
    
    try:
        hechos = pd.read_csv("Datamart/powerbi_datos_principal.csv")
        
        # Renombrar columnas para consistencia
        hechos = hechos.rename(columns={
            'autor_y': 'autor',
            'origen_x': 'origen'
        })
        
        # Estadísticas por autor
        stats_autores = hechos.groupby('autor').agg({
            'id': 'count',
            'longitud_titulo': ['mean', 'min', 'max'],
            'palabras_titulo': 'mean',
            'imagen_valida': 'mean'
        }).round(2)
        
        stats_autores.columns = ['total_noticias', 'long_promedio', 'long_min', 
                                  'long_max', 'palabras_prom', 'tasa_imagenes']
        stats_autores = stats_autores.sort_values('total_noticias', ascending=False)
        
        # Guardar CSV
        archivo_autores = f"estadisticas_autores_{datetime.now().strftime('%Y%m%d')}.csv"
        stats_autores.to_csv(archivo_autores, encoding='utf-8')
        
        print(f"\n Estadísticas por autor guardadas: {archivo_autores}")
        print(f"   Total de autores analizados: {len(stats_autores)}")
        
        # Estadísticas por fuente
        stats_fuentes = hechos.groupby('origen').agg({
            'id': 'count',
            'longitud_titulo': 'mean',
            'palabras_titulo': 'mean',
            'imagen_valida': 'mean',
            'autor': 'nunique'
        }).round(2)
        
        stats_fuentes.columns = ['total_noticias', 'long_promedio', 
                                 'palabras_prom', 'tasa_imagenes', 'autores_unicos']
        
        archivo_fuentes = f"estadisticas_fuentes_{datetime.now().strftime('%Y%m%d')}.csv"
        stats_fuentes.to_csv(archivo_fuentes, encoding='utf-8')
        
        print(f" Estadísticas por fuente guardadas: {archivo_fuentes}")
        print(f"   Total de fuentes analizadas: {len(stats_fuentes)}")
        
        return stats_autores, stats_fuentes
        
    except Exception as e:
        print(f"\n ERROR AL GENERAR ESTADÍSTICAS: {e}")
        return None, None

def menu_principal():
    """Menú interactivo principal"""
    print("\n" + "=" * 70)
    print("  HERRAMIENTAS DE UTILIDAD - DATAMART NOTICIAS")
    print("=" * 70)
    print("\nOpciones disponibles:")
    print("  1. Validar integridad del Datamart")
    print("  2. Generar reporte completo")
    print("  3. Generar estadísticas detalladas (CSV)")
    print("  4. Ejecutar todas las opciones")
    print("  5. Salir")
    print("=" * 70)
    
    opcion = input("\nSelecciona una opción (1-5): ").strip()
    
    if opcion == '1':
        validar_datamart()
    elif opcion == '2':
        generar_reporte_completo()
    elif opcion == '3':
        generar_estadisticas_detalladas()
    elif opcion == '4':
        print("\n Ejecutando todas las opciones...\n")
        validar_datamart()
        generar_reporte_completo()
        generar_estadisticas_detalladas()
        print("\n Todas las operaciones completadas")
    elif opcion == '5':
        print("\n ¡Hasta pronto!")
        return
    else:
        print("\n Opción inválida")
        return
    
    # Preguntar si desea continuar
    continuar = input("\n¿Deseas realizar otra operación? (s/n): ").strip().lower()
    if continuar == 's':
        menu_principal()
    else:
        print("\n ¡Hasta pronto!")

if __name__ == "__main__":
    menu_principal()
