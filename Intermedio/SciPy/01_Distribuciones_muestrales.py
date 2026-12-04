import numpy as np
from scipy import stats, optimize

#Problema 1

u=1200
std=100
var=std*std
n=36
x1=1230
#Como P(x>1230)=1-P(x<1230)
resultado_a=1-stats.norm.cdf((x1-u)/(std/np.sqrt(36))) 
# P(1180<x<1220)
cota_superior=stats.norm.cdf((1220-u)/(std/np.sqrt(36)))
cota_inferior=stats.norm.cdf((1180-u)/(std/np.sqrt(36)))
resultado_b=cota_superior-cota_inferior
x=(stats.norm.ppf(0.95))*(std/np.sqrt(36))+1200

