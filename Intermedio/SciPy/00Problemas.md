# Banco de problemas de Estadística – Python (NumPy y SciPy)

## Importaciones

```python
import numpy as np
from scipy import stats, optimize
```

# 1. Distribuciones muestrales

## Problema 1. Distribución de la media (σ conocida)

Una fábrica produce focos cuya duración tiene una distribución normal con media de 1200 horas y desviación estándar de 100 horas. Se selecciona una muestra aleatoria de 36 focos.

Calcula:

a) La probabilidad de que la duración media sea mayor que 1230 horas.

b) La probabilidad de que la duración media esté entre 1180 y 1220 horas.

c) El valor de la duración media que no supera el 95% de las muestras.

## Problema 2. Distribución de la media (σ desconocida)

Una muestra de 16 estudiantes presenta una calificación media de 14.5 puntos y una desviación estándar muestral de 2 puntos.

Suponiendo normalidad, calcula:

a) La probabilidad de que la media muestral se encuentre a más de 1 punto de la media poblacional, si μ = 14.

b) El valor crítico de t para un nivel de confianza del 95%.

## Problema 3. Distribución de proporciones

En una universidad, el 60% de los estudiantes utiliza Python. Se seleccionan aleatoriamente 200 estudiantes.

Calcula:

a) La probabilidad de que más del 65% utilice Python.

b) La probabilidad de que la proporción esté entre 55% y 65%.

c) La desviación estándar de la proporción muestral.

## Problema 4. Distribución de varianzas

Una máquina llena botellas con una distribución normal. La varianza poblacional es de 25 ml². Se toma una muestra de 20 botellas.

Calcula la probabilidad de que la varianza muestral sea mayor que 40 ml².

---

# 2. Estimación puntual

## Problema 5. Estimadores insesgados

Se registraron los siguientes tiempos de ejecución (ms) de un programa:

```python
datos = np.array([12, 15, 14, 18, 11, 16, 14, 20, 13, 17])
```

Calcula:

a) La media muestral.

b) La varianza utilizando ddof=0.

c) La varianza utilizando ddof=1.

d) Explica cuál de las dos varianzas es un estimador insesgado de la varianza poblacional.

## Problema 6. Estimador eficiente

Se consideran dos estimadores de un parámetro poblacional obtenidos mediante simulación:

```python
estimador_A = np.array([10.1, 9.9, 10.0, 10.2, 9.8])
estimador_B = np.array([11.0, 9.0, 10.5, 9.5, 10.0])
```

Calcula:

a) La media de cada estimador.

b) La varianza de cada estimador.

c) Determina cuál es más eficiente.

## Problema 7. Método de momentos

Una variable aleatoria sigue una distribución de Poisson con parámetro desconocido λ.

Se obtiene la muestra:

```python
datos = np.array([2, 3, 1, 4, 2, 5, 3, 2, 4, 4])
```

Calcula:

a) El estimador de momentos de λ.

b) La probabilidad estimada de que X = 3.

c) La probabilidad estimada de que X ≤ 2.

## Problema 8. Máxima verosimilitud

Se tiene una muestra de una población normal:

```python
datos = np.array([8, 10, 12, 9, 11, 13, 10, 7, 12, 8])
```

Calcula:

a) El estimador de máxima verosimilitud de la media.

b) El estimador de máxima verosimilitud de la varianza.

c) Utiliza stats.norm.fit() para obtener ambos estimadores.

---

# 3. Intervalos de confianza

## Problema 9. Intervalo para una media (σ conocida)

Una empresa desea estimar el peso promedio de sus productos. Se conoce que la desviación estándar poblacional es de 8 gramos.

Se toma una muestra de 64 productos y se obtiene una media de 250 gramos.

Construye el intervalo de confianza del 95% para la media poblacional.

## Problema 10. Intervalo para una media (σ desconocida)

Se obtiene la siguiente muestra de tiempos de atención (minutos):

```python
datos = np.array([12, 15, 13, 14, 16, 11, 15, 13, 14, 12])
```

Calcula el intervalo de confianza del 95% para la media poblacional, suponiendo normalidad.

## Problema 11. Intervalo para una varianza

Una muestra de 20 observaciones de una población normal presenta una varianza muestral de 16.

Construye un intervalo de confianza del 95% para la varianza poblacional.

## Problema 12. Tamaño de muestra

Una universidad desea estimar el promedio de horas de estudio de sus alumnos.

Se conoce que:

- Desviación estándar poblacional: 4 horas.
- Error máximo permitido: 0.5 horas.
- Nivel de confianza: 95%.

Determina el tamaño mínimo de muestra necesario.

---

# 4. Pruebas de hipótesis

## Problema 13. Prueba para una media (σ conocida)

Una empresa afirma que sus trabajadores producen en promedio 50 unidades diarias. Se conoce que la desviación estándar poblacional es de 8 unidades.

Se selecciona una muestra de 36 trabajadores y se obtiene una media de 53 unidades.

Con un nivel de significancia de 5%, determina si existe evidencia para afirmar que la producción media es superior a 50 unidades.

