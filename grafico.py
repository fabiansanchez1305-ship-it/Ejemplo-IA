import matplotlib.pyplot as plt 
import pandas as pd 
notasEstudiantes = pd.read_excel("notas_estudiantes.xlsx")

nombres = ["jorge","ana","luis","andres","camila"]
edad = [31,28,25,50,10]

#estadisticas descriptivas
promedio = notasEstudiantes["Matematicas"].mean()
print(promedio)
print("estadisticas descriptiva generales")
print(notasEstudiantes.describe())

x = notasEstudiantes["Nombre"]
y = notasEstudiantes["Matematicas"]

plt.bar(x,y)
plt.xlabel("Nombres")
plt.ylabel("Nota")
plt.title("Nota de matematicas de los estudiantes")
plt.show()

plt.bar(nombres,edad)
plt.xlabel("nombres")
plt.ylabel("edad")
plt.title("nombres de personas registradas")
plt.show()

plt.plot(nombres,edad)
plt.xlabel("nombres")
plt.ylabel("edad")
plt.title("nombres de personas registradas")
plt.show()

plt.scatter(nombres,edad)
plt.xlabel("nombres")
plt.ylabel("edad")
plt.title("nombres de personas registradas")
plt.show()