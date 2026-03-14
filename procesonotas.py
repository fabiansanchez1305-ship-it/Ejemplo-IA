import pandas as pd

#ACA LEEMOS DATOS DE EXCEL
#notas = pd.read_excel("notas_estudiantes.xlsx")

# ACA LEEMOS EXCEL DE GOOGLE SHEETS
notas = pd.read_csv("https://docs.google.com/spreadsheets/d/1sYWgoWbdTuRMa3aAxjmX5c-Ez8n8uJ2MtAef-4rsVLQ/export?format=csv")
print(notas)
#ACA ELIMINAMOS DATOS NULOS Y ACTUALIZAMOS ORIGINALES
notas = notas.dropna()

#ACA HALLAMOS LAS ESTADISTICAS
print(notas.describe())

#ACA SE HALLA EL PROMEDIO DE LA MATERIA MATEMATICAS
print(notas["Matematicas"].mean())

#ACA HALLAMOS LA DESVIACION ESTANDAR DE BIOLOGIA
print(notas["Biologia"].std())

print(notas)