## Problema 14. Prueba para dos medias (σ desconocidas)

Se desea comparar las calificaciones de dos métodos de enseñanza.

```python
A = np.array([15, 16, 14, 17, 15, 18, 16])
B = np.array([12, 14, 13, 15, 11, 14, 13])
```

Determina si existe diferencia significativa entre las medias de ambos métodos, utilizando:

- Nivel de significancia: 5%.
- Prueba bilateral.
- Varianzas iguales.

## Problema 15. Prueba para una varianza

Una máquina debe presentar una varianza de producción de 9 unidades².

Se toma una muestra de 15 productos y se obtiene una varianza muestral de 16 unidades².

Determina si la varianza poblacional es diferente de 9, con un nivel de significancia del 5%.

Supón normalidad.

## Problema 16. Prueba para una proporción

Una universidad afirma que el 70% de sus estudiantes aprueba un determinado curso.

En una muestra de 150 estudiantes, 93 aprobaron.

Contrasta si la proporción real es diferente del 70%, utilizando:

- Nivel de significancia: 5%.
- Prueba bilateral.

---

# 5. Pruebas Chi-cuadrado

## Problema 17. Bondad de ajuste a una distribución uniforme

Se lanza un dado 120 veces y se obtienen las siguientes frecuencias:

```python
observados = np.array([15, 18, 22, 17, 25, 23])
```

Determina si el dado puede considerarse equilibrado.

Utiliza un nivel de significancia del 5%.

## Problema 18. Ajuste a una distribución Poisson

Una empresa registra el número de fallas de sus equipos durante un día.

Se obtienen los siguientes datos:

```python
datos = np.array([
    0, 1, 2, 1, 3, 0, 2, 1, 4, 2,
    1, 0, 3, 2, 1, 2, 0, 1, 3, 2
])
```

Determina si los datos se ajustan a una distribución de Poisson.

Debes:

a) Estimar λ.

b) Calcular las frecuencias esperadas.

c) Agrupar las categorías cuando sea necesario.

d) Realizar la prueba Chi-cuadrado al 5%.

## Problema 19. Prueba de independencia

Se desea estudiar si existe relación entre el género de los estudiantes y su preferencia por un lenguaje de programación.

| | Python | Java | C++ |
|---|---:|---:|---:|
| Grupo A | 40 | 25 | 35 |
| Grupo B | 30 | 40 | 30 |

Determina si existe asociación entre ambas variables con un nivel de significancia del 5%.

## Problema 20. Prueba de homogeneidad

Tres universidades desean comparar las preferencias de sus estudiantes respecto a una modalidad de enseñanza.

| Universidad | Presencial | Virtual | Híbrida |
|---|---:|---:|---:|
| A | 50 | 30 | 20 |
| B | 40 | 40 | 20 |
| C | 30 | 35 | 35 |

Determina si las proporciones de preferencias son iguales en las tres universidades.

Utiliza α = 0.05.

---

# 6. ANOVA

## Problema 21. ANOVA de un factor

Se desea determinar si existen diferencias significativas entre los tiempos de ejecución de tres algoritmos.

```python
A = np.array([12, 14, 13, 15, 11])
B = np.array([16, 18, 17, 19, 15])
C = np.array([13, 12, 14, 11, 15])
```

Realiza:

a) Planteamiento de hipótesis.

b) Cálculo de las medias de cada grupo.

c) Prueba ANOVA utilizando stats.f_oneway().

d) Decisión con α = 0.05.

## Problema 22. Tabla ANOVA manual

Se estudian tres métodos de enseñanza y sus resultados:

```python
A = np.array([10, 12, 11, 13])
B = np.array([14, 15, 13, 16])
C = np.array([18, 17, 19, 16])
```

Construye manualmente la tabla ANOVA:

- Suma de cuadrados total (SCT).
- Suma de cuadrados entre tratamientos (SCTr).
- Suma de cuadrados del error (SCE).
- Cuadrados medios.
- Estadístico F.
- Valor p.

## Problema 23. Comparaciones múltiples: DMS y Scheffé

Se utilizan los siguientes datos:

```python
A = np.array([10, 12, 11, 13, 10])
B = np.array([14, 15, 13, 16, 14])
C = np.array([18, 17, 19, 16, 18])
```

Después de realizar el ANOVA, aplica:

a) Método DMS (LSD).

b) Método de Scheffé.

c) Determina qué pares de medias presentan diferencias significativas.

Utiliza un nivel de significancia del 5%.

## Problema 24. Supuestos del ANOVA y Tukey

Se comparan cuatro métodos de programación:

```python
A = np.array([10, 11, 12, 10, 11])
B = np.array([13, 14, 12, 13, 14])
C = np.array([15, 16, 14, 15, 16])
D = np.array([11, 12, 10, 11, 12])
```

Realiza:

a) Prueba de homogeneidad de varianzas utilizando stats.levene().

b) Prueba de normalidad utilizando stats.shapiro() sobre los residuos del modelo.

c) ANOVA de un factor.

d) Comparaciones múltiples mediante stats.tukey_hsd().

e) Interpreta los resultados.
