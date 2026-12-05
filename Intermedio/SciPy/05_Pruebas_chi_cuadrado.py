import numpy as np
from scipy import stats

#Problema 17)
observados=np.array([15,18,22,17,25,23])
n=120
k=np.size(observados)
alpha=0.05
gl=k-1
#H0: u1=u2=...=1/6 (uniforme)
E=n/k
Ei=np.ones(np.size(observados))*E

xi_critico=stats.chi2.ppf(1-alpha,gl)

xi_calculado1=sum(((observados-Ei)**2)/Ei)

xi_calculado2=stats.chisquare(observados).statistic

print(f"El valor Chi-cuadrado critico es {np.round(xi_critico,4)}")
print(f"El valor Chi-cuadrado calculado (sin operadores) es {np.round(xi_calculado1,4)}")
print(f"El valor Chi-cuadrado calculado (con operadores) es {np.round(xi_calculado2,4)}")
if xi_calculado1 > xi_critico:
    print("Rechazamos la hipotesis nula H0\n")
else:
    print("No rechazamos la hipotesis nula H0\n")


#Problema 19
total=np.array([[40,25,35],
               [30,40,30]])
filas, columnas=np.shape(total)
sum_filas=np.sum(total, axis=1)
sum_columnas=np.sum(total, axis=0)
sum_total=sum(sum_filas)
print(f"Datos del problema \n{total}")
print(f"Suma de filas {sum_filas}")
print(f"Suma de columnas {sum_columnas}")
E = np.zeros((filas, columnas))

for i in range(filas):
    for j in range(columnas):
        E[i, j] = (sum_filas[i] * sum_columnas[j])/sum_total
print(f"Cada Eij es  \n{E}")

X=np.zeros((filas,columnas))
chi2=np.zeros((filas,columnas))
chi2=0
for i in range (filas):
    for j in range(columnas):
        X[i, j]=(((total[i,j]-E[i,j])**2)/E[i,j])
      
        chi2+=X[i,j]

xi_calculado=chi2
print(f"El valor Chi-cuadrado calculado es {np.round(xi_calculado,4)}")

xi_critico=stats.chi2.ppf(1-alpha,(filas-1)*(columnas-1))
print(f"El valor Chi-cuadrado critico es {np.round(xi_critico,4)}")
if xi_calculado > xi_critico:
    print("Rechazamos la hipotesis nula H0\n")
else:
    print("No rechazamos la hipotesis nula H0\n")

"""
Segunda forma usando numpy
chi2_contingency(total) devuelve una tupla con 4 valores:
    0. Chi-cuadrado calculado
    1. p-valor
    2. Grados de libertad
    3. Matriz de frecuencias esperadas
"""
xi_calculado2=stats.chi2_contingency(total)[0]
print(f"El valor Chi-cuadrado calculado (con numpy) es {np.round(xi_calculado2,4)}")
p_valor=stats.chi2_contingency(total)[1]
print(f"El p-valor es {np.round(p_valor,4)}")
gl=stats.chi2_contingency(total)[2]
print(f"Los grados de libertad son {gl}")
E=stats.chi2_contingency(total)[3]
print(f"La matriz de frecuencias esperadas es \n{E}")