"""
a. Indicar cuál es su resultado.
R//[12, 15, 18]

b. Describir paso a paso lo que hizo la función Map junto con la función
lambda de acuerdo con la siguiente línea de código.
R//1. Función lambda:
pythonlambda x, y, z: x + y + z

Recibe 3 parámetros y devuelve su sum
-------
2. Función map():
pythonmap(lambda x, y, z: x + y + z, lista1, lista2, lista3)

Toma elementos en la misma posición de cada lista
Aplica la lambda a cada conjunto de elementos

--------
3. Proceso iteración por iteración:
Iteración 1:

Toma: lista1[0]=1, lista2[0]=4, lista3[0]=7
Calcula: 1 + 4 + 7 = 12

Iteración 2:

Toma: lista1[1]=2, lista2[1]=5, lista3[1]=8
Calcula: 2 + 5 + 8 = 15

Iteración 3:

Toma: lista1[2]=3, lista2[2]=6, lista3[2]=9
Calcula: 3 + 6 + 9 = 18

------
4. Resultado:
[12, 15, 18]
"""
