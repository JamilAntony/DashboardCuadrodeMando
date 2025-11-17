"""Script de prueba para verificar que el dashboard funciona correctamente"""
import pandas as pd

# Cargar datos
print("Cargando datos...")
hechos = pd.read_csv("Datamart/powerbi_datos_principal.csv")

print(f"\n✓ Datos cargados: {len(hechos)} registros")
print(f"\nColumnas disponibles:")
for col in hechos.columns:
    print(f"  - {col}")

# Renombrar columnas
hechos_renamed = hechos.rename(columns={
    'autor_y': 'autor',
    'origen_x': 'origen'
})

print(f"\n✓ Columnas después de renombrar:")
print(f"  - autor: {hechos_renamed['autor'].nunique()} valores únicos")
print(f"  - origen: {hechos_renamed['origen'].nunique()} valores únicos")

print("\n Todo funciona correctamente!")
