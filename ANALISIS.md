# Análisis Data

## Hallazgos Principales del Análisis

* **Correlación Dominante:** La variable con mayor impacto en tus despachos es, con diferencia, el `PBIConsVar` (PBI Construcción) con una correlación de 0.88. Esto confirma que tu negocio está íntimamente ligado al ciclo constructor del país.

* **Consumo Privado y PBI Total:** Ambos tienen una correlación sólida (aprox. 0.68), lo que indica que cuando la economía general crece, los despachos suben, pero no con tanta fuerza como cuando el sector construcción específicamente se activa.

* **Consumo Público:** Tiene una correlación muy baja (0.13). Esto sugiere que el gasto del gobierno no es un predictor fuerte para los despachos en comparación con la inversión privada o el sector construcción.

* **Datos de Proyección:** Note que tu dataset llega hasta el año 2035, pero la variable `DespachosVar` solo tiene datos hasta cierto punto (20 registros de 30). Esto significa que tienes 10 años de "variables predictoras" (PBI, Consumo) listos para que el modelo proyecte los despachos futuros.

## CORRELACIÓN Y SIGNIFICANCIA

En estadística, un $p$-value menor a 0.05 indica que la relación es muy sólida y no es casualidad.

### Resultados Brutos del Script

```text
Variable: PBIConsVar
Correlación de Pearson: 0.8764
P-Value: 0.0000004043

P-values del modelo múltiple:
const          0.302678
PBIConsVar     0.021102
PBIVar         0.688958
ConsPrivVar    0.871976
ConsPubVar     0.275223
Dummy          0.073950
dtype: float64

PBIConsVar   | Corr: 0.88 | P-Value: 0.0000 | ✅ Significativo
PBIVar       | Corr: 0.69 | P-Value: 0.0008 | ✅ Significativo
ConsPrivVar  | Corr: 0.67 | P-Value: 0.0011 | ✅ Significativo
ConsPubVar   | Corr: 0.13 | P-Value: 0.5801 | ❌ No significativo
Dummy        | Corr: 0.35 | P-Value: 0.1249 | ❌ No significativo
```

### Resumen de Significancia

| Variable | Correlación | p-value | Significado |
| :--- | :--- | :--- | :--- |
| PBIConsVar | 0.876 | 0.0000004 | Extremadamente Significativa |
| PBIVar | 0.687 | 0.0008 | Muy Significativa |
| ConsPrivVar | 0.674 | 0.0011 | Muy Significativa |
| Dummy | 0.355 | 0.1249 | Poco significativa (individualmente) |
| ConsPubVar | 0.132 | 0.5801 | No significativa |

**Conclusión:** El 0.88 de `PBIConsVar` es masivamente significativo. Tienes una probabilidad de error casi nula al decir que esta variable afecta a tus despachos.

### 2. El problema de la "Redundancia" (Multicolinealidad)
Aunque `PBIVar` y `ConsPrivVar` tienen buenas correlaciones (0.68), hay un detalle: están casi perfectamente correlacionadas entre sí (0.98) y muy ligadas al PBI Construcción (0.85).
Si incluyes `PBIConsVar` y `PBIVar` juntas, estarás dándole la misma información dos veces al modelo, lo que puede causar errores de predicción.

### 3. Selección de las 2 variables principales
Para elegir las mejores, utilicé un modelo de Regresión Lineal Múltiple. Este modelo pone a "competir" a todas las variables para ver cuáles aportan información nueva.

Las 2 variables ganadoras son:
* **PBIConsVar (PBI Construcción):** Es el motor principal. Explica por sí sola la mayor parte del movimiento de tus despachos.
* **Dummy:** Sorprendentemente, en el modelo conjunto, esta variable resultó ser la segunda más importante ($p=0.07$). Probablemente captura un evento específico (un año atípico o cambio de ley) que las otras variables económicas no explican.

¿Por qué no `PBIVar`? Porque el PBI de Construcción ya contiene la información útil del PBI total para tu negocio. `PBIVar` no añade "nada nuevo" que `PBIConsVar` no haya explicado ya.

## REGRESIÓN LINEAL

### Resultados Brutos del Modelo OLS

