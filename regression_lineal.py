import pandas as pd
import statsmodels.api as sm
import matplotlib.pyplot as plt

# 1. Carga de datos
df = pd.read_excel('DBCPAC_v2.xlsx', sheet_name='Inicial')

df_hist = df.dropna(subset=['DespachosVar']).copy()
df_futuro = df[df['DespachosVar'].isna()].copy()

# 2. Entrenamiento del modelo (OLS)
features = ['PBIConsVar', 'Dummy']
X_train = sm.add_constant(df_hist[features])
y_train = df_hist['DespachosVar']

modelo = sm.OLS(y_train, X_train).fit()

# 3. Predicción del Futuro (2025-2035)
X_test = sm.add_constant(df_futuro[features], has_constant='add')
# Nota: Si el futuro no tiene COVID, Dummy será 0 automáticamente en tu Excel
predicciones = modelo.predict(X_test)

# 4. Integrar resultados al DataFrame
df.loc[df['DespachosVar'].isna(), 'DespachosVar_Pred'] = predicciones
df['DespachosVar_Final'] = df['DespachosVar'].fillna(df['DespachosVar_Pred'])

# 5. Visualización
plt.figure(figsize=(12,6))
plt.plot(df['Año'], df['DespachosVar'], 'bo-', label='Histórico Real')
plt.plot(df[df['Año'] > 2024]['Año'], df[df['Año'] > 2024]['DespachosVar_Final'], 'r--', marker='o', label='Proyección (Modelo)')
plt.axvline(x=2024, color='gray', linestyle='--')
plt.title('Proyección de DespachosVar hasta 2035')
plt.legend()
plt.grid(True)
plt.savefig('proyeccion_despachos.png')

print("Resumen del modelo:")
print(modelo.summary())