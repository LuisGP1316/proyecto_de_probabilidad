import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

#continua
a, b = 1, 3
x = np.linspace(a, b, 100)
pdf = stats.uniform.pdf(x, loc=a, scale=b-a)
plt.plot(x, pdf, label='Distribución Uniforme')
plt.xlabel('Valor')
plt.ylabel('Densidad de Probabilidad')
plt.title('Distribución Uniforme para a=' + str(a) + ' b=' + str(b))
plt.legend()
plt.show()

#grafica de la exponencial

i= 1
while(i <= 3):
    lambda_param = i
    x = np.linspace(0, 10, 100)
    pdf = stats.expon.pdf(x, scale=1/lambda_param)
    plt.plot(x, pdf, label='Distribución Exponencial landa =' + str(i))
    plt.xlabel('Valor')
    plt.ylabel('Densidad de Probabilidad')
    plt.title('Distribución Exponencial')
    i+=1
plt.legend()
plt.show()

# Graficando Gamma
i=0
while(i<=2):
    a = (2.6 + i)# parametro de forma.
    gamma = stats.gamma(a)
    x = np.linspace(gamma.ppf(0.01), gamma.ppf(0.99), 100)
    fp = gamma.pdf(x) # Función de Probabilidad
    plt.plot(x, fp, label='Distribución Gamma a=' +str(a))
    plt.title('Distribución Gamma')
    plt.ylabel('probabilidad')
    plt.xlabel('valores')
    i+=1
plt.legend()
plt.show()


# Graficando Beta
i=0
while(i<=2):
    a, b = 2.3+i, 0.6+2*i # parametros de forma.
    beta = stats.beta(a, b)
    x = np.linspace(beta.ppf(0.01), beta.ppf(0.99), 100)
    fp = beta.pdf(x) # Función de Probabilidad
    plt.plot(x, fp, label='Distribución Beta con a y b =' +str(a) + " "+str(b))
    plt.title('Distribución Beta')
    plt.ylabel('probabilidad')
    plt.xlabel('valores')
    i+=1
plt.legend()
plt.show()

# Graficando Chi cuadrado
i=0
while(i<=2):
    df = 34 - i*3 # parametro de forma.
    chi2 = stats.chi2(df)
    x = np.linspace(chi2.ppf(0.01), chi2.ppf(0.99), 100)
    fp = chi2.pdf(x) # Función de Probabilidad
    plt.plot(x, fp, label='Distribución Chi-Cuadrado con df = ' +str(df))
    plt.title('Distribución Chi cuadrado')
    plt.ylabel('probabilidad')
    plt.xlabel('valores')
    i+=1
plt.legend()
plt.show()

#Graficando t de Student
i=0
while(i<=2):
    df = 50 + i*4# parametro de forma.
    t = stats.t(df)
    x = np.linspace(t.ppf(0.01), t.ppf(0.99), 100)
    fp = t.pdf(x) # Función de Probabilidad
    plt.plot(x, fp, label='Distribución T con df =' +str(df))
    plt.title('Distribución t de Student')
    plt.ylabel('probabilidad')
    plt.xlabel('valores')
    i+=1
plt.legend()
plt.show()

#graficando F
i=0
while(i<=2):
    dfn, dfd = 5+i, 10+i*2
    x = np.linspace(stats.f.ppf(0.01, dfn, dfd), stats.f.ppf(0.99, dfn, dfd), 100)
    pdf = stats.f.pdf(x, dfn, dfd)
    plt.plot(x, pdf, label='Distribución F con dfn y dfd = '+str(dfn)+" "+ str(dfd))
    plt.xlabel('Valor')
    plt.ylabel('Densidad de Probabilidad')
    plt.title('Distribución F')
    i+=1
plt.legend()
plt.show()