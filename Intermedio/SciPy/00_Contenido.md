# Formulario de Estadística – SciPy y NumPy (versión corregida)

> **Nota de compatibilidad:** este archivo está en Markdown con matemáticas en `$...$` (inline) y `$$...$$` (bloque), que renderizan correctamente en Jupyter, GitHub, VS Code, Obsidian, Typora y la mayoría de visores Markdown.

## Importaciones

```python
import numpy as np
from scipy import stats, optimize
```

---

# 1. Distribuciones muestrales

| Tema | Funciones Python | Simbología matemática |
|---|---|---|
| Media (σ conocida) | `stats.norm.cdf`, `stats.norm.sf` | $Z=\dfrac{\bar X-\mu}{\sigma/\sqrt n}$ |
| Media (σ desconocida) | `stats.t.cdf`, `stats.t.sf` | $t=\dfrac{\bar X-\mu}{S/\sqrt n}$ |
| Proporción | `stats.norm.cdf`, `stats.norm.sf` | $Z=\dfrac{\hat p-p}{\sqrt{pq/n}}$ |
| Varianza | `stats.chi2.cdf`, `stats.chi2.sf` | $\chi^2=\dfrac{(n-1)S^2}{\sigma^2}$ |
| Diferencia de medias (σ conocidas) | `stats.norm.cdf`, `stats.norm.sf` | $Z=\dfrac{(\bar X_1-\bar X_2)-(\mu_1-\mu_2)}{\sqrt{\dfrac{\sigma_1^2}{n_1}+\dfrac{\sigma_2^2}{n_2}}}$ |
| Diferencia de medias (σ desconocidas, varianzas iguales) | `stats.t.cdf`, `stats.t.sf` | $t=\dfrac{(\bar X_1-\bar X_2)-(\mu_1-\mu_2)}{S_p\sqrt{\dfrac1{n_1}+\dfrac1{n_2}}}$, con $S_p^2=\dfrac{(n_1-1)S_1^2+(n_2-1)S_2^2}{n_1+n_2-2}$ |
| Diferencia de medias (σ desconocidas, varianzas distintas → Welch) | `stats.t.cdf`, `stats.t.sf` | $t=\dfrac{(\bar X_1-\bar X_2)-(\mu_1-\mu_2)}{\sqrt{\dfrac{S_1^2}{n_1}+\dfrac{S_2^2}{n_2}}}$ |
| Diferencia de proporciones (IC o $p_1,p_2$ conocidas) | `stats.norm.cdf`, `stats.norm.sf` | $Z=\dfrac{(\hat p_1-\hat p_2)-(p_1-p_2)}{\sqrt{\dfrac{p_1q_1}{n_1}+\dfrac{p_2q_2}{n_2}}}$ |
| Diferencia de proporciones (contraste $H_0:p_1=p_2$) | `stats.norm.cdf`, `stats.norm.sf` | $Z=\dfrac{\hat p_1-\hat p_2}{\sqrt{\hat p(1-\hat p)\left(\dfrac1{n_1}+\dfrac1{n_2}\right)}}$, con $\hat p=\dfrac{x_1+x_2}{n_1+n_2}$ |
| Razón de varianzas | `stats.f.cdf`, `stats.f.sf` | $F=\dfrac{S_1^2}{S_2^2}$ |
| Simulación | `stats.norm.rvs`, `np.mean` | $X_1,X_2,\ldots,X_n;\quad \bar X=\dfrac{\sum X_i}{n}$ |

---

# 2. Estimación puntual

