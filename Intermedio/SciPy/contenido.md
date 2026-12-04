# Funciones por tema (solo SciPy y NumPy)

## Importaciones
```python
import numpy as np
from scipy import stats, optimize
```

## 1. Distribuciones muestrales
| Tema | Funciones |
|---|---|
| Distribución de la media (σ conocida) | `stats.norm.cdf`, `stats.norm.sf` |
| Distribución de la media (σ desconocida) | `stats.t.cdf`, `stats.t.sf` |
| Distribución de la proporción | `stats.norm.cdf`, `stats.norm.sf` |
| Distribución de la varianza | `stats.chi2.cdf`, `stats.chi2.sf` |
| Diferencia de medias (σ conocidas) | `stats.norm.cdf`, `stats.norm.sf` |
| Diferencia de medias (σ desconocidas) | `stats.t.cdf`, `stats.t.sf` |
| Diferencia de proporciones | `stats.norm.cdf`, `stats.norm.sf` |
| Razón de varianzas | `stats.f.cdf`, `stats.f.sf` |
| Simulación | `stats.norm.rvs`, `np.mean` |

## 2. Estimación puntual
| Tema | Funciones |
|---|---|
| Estimador insesgado | `np.var(ddof=0)`, `np.var(ddof=1)` |
| Estimador eficiente | `np.var` de las estimaciones simuladas |
| Método de momentos | `np.mean`, `np.var`, `optimize.fsolve` |
| Máxima verosimilitud | `stats.norm.fit`, `stats.norm.logpdf`, `optimize.minimize` |
| Mínimos cuadrados | `stats.linregress`, `np.polyfit`, `optimize.curve_fit` |

## 3. Intervalos de confianza
| Tema | Funciones |
|---|---|
| Media (σ conocida) | `stats.norm.interval`, `stats.norm.ppf` |
| Media (σ desconocida) | `stats.t.interval`, `stats.t.ppf` |
| Diferencia de medias | `stats.t.ppf`, `stats.norm.ppf` |
| Varianza | `stats.chi2.ppf` |
| Razón de varianzas | `stats.f.ppf` |
| Proporción | `stats.norm.ppf` (manual) o `stats.binomtest(...).proportion_ci()` |
| Tamaño de muestra | `stats.norm.ppf`, `np.ceil` |

## 4. Pruebas de hipótesis
| Tema | Funciones |
|---|---|
| Región crítica | `.ppf` |
| Valor P | `.sf`, `.cdf` |
| Una media (σ conocida) | `stats.norm.sf` (z manual) |
| Una media (σ desconocida) | `stats.ttest_1samp` |
| Dos medias (σ conocidas) | `stats.norm.sf` (z manual) |
| Dos medias (σ desconocidas) | `stats.ttest_ind(equal_var=True/False)` |
| Muestras pareadas | `stats.ttest_rel` |
| Una varianza | `stats.chi2.cdf`, `stats.chi2.sf` (manual) |
| Razón de varianzas | `stats.f.cdf`, `stats.f.sf`, `stats.levene` |
| Una proporción | `stats.binomtest` o `stats.norm.sf` (z manual) |
| Dos proporciones | `stats.norm.sf` (z manual), `stats.fisher_exact` |
| Error tipo II y potencia | `stats.norm.cdf` |
| Normalidad | `stats.shapiro`, `stats.normaltest` |

## 5. Chi-cuadrado
| Tema | Funciones |
|---|---|
| Bondad de ajuste (general) | `stats.chisquare` |
| Ajuste uniforme | `stats.chisquare` |
| Ajuste binomial | `stats.binom.pmf`, `stats.chisquare` |
| Ajuste Poisson | `stats.poisson.pmf`, `stats.chisquare(ddof=1)` |
| Ajuste normal | `stats.norm.cdf`, `np.diff`, `stats.chisquare(ddof=2)` |
| Tablas de contingencia | `stats.contingency.crosstab`, `np.array` |
| Independencia | `stats.chi2_contingency` |
| Homogeneidad | `stats.chi2_contingency` |
| Valor crítico | `stats.chi2.ppf` |

## 6. ANOVA
| Tema | Funciones |
|---|---|
| ANOVA un factor | `stats.f_oneway` |
| Tabla ANOVA (SCT, SCTr, SCE, CM) | `np.sum`, `np.mean`, `stats.f.sf` (manual) |
| Valor crítico F | `stats.f.ppf` |
| DMS (LSD) | `stats.t.ppf`, `np.sqrt` (manual) |
| Scheffé | `stats.f.ppf`, `np.sqrt` (manual) |
| Tukey | `stats.tukey_hsd` |
| Supuestos | `stats.levene`, `stats.shapiro` |