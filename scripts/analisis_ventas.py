import pandas as pd
import matplotlib.pyplot as plt

# Carga de datos desde la carpeta /datos
# Se usa ruta relativa para garantizar reproducibilidad en cualquier entorno
df = pd.read_csv('datos/ventas.csv')

# Calcular indicadores clave
df['total_venta'] = df['cantidad'] * df['precio']
ventas_totales = df['total_venta'].sum()
producto_mas_vendido = df.groupby('producto')['cantidad'].sum().idxmax()

# Ventas por mes
df['fecha'] = pd.to_datetime(df['fecha'])
df['mes'] = df['fecha'].dt.to_period('M')
ventas_por_mes = df.groupby('mes')['total_venta'].sum()

print(f"Ventas totales: ${ventas_totales}")
print(f"Producto más vendido: {producto_mas_vendido}")
print(f"\nVentas por mes:\n{ventas_por_mes}")

# Generar gráfico de evolución de ventas
ventas_por_mes.plot(kind='bar', title='Evolución de Ventas por Mes', color='steelblue')
plt.xlabel('Mes')
plt.ylabel('Ventas ($)')
plt.tight_layout()
plt.savefig('resultados/grafico_ventas.png')
print("Gráfico guardado en /resultados")
