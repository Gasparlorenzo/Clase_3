""" Listas
provincias = ["Santa Fe","Cordoba","Buenos Aires","Entre Rios","Tierra del Fuego"]
print (provincias[2])
print (provincias[1:4:1])
print (type(provincias))
print (provincias[0:4:1])
provincias.append("Corrientes")
provincias.append("Santa Fe")
provincias.insert(3,"Santa Cruz")
provincias1 = ["Chubut", "Rio Negro"]
provincias.extend(provincias1)
del (provincias[7])
print (provincias)
ultimo = provincias[-1]
print (ultimo)
"""
""" tuplas
numeros_enteros = (1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20)
print (numeros_enteros[10:15:1])
print (numeros_enteros.count(5))
numeros_enteros_list = [numeros_enteros]
a, b, c, *_ = numeros_enteros
print(a, b, c)   
"""
alumnos = {"Gaspar": {"edad": 9,"Carrera": "Filosofia"}}
print (alumnos)
print (alumnos ["Gaspar"])
alumnos ["Gaspar"]["edad"] = 10
print (alumnos)
alumnos["Gaspar"]["Sexo"] = "M"
print (alumnos)
alumnos ["Gaspar"].pop("edad")
print (alumnos)
alumnos1 = {"Gaspar": {"Programacion II": 9,"Ciencias de Datos" : 10 ," Programacion I " :7}}
print (alumnos1)