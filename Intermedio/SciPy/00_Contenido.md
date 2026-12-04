# Formulario de Estadística – SciPy y NumPy

## Importaciones

```python
import numpy as np
from scipy import stats, optimize
```

# 1. Distribuciones muestrales

| Tema | Funciones Python | Simbología matemática |
|---|---|---|
| Media (σ conocida) | `stats.norm.cdf`, `stats.norm.sf` | \(Z=\frac{\bar X-\mu}{\sigma/\sqrt n}\) |
| Media (σ desconocida) | `stats.t.cdf`, `stats.t.sf` | \(t=\frac{\bar X-\mu}{S/\sqrt n}\) |
| Proporción | `stats.norm.cdf`, `stats.norm.sf` | \(Z=\frac{\hat p-p}{\sqrt{pq/n}}\) |
| Varianza | `stats.chi2.cdf`, `stats.chi2.sf` | \(\chi^2=\frac{(n-1)S^2}{\sigma^2}\) |
| Diferencia de medias (σ conocidas) | `stats.norm.cdf`, `stats.norm.sf` | \(Z=\frac{(\bar X_1-\bar X_2)-(\mu_1-\mu_2)}{\sqrt{\frac{\sigma_1^2}{n_1}+\frac{\sigma_2^2}{n_2}}}\) |
| Diferencia de medias (σ desconocidas) | `stats.t.cdf`, `stats.t.sf` | \(t=\frac{(\bar X_1-\bar X_2)-(\mu_1-\mu_2)}{S_p\sqrt{\frac1{n_1}+\frac1{n_2}}}\) |
| Diferencia de proporciones | `stats.norm.cdf`, `stats.norm.sf` | \(Z=\frac{(\hat p_1-\hat p_2)-(p_1-p_2)}{\sqrt{p_1q_1/n_1+p_2q_2/n_2}}\) |
| Razón de varianzas | `stats.f.cdf`, `stats.f.sf` | \(F=\frac{S_1^2}{S_2^2}\) |
| Simulación | `stats.norm.rvs`, `np.mean` | \(X_1,X_2,\ldots,X_n;\quad \bar X=\frac{\sum X_i}{n}\) |

# 2. Estimación puntual

| Tema | Funciones Python | Simbología matemática |
|---|---|---|
| Estimador insesgado | `np.var(ddof=0)`, `np.var(ddof=1)` | \(E(\hat\theta)=\theta\) |
| Varianza poblacional (MLE) | `np.var(ddof=0)` | \(\hat\sigma^2_{MV}=\frac{\sum(X_i-\bar X)^2}{n}\) |
| Varianza muestral insesgada | `np.var(ddof=1)` | \(S^2=\frac{\sum(X_i-\bar X)^2}{n-1}\) |
| Estimador eficiente | `np.var` | \(\operatorname{Var}(\hat\theta)\) |
| Método de momentos | `np.mean`, `np.var`, `optimize.fsolve` | \(E(X^k)=\frac1n\sum X_i^k\) |
| Máxima verosimilitud | `stats.norm.fit`, `stats.norm.logpdf`, `optimize.minimize` | \(\hat\theta_{MV}=\arg\max_\theta L(\theta)\) |
| Mínimos cuadrados | `stats.linregress`, `np.polyfit`, `optimize.curve_fit` | \(\min\sum_{i=1}^n(y_i-\hat y_i)^2\) |

# 3. Intervalos de confianza

