import matplotlib.pyplot as plt 
import pandas as pd 
valorpresupuesto = pd.read_excel("PRESUPUESTO IA.xlsx")

x = valorpresupuesto["INGRESOS"]
y = valorpresupuesto["ENE"]

plt.bar(x,y)
plt.xlabel("INGRESOS")
plt.ylabel("ENE")
plt.title("PRESUPUESTO ENERO")
plt.show()

#estadisticas descriptivas
promedio = valorpresupuesto["ENE"].mean()
print(promedio)
print("estadisticas descriptiva generales")
print(valorpresupuesto.describe())

#,sheet_name="Hoja2"