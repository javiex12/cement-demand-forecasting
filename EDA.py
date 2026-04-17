import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats

# 1. Carga de datos
df = pd.read_excel('DBCPAC_v2.xlsx', sheet_name='Inicial')

# 2. Inspección básica y Estadísticos
print(df.info())
print(df.describe())

# 3. Visualización de Series de Tiempo
# Comparamos cómo se mueven los despachos vs el PBI de Construcción y Consumo
plt.figure(figsize=(12, 6))
for col in ['DespachosVar', 'PBIConsVar', 'PBIVar', 'ConsPrivVar']:
    plt.plot(df['Año'], df[col], marker='o', label=col)
plt.title('Evolución Temporal: Despachos vs Indicadores Macro')
plt.xlabel('Año')
plt.ylabel('Variación %')
plt.legend()
plt.grid(True)
plt.savefig('time_series_evolution.png')

# 4. Matriz de Correlación (Heatmap)
# Para ver qué variable tiene más fuerza sobre los despachos
plt.figure(figsize=(10, 8))
correlation_matrix = df.corr()
sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', fmt=".2f")
plt.title('Matriz de Correlación')
plt.savefig('correlation_heatmap.png')

# 5. Scatter Plots (Relación Lineal)
features = ['PBIConsVar', 'PBIVar', 'ConsPrivVar', 'ConsPubVar']
fig, axes = plt.subplots(2, 2, figsize=(12, 10))
axes = axes.flatten()
for i, col in enumerate(features):
    sns.regplot(x=col, y='DespachosVar', data=df, ax=axes[i])
    axes[i].set_title(f'Relación: Despachos vs {col}')
plt.tight_layout()
plt.savefig('scatter_plots_vs_target.png')


#---------------------

