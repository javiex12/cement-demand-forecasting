from scipy import stats
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
import statsmodels.api as sm

# 1. Carga de datos
df = pd.read_excel('DBCPAC_v2.xlsx', sheet_name='Inicial')

# Filtramos los datos históricos (donde no hay nulos en la meta)
df_hist = df.dropna(subset=['DespachosVar'])

# Calculamos correlación y p-value
columna = 'PBIConsVar'
target = 'DespachosVar'

corr, p_value = stats.pearsonr(df_hist[columna], df_hist[target])

print(f"Variable: {columna}")
print(f"Correlación de Pearson: {corr:.4f}")
print(f"P-Value: {p_value:.10f}") # Si es < 0.05, es significativo


#-----------------------



# 1. Definimos las variables predictoras (X) y la variable a predecir (y)
X = df_hist[['PBIConsVar', 'PBIVar', 'ConsPrivVar', 'ConsPubVar', 'Dummy']]
y = df_hist['DespachosVar']

# 2. Es OBLIGATORIO añadir una constante (intercepto) para que el p-value sea correcto
X = sm.add_constant(X)

# 3. Ajustamos el modelo
model = sm.OLS(y, X).fit()

# 4. Ver los p-values de todas las variables a la vez
print("P-values del modelo:")
print(model.pvalues)

# O mejor aún, el resumen completo que ya incluye la columna P>|t|
# print(model.summary())

#----------------

variables = ['PBIConsVar', 'PBIVar', 'ConsPrivVar', 'ConsPubVar', 'Dummy']

for v in variables:
    corr, p = stats.pearsonr(df_hist[v], df_hist['DespachosVar'])
    estado = "✅ Significativo" if p < 0.05 else "❌ No significativo"
    print(f"{v:12} | Corr: {corr:.2f} | P-Value: {p:.4f} | {estado}")