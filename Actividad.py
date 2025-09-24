import numpy as np
import pandas as pd
import random

#1
np.random.seed(42)
n = 500

# 2.
edad = np.random.randint(16, 30, n)
genero = np.random.choice(['Masculino', 'Femenino'], n)
origen = np.random.choice(['Barranquilla', 'Cartagena', 'Santa Marta', 'Otro'], n)

# 3.
promedio_colegio = np.round(np.random.normal(3.5, 0.5, n), 2)
promedio_colegio = np.clip(promedio_colegio, 0, 5)

examen_admision = np.random.randint(100, 400, n)
notas_semestre1 = np.round(np.random.normal(3.0, 0.7, n), 2)
notas_semestre1 = np.clip(notas_semestre1, 0, 5)

# 4.
nivel_socioeco = np.random.choice(['Bajo', 'Medio', 'Alto'], n, p=[0.5, 0.35, 0.15])
beca = np.random.choice([0, 1], n, p=[0.7, 0.3])  # 1 = sí, 0 = no
prestamo = np.random.choice([0, 1], n, p=[0.6, 0.4])

# 5.
prob_desercion = (
    (promedio_colegio < 3) * 0.3 +
    (notas_semestre1 < 3) * 0.4 +
    (nivel_socioeco == 'Bajo') * 0.2 +
    (beca == 0) * 0.1
)

dropout = [1 if random.random() < p else 0 for p in prob_desercion]

# 6.
data = pd.DataFrame({
    'Edad': edad,
    'Genero': genero,
    'Origen': origen,
    'Promedio_Colegio': promedio_colegio,
    'Examen_Admision': examen_admision,
    'Notas_Semestre1': notas_semestre1,
    'Nivel_Socioeconomico': nivel_socioeco,
    'Beca': beca,
    'Prestamo': prestamo,
    'Dropout': dropout
})

# 7.
for col in ['Edad', 'Promedio_Colegio', 'Notas_Semestre1']:
    data.loc[data.sample(frac=0.02).index, col] = np.nan


data.loc[data.sample(frac=0.01).index, 'Edad'] = 60
data.loc[data.sample(frac=0.01).index, 'Notas_Semestre1'] = 10

# 8.
data.to_csv("dataset_desercion.csv", index=False)

# 9.
print("Dimensiones del dataset:", data.shape)
print("\nVista previa del dataset:")
print(data.head(10))

print("\nValores nulos por columna:")
print(data.isnull().sum())