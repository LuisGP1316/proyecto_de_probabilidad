#Agarramos la dsitribucion Geometrica
import random
import math
import numpy as np
import matplotlib.pyplot as plot
from scipy.stats import norm

def generarvalores(val, pro, n):
    while(len(val) < n):
        k = random.expovariate(pro)
        val.append(k)
    return val

def promedio(val):
    suma = 0
    for i in val:
        suma += i
    return suma/len(val)

#Asignamos un valor de p esta sera la probabilidad de exito

valores = []

a = 1
n = int(input("n:"))
N = int(input("N:"))

Nlista = []

landa = 3
Ex = 1/landa
Vx = 1/(landa**2)
    
while(a <= N):
    generarvalores(valores, landa, n)
    Nvar = (promedio(valores) - Ex)/(math.sqrt(Vx/n))
    Nlista.append(Nvar)
    a += 1
    valores = []

intervalos = []

a = -3.5

while(len(intervalos) <= 24):
    a += 0.25
    intervalos.append(a)


mu, sigma = 0, 1 # media y desvio estandar
normal = norm(mu, sigma)
x = np.linspace(normal.ppf(0.01),
                normal.ppf(0.99), 100)
fp = normal.pdf(x) # Función de Probabilidad

plot.plot(x, fp)

#Comente la parte de arriba y descomente esta para ver la dsitribucion en vez de la densidad
"""
mu, sigma = 0, 1

# Crear un rango de valores para x
x = np.linspace(mu - 3*sigma, mu + 3*sigma, 100)

# Calcular la CDF
cdf = norm.cdf(x, mu, sigma)

# Graficar la CDF
plot.plot(x, cdf, label='CDF')
"""

#Cambie acumulative a True si quiere ver la distribucion acumulada y False si quiere ver la densidad
plot.hist(x=Nlista, bins=intervalos, density=True, cumulative=False, color='#F2AB6D', rwidth=0.85) 
plot.title('Grafica para los Valores de N:' + str(N)+ " y n: "+str(n))
plot.xlabel('N')
plot.ylabel('Distribucion')

plot.show()