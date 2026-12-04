import numpy as np
from scipy import stats,optimize

#Problema 9)

# .interval(confianza, u, var)
std=8
var=std**2
u=250
n=64
confianza=0.95
inter_conf1=stats.norm.interval(confianza, u,  std/np.sqrt(n))
print(f"Intervalo de confianza normal es {np.round(inter_conf1,2)}\n")

#Problema 10)
datos=np.array([12,15,13,14,16,11,15,13,14,12])
varianza=np.var(datos, ddof=1)
n=np.size(datos)
std=np.sqrt(varianza)
media=sum(datos)/n
confianza=0.95
gl=n-1
inter_conf2=stats.t.interval(confianza,gl,media,std/np.sqrt(n))

print(f"Intervalo de confianza t-student es {np.round(inter_conf2,2)}\n")


#Problema 12)
std=4
error=0.5
confianza=0.95

z=stats.norm.ppf(1-(1-confianza)/2)
n=(z*std/error)**2
print(f"El resultado tamaño minimo de muestra necesario es {np.ceil(n)}")