| Tema | Funciones Python | Simbología matemática |
|---|---|---|
| Estimador insesgado | `np.var(ddof=0)`, `np.var(ddof=1)` | $E(\hat\theta)=\theta$ |
| Varianza poblacional (MLE) | `np.var(ddof=0)` | $\hat\sigma^2_{MV}=\dfrac{\sum(X_i-\bar X)^2}{n}$ |
| Varianza muestral insesgada | `np.var(ddof=1)` | $S^2=\dfrac{\sum(X_i-\bar X)^2}{n-1}$ |
| Comparación de eficiencia | `np.var` sobre simulaciones / cálculo analítico de $\operatorname{Var}(\hat\theta)$ | $\operatorname{Var}(\hat\theta_1)<\operatorname{Var}(\hat\theta_2)\Rightarrow \hat\theta_1$ más eficiente |
| Método de momentos | `np.mean`, `np.var`, `optimize.fsolve` | $E(X^k)=\dfrac1n\sum X_i^k$ |
| Máxima verosimilitud (normal) | `stats.norm.fit` (específico de normal) | $\hat\theta_{MV}=\arg\max_\theta L(\theta)$ |
| Máxima verosimilitud (general) | `stats.<dist>.logpdf`, `optimize.minimize` | $\ell(\theta)=\sum_i \log f(x_i;\theta)$ |
| Mínimos cuadrados | `stats.linregress`, `np.polyfit`, `optimize.curve_fit` | $\min\sum_{i=1}^n(y_i-\hat y_i)^2$ |

---

# 3. Intervalos de confianza

| Tema | Funciones Python | Simbología matemática |
|---|---|---|
| Media (σ conocida) | `stats.norm.interval`, `stats.norm.ppf` | $\bar X\pm Z_{\alpha/2}\dfrac{\sigma}{\sqrt n}$ |
| Media (σ desconocida) | `stats.t.interval`, `stats.t.ppf` | $\bar X\pm t_{\alpha/2,\,n-1}\dfrac{S}{\sqrt n}$ |
| Diferencia de medias | `stats.t.ppf`, `stats.norm.ppf` | $(\bar X_1-\bar X_2)\pm V_c\cdot EE$ |
| Varianza | `stats.chi2.ppf` | $\left[\dfrac{(n-1)S^2}{\chi^2_{1-\alpha/2,\,n-1}},\ \dfrac{(n-1)S^2}{\chi^2_{\alpha/2,\,n-1}}\right]$ |
| Razón de varianzas | `stats.f.ppf` | $\left[\dfrac{S_1^2/S_2^2}{F_{1-\alpha/2,\,n_1-1,\,n_2-1}},\ \dfrac{S_1^2/S_2^2}{F_{\alpha/2,\,n_1-1,\,n_2-1}}\right]$ |
| Proporción (aprox. normal) | `stats.norm.ppf` | $\hat p\pm Z_{\alpha/2}\sqrt{\dfrac{\hat p(1-\hat p)}{n}}$ |
| Proporción (exacto, Clopper–Pearson) | `stats.binomtest(x, n).proportion_ci()` | IC exacto binomial |
| Tamaño de muestra | `stats.norm.ppf`, `np.ceil` | $n=\left(\dfrac{Z_{\alpha/2}\,\sigma}{E}\right)^2$ |

**Código típico para IC de varianza:**

```python
alpha = 0.05
n, S2 = 25, 4.2
inferior = (n - 1) * S2 / stats.chi2.ppf(1 - alpha/2, n - 1)
superior = (n - 1) * S2 / stats.chi2.ppf(alpha/2,     n - 1)
```

---

# 4. Pruebas de hipótesis

