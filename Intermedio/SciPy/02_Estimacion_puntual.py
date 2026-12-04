import numpy as np
from scipy import stats,optimize

#Problema 5
datos=np.array([12,15,14,18,11,16,14,20,13,17])
media=sum(datos)/np.size(datos)
varianza1=np.var(datos, ddof=0)
varianza2=np.var(datos,ddof=1)

#Problema 6
estimador_A=np.array([10.1,9.9,10.0,10.2,9.8])
estimador_B=np.array([11.0,9.0,10.5,9.5,10.0])

media_A=sum(estimador_A)/np.size(estimador_A)
media_B=sum(estimador_B)/np.size(estimador_B)

if media_A>media_B:
    print("El estimador A es mejor que el estimador B")
else:
    print("El estimador B es mejor que el estimador A")

#Problema 8)

datos=np.array([8,10,12,9,11,13,10,7,12,8])
#Puedes cambiar de distribucion como "parametros=stats.distribucion.fit(arreglo)"
u,sigma=stats.norm.fit(datos)
varianza=sigma**2
