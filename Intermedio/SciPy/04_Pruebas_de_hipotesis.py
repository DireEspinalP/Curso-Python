import numpy as np
from scipy import optimize, stats

#Problema 13)
import numpy as np
from scipy import stats

u = 50
std = 8
n = 36
xbar = 53
alpha = 0.05

z_critico = stats.norm.ppf(1 - alpha)         
z_calculado = (xbar - u) / (std / np.sqrt(n))  
p_valor = 1 - stats.norm.cdf(z_calculado)      

print(f"Z crítico (α={alpha}) es {z_critico:.4f}")
print(f"Z calculado es {z_calculado:.4f}")
print(f"p-valor es {p_valor:.4f}")
#SOLO PARA LA COLA DERECHA
if z_calculado > z_critico:
    print("Rechazamos la hipótesis nula H0\n")
else:
    print("No rechazamos la hipótesis nula H0\n")

"""
Cola derecha:
    if z_calculado > z_critico:
        print("Rechazamos la hipótesis nula H0")
cola izquierda:
    if z_calculado < -z_critico:
        print("Rechazamos la hipótesis nula H0")

Bilateral:
    if abs(z_calculado) > z_critico:
        print("Rechazamos la hipótesis nula H0")

"""

#Problema 16
A = np.array([15, 16, 14, 17, 15, 18, 16])
B = np.array([12, 14, 13, 15, 11, 14, 13])
alpha=0.05
#es bilateral xd
nA=np.size(A)
nB=np.size(B)
xA=sum(A)/nA
xB=sum(B)/nB
sA=np.sqrt(np.var(A, ddof=1))
sB=np.sqrt(np.var(B, ddof=1))

sp_cuadrado=((nA-1)*(sA**2)+(nB-1)*(sB**2))/(nA+nB-2)

t_calculado=(xA-xB)/(np.sqrt((sp_cuadrado)*(1/nA+1/nB)))
gl=nA+nB-2
t_critico=stats.t.ppf(1-alpha/2,gl)
print(f"t_calculado es {t_calculado:.4f}")
print(f"t_critico es {t_critico:.4f}")

if abs(t_calculado)>t_critico:
    print("Rechazamos la hipotesis nula H0")
else:
    print("No rechazamos la hipotesis nula H0")