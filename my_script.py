#importar la libreria de nump
import numpy as np
# imporat la libreria de pandas
import pandas as pd 

print("la version de numpy es: ", np.__version__)

# lista nativas de python
vector = [10,20,30,40,50,60]
print(vector)

print(vector[0])
print(vector[-1]) # ulimo elemento
print(vector[2])
print(vector[4])
print(vector[-2]) # penultimo elemento

# =================
# NUMPY
# =================

print("==trabajando con numpy===")

#creamos un verctor con numpy

vector_numpy = np.array([1,2,3,4,5])
print(vector_numpy)


#creamos un vector con numpy con los valores consecutivos
vector_numpy_consecutivo = np.arange(0,10)
print (vector_numpy_consecutivo)

#creamos un vector de 0 a 9 avanzando de 2 en 2 
vector_numpy_consecutivo_2 = np.arange(0,10,2)
print(vector_numpy_consecutivo_2)

#creamos un vector de 5 numeros aleatorios
vector_numpy_aleatorio = np.random.rand(5)
print(vector_numpy_aleatorio)

#creamos un vector de 5 numeros aleatorios con numeros enteros
vector_numpy_aleatorio_enteros = np.random.randint(0,100,5)
print(vector_numpy_aleatorio_enteros)
#=================
# PROPIEDADES DE NUMPY
#=================
print("=== PROPIEDADES DE NUMPY ===")

#tipo de daos de los elementos de array
print(vector_numpy_aleatorio.dtype)

#numero total de elementos del array
print(vector_numpy_aleatorio.size)

#numero de dimensiones del array
print(vector_numpy_aleatorio.ndim)

#=================
# OPERACIONES VECTORIZADAS
#=================
print("=== OPERACIONES VECTORIZADAS ===")

#Array de numpy
v = np.array([10,20,30,40])

#lista de python
lista_nativa = [10,20,30,40]

#multiplicacion de la lista de python
lista_multiplicacion = [ x * 2 for x in lista_nativa]
print(lista_multiplicacion)

#multiplicacion por escalar
print("multiplicacion por escalar: ", v * 5)

#suma por escalar
print("suma por escalar: ", v + 5)

#promedio
print("promedio: ", np.mean(v))

#suma total de elemenos 
print("sma total de elementos: ", np.sum(v))
#valor maximo
print("valor maximo: ", np.max(v))
#valor minimo
print("valor minimo: ", np.min(v))

#========================
# PANDAS
# =======================
print("=== TRABAJANDO CON PANDAS ===")

data = {
    "Nombre" : ["Ana", "Karina", "Camila", "Juan"],
    "Edad" : [30, 25, 5, 20],
    "Ciudad" : ["Bogota", "Medellin", "Cali", "Medellin"]
}

# Creamos un daraFrame

df = pd.DataFrame (data)

print (data)

#Mostrar el dataFrame
print (df)

print ("=== ACCESO A DATOS EN PANDAS ===")

#Accedemos a una sola columna
print(df["Nombre"])

#Accedemos a varias columnas
print (df[["Edad" , "Ciudad"]])

#Accedemos a una fila por indice
print (df.loc [3])
#==============
# OPERACIONES BASICAS EN PANDA
# =============
print("=== OPERACIONES BASICAS EN PANDA ===")

"aGREGAR UNA NUEVA COLUMNA"
df["Salario"] = [2000, 5000, 0, 2200]
print (df)

#calculos de estadostoca
promedio_edad = df["Edad"].mean()
salario_maximo = df["Salario"].max()
salario_minimo = df["Salario"].min()
salario_total = df["Salario"].sum()

print("promedio de edad: ", promedio_edad)
print("salario maximo: ", salario_maximo)
print("salario minimo: ", salario_minimo)
print("salario total: ", salario_total)

# ========================
# FILTRADO DE DATOS EN PANDAS
# ========================
print("=== FILTRADO DE DATOS EN PANDAS ===")

#Filtramos a personas con edad mayor a 20
mayores_a_20 = df[df["Edad"] > 20]
print(mayores_a_20)

#Filtramos a personas que viven en medellin
personas_medellin = df[df["Ciudad"]== "Medellin"]
print(personas_medellin)

# ========================
# IMPORTAR / EXPORTAR
# ========================
print("\n")

print(df)
#Exportar el DataFrame a un archivo CSV
df.to_csv("personas.csv", index=False)

#Importar el CSV para un nuevo dataFrame
nuevo_df2 = pd.read_csv("personas.csv")

print("\n")
print(nuevo_df2)

# ===================
# DATAFRAME VACIO 
# ===================

df_vacio = pd.DataFrame()
print (df_vacio)


# ======================
# CONVERSION A NYMPY
# ======================
# Convertir un DataFrame a un array de numpy
array_numpy = nuevo_df2.to_numpy()
print(array_numpy)