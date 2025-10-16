import random
from datetime import datetime, timedelta

class Individuo:
    def __init__(self, identificador, nombre, nacimiento, edad):
        self.identificador = identificador
        self.nombre = nombre
        self.nacimiento = nacimiento
        self.edad = edad

    def __repr__(self):
        return f"Individuo({self.identificador}, '{self.nombre}', {self.edad} años)"

class GestorBusqueda:
    def __init__(self, lista):
        self.lista = lista

    def filtrar(self, criterio, inicio=0, fin=None):
        if fin is None:
            fin = len(self.lista) - 1
        if inicio > fin:
            return []
        if inicio == fin:
            return [self.lista[inicio]] if criterio(self.lista[inicio]) else []
        mitad = (inicio + fin) // 2
        izq = self.filtrar(criterio, inicio, mitad)
        der = self.filtrar(criterio, mitad + 1, fin)
        return izq + der

    def comienza_por(self, letra):
        return lambda ind: ind.nombre.upper().startswith(letra.upper())

    def nacido_antes(self, fecha):
        return lambda ind: ind.nacimiento < fecha

    def rango_edad(self, min_edad, max_edad):
        return lambda ind: min_edad <= ind.edad <= max_edad

def generar_individuos(cantidad=1000):
    nombres = ["Luis", "Pablo", "Pepe", "Ana", "Alberto", "Sofía", "Catalina", "Lucía", "Fernanda", "Alicia"]
    apellidos = ["García", "Pérez", "López", "Martínez"]
    resultado = []
    for i in range(cantidad):
        nombre = random.choice(nombres) + " " + random.choice(apellidos)
        nacimiento = datetime.now() - timedelta(days=random.randint(18*365, 70*365))
        edad = (datetime.now() - nacimiento).days // 365
        resultado.append(Individuo(i, nombre, nacimiento.date(), edad))
    return resultado

if __name__ == "__main__":
    datos = generar_individuos(1000)
    buscador = GestorBusqueda(datos)

    print("DATOS GENERADOS")
    print(f"Total de Datos: {len(datos)}")
    print(f"Primeros 3 datos: {datos[:3]}")

    resultado_letra = buscador.filtrar(buscador.comienza_por("A"))
    print(f"Individuos cuyos nombres comienzan con A: {len(resultado_letra)} encontrados")

    resultado_fecha = buscador.filtrar(buscador.nacido_antes(datetime(1980, 1, 1).date()))
    print(f"Individuos nacidos antes del 1 de enero de 1980: {len(resultado_fecha)} encontrados")

    resultado_edad = buscador.filtrar(buscador.rango_edad(30, 40))
    print(f"Individuos con edad entre 30 y 40 años: {len(resultado_edad)} encontrados")

"""
T(n) = 2 T(n/2) + O(n)
a = 2
b = 2
log_b(a) = log_2(2) = 1
complejidad T(n) = 0(n log n)
    
"""