```text
                            OLS Regression Results
==============================================================================
Dep. Variable:           DespachosVar   R-squared:                       0.824
Model:                            OLS   Adj. R-squared:                  0.804
Method:                 Least Squares   F-statistic:                     39.86
Date:                Thu, 16 Apr 2026   Prob (F-statistic):           3.82e-07
Time:                        21:04:35   Log-Likelihood:                -60.566
No. Observations:                  20   AIC:                             127.1
Df Residuals:                      17   BIC:                             130.1
Df Model:                           2
Covariance Type:            nonrobust
==============================================================================
                 coef    std err          t      P>|t|      [0.025      0.975]
------------------------------------------------------------------------------
const         -0.0850      1.446     -0.059      0.954      -3.135       2.965
PBIConsVar     0.9395      0.114      8.219      0.000       0.698       1.181
Dummy          9.5064      4.080      2.330      0.032       0.898      18.115
==============================================================================
Omnibus:                        0.433   Durbin-Watson:                   1.301
Prob(Omnibus):                  0.805   Jarque-Bera (JB):                0.551
Skew:                           0.255   Prob(JB):                        0.759
Kurtosis:                       2.367   Cond. No.                         42.2
==============================================================================
```

Un $R^2$ de 0.82 es un resultado excelente para un modelo macroeconómico (significa que explicas el 82% de la variabilidad). Sin embargo, "leer" más allá del número principal te da las claves estratégicas.

Aquí tienes 5 hallazgos clave ocultos en esos resultados:

### 1. Elasticidad Casi "Uno a Uno" (0.94)
El coeficiente de `PBIConsVar` es **0.9395**. Esto significa que por cada 1% que crece (o cae) el PBI de Construcción, tus despachos varían aproximadamente un 0.94%.
* **Insight:** Tu negocio es un reflejo casi perfecto del sector. No tienes un "colchón" o retraso significativo; te mueves a la par de la industria.

### 2. El "Efecto Resiliencia" del Dummy (+9.5)
Es muy interesante que el coeficiente del Dummy sea positivo (+9.5) y significativo.
* **Interpretación:** Durante los años marcados (2020-2021), tus despachos se comportaron 9.5 puntos porcentuales mejor de lo que el PBI de construcción hubiera sugerido.
* **Hallazgo:** Esto sugiere que en la crisis, el consumo de cemento (quizás por autoconstrucción o pequeñas obras) fue mucho más resistente que los grandes indicadores de infraestructura del país. El cemento aguantó mejor que la "Construcción" en general.

### 3. El Modelo pasa por el "Origen" (Constante ~ 0)
Tu constante (const) es de -0.085 y su p-value es de 0.95 (no es significativa).
* **Hallazgo:** Esto indica que si el PBI de Construcción es 0% y no hay anomalías (Dummy=0), tu crecimiento esperado es cero. No tienes un crecimiento "inercial" propio; dependes totalmente de la dinámica económica externa para crecer.

### 4. Alerta de "Memoria" (Durbin-Watson = 1.3)
El estadístico Durbin-Watson mide si los errores de un año afectan al siguiente. Un valor ideal es 2.0. Tu valor de 1.3 sugiere una leve autocorrelación positiva.
* **Hallazgo:** Existe una "racha" en tus datos. Si un año te va mejor de lo que el modelo predice, es muy probable que el año siguiente también superes las expectativas. El mercado tiene una inercia que el PBI no llega a capturar del todo.

### 5. Eficiencia del Modelo (R-squared vs Adj. R-squared)
Tu $R^2$ ajustado (0.80) es casi igual al $R^2$ normal (0.82).
* **Hallazgo:** Esto confirma que tu selección de variables fue quirúrgica. No has añadido "ruido". Ambas variables (`PBIConsVar` y `Dummy`) se ganaron su lugar en el modelo y son necesarias para explicar la historia de la empresa.

### Resumen para toma de decisiones
* **Fórmula simplificada:**
  $$\Delta \text{Despachos} \approx 0.94 \times (\Delta \text{PBI Construcción})$$
* **Escenario Base:** Si el PBI Cons proyectado para 2025 es 3%, tus despachos deberían crecer un 2.8% aproximadamente.
* **Factor de Seguridad:** Como el Dummy (COVID) ya no estará (será 0), tu proyección será más conservadora y "limpia", lo cual es ideal para planeamiento financiero.