| Tema | Funciones Python | Simbología matemática |
|---|---|---|
| Región crítica | `.ppf` | $Z_c,\ t_c,\ \chi_c^2,\ F_c$ |
| Valor P | `.sf`, `.cdf` | $P(T\ge T_{obs})$ (según cola) |
| Una media (σ conocida) | `stats.norm.sf` | $Z=\dfrac{\bar X-\mu_0}{\sigma/\sqrt n}$ |
| Una media (σ desconocida) | `stats.ttest_1samp` | $t=\dfrac{\bar X-\mu_0}{S/\sqrt n}$ |
| Dos medias (σ conocidas) | `stats.norm.sf` | $Z=\dfrac{(\bar X_1-\bar X_2)-D_0}{EE}$ |
| Dos medias (σ desconocidas) | `stats.ttest_ind(equal_var=True/False)` | $t=\dfrac{(\bar X_1-\bar X_2)-D_0}{EE}$ |
| Muestras pareadas | `stats.ttest_rel` | $t=\dfrac{\bar d}{S_d/\sqrt n}$ |
| Una varianza | `stats.chi2.cdf`, `stats.chi2.sf` | $\chi^2=\dfrac{(n-1)S^2}{\sigma_0^2}$ |
| Homogeneidad de varianzas | `stats.levene`, `stats.f.cdf`, `stats.f.sf` | $F=\dfrac{S_1^2}{S_2^2}$ (o prueba de Levene) |
| Una proporción | `stats.binomtest`, `stats.norm.sf` | $Z=\dfrac{\hat p-p_0}{\sqrt{p_0q_0/n}}$ |
| Dos proporciones | `stats.norm.sf`, `stats.fisher_exact` | $Z=\dfrac{\hat p_1-\hat p_2}{\sqrt{\hat p(1-\hat p)\left(\dfrac1{n_1}+\dfrac1{n_2}\right)}}$ |
| Error tipo II y potencia | `stats.norm.cdf` | $\beta=P(\text{no rechazar }H_0\mid H_1)$, Potencia $=1-\beta$ |
| Normalidad | `stats.shapiro`, `stats.normaltest` | $H_0:X\sim N(\mu,\sigma^2)$ |

**Reglas de cola para el valor P:**

- Contraste **bilateral** en $Z$ o $t$: `2 * min(sf, cdf)` (o `2 * sf` si el estadístico cae a la derecha).
- Contraste **unilateral derecho**: `sf`.
- Contraste **unilateral izquierdo**: `cdf`.
- En $\chi^2$ y $F$ el rechazo es normalmente en la **cola derecha**: `sf`.

---

# 5. Chi-cuadrado

| Tema | Funciones Python | Simbología matemática |
|---|---|---|
| Bondad de ajuste general | `stats.chisquare` | $\chi^2=\sum\dfrac{(O_i-E_i)^2}{E_i}$ |
| Ajuste uniforme | `stats.chisquare` | $E_i=\dfrac{n}{k}$ |
| Ajuste binomial | `stats.binom.pmf`, `stats.chisquare` | $P(X=x)=\binom nx p^xq^{n-x}$ |
| Ajuste Poisson | `stats.poisson.pmf`, `stats.chisquare` | $P(X=x)=\dfrac{e^{-\lambda}\lambda^x}{x!}$ |
| Ajuste normal | `stats.norm.cdf`, `np.diff`, `stats.chisquare` | $P(a<X\le b)=F(b)-F(a)$ |
| Tablas de contingencia | `stats.contingency.crosstab`, `np.array` | $O_{ij}$ |
| Independencia | `stats.chi2_contingency` | $E_{ij}=\dfrac{F_iC_j}{n}$ |
| Homogeneidad | `stats.chi2_contingency` | $\chi^2=\sum_i\sum_j\dfrac{(O_{ij}-E_{ij})^2}{E_{ij}}$ |
| Valor crítico | `stats.chi2.ppf` | $\chi^2_{\alpha,\,gl}$ |

> Recuerda: al estimar parámetros de la distribución se **ajustan los grados de libertad** ($gl=k-1-p$, con $p$ parámetros estimados).

---

# 6. ANOVA