| Tema | Funciones Python | Simbología matemática |
|---|---|---|
| Media (σ conocida) | `stats.norm.interval`, `stats.norm.ppf` | \(\bar X\pm Z_{\alpha/2}\frac{\sigma}{\sqrt n}\) |
| Media (σ desconocida) | `stats.t.interval`, `stats.t.ppf` | \(\bar X\pm t_{\alpha/2,n-1}\frac{S}{\sqrt n}\) |
| Diferencia de medias | `stats.t.ppf`, `stats.norm.ppf` | \((\bar X_1-\bar X_2)\pm V_c\cdot EE\) |
| Varianza | `stats.chi2.ppf` | \(\left[\frac{(n-1)S^2}{\chi^2_{1-\alpha/2}},\frac{(n-1)S^2}{\chi^2_{\alpha/2}}\right]\) |
| Razón de varianzas | `stats.f.ppf` | \(\left[\frac{S_1^2/S_2^2}{F_{1-\alpha/2}},\frac{S_1^2/S_2^2}{F_{\alpha/2}}\right]\) |
| Proporción | `stats.norm.ppf`, `stats.binomtest` | \(\hat p\pm Z_{\alpha/2}\sqrt{\frac{\hat p(1-\hat p)}n}\) |
| Tamaño de muestra | `stats.norm.ppf`, `np.ceil` | \(n=\left(\frac{Z_{\alpha/2}\sigma}{E}\right)^2\) |

# 4. Pruebas de hipótesis

| Tema | Funciones Python | Simbología matemática |
|---|---|---|
| Región crítica | `.ppf` | \(Z_c,\ t_c,\ \chi_c^2,\ F_c\) |
| Valor P | `.sf`, `.cdf` | \(P(T\geq T_{obs})\) |
| Una media (σ conocida) | `stats.norm.sf` | \(Z=\frac{\bar X-\mu_0}{\sigma/\sqrt n}\) |
| Una media (σ desconocida) | `stats.ttest_1samp` | \(t=\frac{\bar X-\mu_0}{S/\sqrt n}\) |
| Dos medias (σ conocidas) | `stats.norm.sf` | \(Z=\frac{(\bar X_1-\bar X_2)-D_0}{EE}\) |
| Dos medias (σ desconocidas) | `stats.ttest_ind(equal_var=True/False)` | \(t=\frac{(\bar X_1-\bar X_2)-D_0}{EE}\) |
| Muestras pareadas | `stats.ttest_rel` | \(t=\frac{\bar d}{S_d/\sqrt n}\) |
| Una varianza | `stats.chi2.cdf`, `stats.chi2.sf` | \(\chi^2=\frac{(n-1)S^2}{\sigma_0^2}\) |
| Razón de varianzas | `stats.f.cdf`, `stats.f.sf`, `stats.levene` | \(F=\frac{S_1^2}{S_2^2}\) |
| Una proporción | `stats.binomtest`, `stats.norm.sf` | \(Z=\frac{\hat p-p_0}{\sqrt{p_0q_0/n}}\) |
| Dos proporciones | `stats.norm.sf`, `stats.fisher_exact` | \(Z=\frac{\hat p_1-\hat p_2}{\sqrt{\hat p(1-\hat p)(1/n_1+1/n_2)}}\) |
| Error tipo II y potencia | `stats.norm.cdf` | \(\beta=P(\text{no rechazar }H_0\mid H_1)\), Potencia \(=1-\beta\) |
| Normalidad | `stats.shapiro`, `stats.normaltest` | \(H_0:X\sim N(\mu,\sigma^2)\) |

# 5. Chi-cuadrado

| Tema | Funciones Python | Simbología matemática |
|---|---|---|
| Bondad de ajuste general | `stats.chisquare` | \(\chi^2=\sum\frac{(O_i-E_i)^2}{E_i}\) |
| Ajuste uniforme | `stats.chisquare` | \(E_i=\frac{n}{k}\) |
| Ajuste binomial | `stats.binom.pmf`, `stats.chisquare` | \(P(X=x)=\binom nx p^xq^{n-x}\) |
| Ajuste Poisson | `stats.poisson.pmf`, `stats.chisquare` | \(P(X=x)=\frac{e^{-\lambda}\lambda^x}{x!}\) |
| Ajuste normal | `stats.norm.cdf`, `np.diff`, `stats.chisquare` | \(P(a<X\leq b)=F