| Tema | Funciones Python | Simbología matemática |
|---|---|---|
| ANOVA un factor | `stats.f_oneway` | $F=\dfrac{CM_{Tr}}{CM_E}$ |
| Suma de cuadrados total | `np.sum`, `np.mean` | $SCT=\sum_i\sum_j(X_{ij}-\bar X)^2$ |
| Suma de cuadrados tratamientos | `np.sum`, `np.mean` | $SCTr=\sum_i n_i(\bar X_i-\bar X)^2$ |
| Suma de cuadrados error | `np.sum`, `np.mean` | $SCE=\sum_i\sum_j(X_{ij}-\bar X_i)^2$ |
| Cuadrados medios | `np.sum` | $CM_{Tr}=\dfrac{SCTr}{k-1};\quad CM_E=\dfrac{SCE}{N-k}$ |
| Valor P | `stats.f.sf` | $P(F\ge F_{obs})$ |
| Valor crítico F | `stats.f.ppf` | $F_{1-\alpha;\,k-1,\,N-k}$ |
| DMS (LSD) | `stats.t.ppf`, `np.sqrt` | $DMS=t_{1-\alpha/2,\,N-k}\sqrt{CM_E\left(\dfrac1{n_i}+\dfrac1{n_j}\right)}$ |
| Scheffé | `stats.f.ppf`, `np.sqrt` | $S=\sqrt{(k-1)F_{1-\alpha;\,k-1,\,N-k}\,CM_E\left(\dfrac1{n_i}+\dfrac1{n_j}\right)}$ |
| Tukey (muestras iguales) | `stats.tukey_hsd` | $q=\dfrac{\lvert\bar X_i-\bar X_j\rvert}{\sqrt{CM_E/n}}$ |
| Tukey–Kramer (muestras desiguales) | `stats.tukey_hsd` | ajusta $EE$ con $\dfrac{CM_E}{2}\left(\dfrac1{n_i}+\dfrac1{n_j}\right)$ |
| Homogeneidad de varianzas | `stats.levene` | $H_0:\sigma_1^2=\cdots=\sigma_k^2$ |
| Normalidad de residuos | `stats.shapiro` | $H_0:\text{residuos}\sim N(\mu,\sigma^2)$ |

---

# 7. Simbología general

| Símbolo | Significado |
|---|---|
| $\mu$ | Media poblacional |
| $\bar X$ | Media muestral |
| $\sigma$ | Desviación estándar poblacional |
| $\sigma^2$ | Varianza poblacional |
| $S$ | Desviación estándar muestral |
| $S^2$ | Varianza muestral |
| $S_p^2$ | Varianza combinada (pooled) |
| $n$ | Tamaño de muestra |
| $N$ | Número total de observaciones |
| $k$ | Número de grupos o categorías |
| $p$ | Proporción poblacional |
| $\hat p$ | Proporción muestral |
| $q$ | Complemento de una proporción: $1-p$ |
| $\alpha$ | Nivel de significancia |
| $1-\alpha$ | Nivel de confianza |
| $EE$ | Error estándar |
| $gl$ | Grados de libertad |
| $O_i$ | Frecuencia observada |
| $E_i$ | Frecuencia esperada |
| $CM$ | Cuadrado medio |
| $SC$ | Suma de cuadrados |
| $D_0$ | Diferencia hipotética entre dos medias |
| $F$ | Estadístico de Fisher |
| $Z$ | Estadístico normal estándar |
| $t$ | Estadístico t de Student |
| $\chi^2$ | Estadístico Chi-cuadrado |

---

# 8. Consideraciones importantes

- `ddof=0` calcula la varianza con divisor $n$; `ddof=1` con divisor $n-1$.
- La fórmula de dos medias con $S_p$ corresponde a **varianzas iguales**; para varianzas distintas se usa **Welch** (`equal_var=False`).
- En pruebas **bilaterales** de $Z$ o $t$ el valor P considera ambas colas; en $\chi^2$ y $F$ normalmente la cola derecha (`sf`).
- En **Chi-cuadrado**, al estimar parámetros de la distribución se ajustan los grados de libertad ($gl=k-1-p$).
- En **ANOVA**, comprobar normalidad de residuos (`stats.shapiro`) y homogeneidad de varianzas (`stats.levene`) antes de interpretar.
- `stats.binomtest(x, n).proportion_ci()` devuelve el IC exacto (Clopper–Pearson) de una proporción; la aproximación normal es solo para $n$ grande.
- Para diferencia de proporciones, distingue entre **IC/contraste con $p_1,p_2$ conocidas** (denominador con $p_1q_1/n_1+p_2q_2/n_2$) y **contraste con $H_0:p_1=p_2$** (denominador con $\hat p$ combinada).
- `stats.norm.fit` es específico de la normal; para otras distribuciones usa `optimize.minimize` sobre la log-verosimilitud.