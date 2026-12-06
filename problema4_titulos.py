"""
Fundamentos de Programación (213022) - Fase 5 - Evaluación Final POA
Problema 4: Videoteca digital

Se cuenta cuántos títulos del catálogo cumplen, al mismo tiempo:
  - Calificación mayor o igual a un umbral definido
  - Año de lanzamiento mayor o igual a un año límite establecido
"""

# ---------------------------------------------------------------
# Datos iniciales: matriz con 9 títulos
# Formato por fila: [Título, Año de lanzamiento, Calificación (1 a 10), Género]
# ---------------------------------------------------------------
catalogo = [
    ["Inception", 2010, 8.8, "Ciencia ficción"],
    ["Interstellar", 2014, 8.7, "Ciencia ficción"],
    ["Coco", 2017, 8.4, "Animación"],
    ["Parásitos", 2019, 8.5, "Thriller"],
    ["Cats", 2019, 3.4, "Musical"],
    ["Avatar: El camino del agua", 2022, 7.6, "Aventura"],
    ["Oppenheimer", 2023, 8.3, "Drama"],
    ["Dune: Parte Dos", 2024, 8.5, "Ciencia ficción"],
    ["El Rey León", 1994, 8.5, "Animación"],
]

# Criterios definidos
UMBRAL_CALIFICACION = 8.0
ANIO_LIMITE = 2015


# ---------------------------------------------------------------
# Módulo (función): cuenta los títulos que cumplen ambos criterios
# ---------------------------------------------------------------
def contar_titulos(matriz, umbral, anio_limite):
    contador = 0
    for fila in matriz:
        anio = fila[1]
        calificacion = fila[2]
        if calificacion >= umbral and anio >= anio_limite:
            contador = contador + 1
    return contador


# ---------------------------------------------------------------
# Programa principal
# ---------------------------------------------------------------
print("=== VIDEOTECA DIGITAL ===")
print()
print("Catálogo:")
for fila in catalogo:
    print(f"  {fila[0]} | {fila[1]} | {fila[2]} | {fila[3]}")

print()
print("Criterios:")
print(f"  Calificación mayor o igual a {UMBRAL_CALIFICACION}")
print(f"  Año de lanzamiento mayor o igual a {ANIO_LIMITE}")

total = contar_titulos(catalogo, UMBRAL_CALIFICACION, ANIO_LIMITE)

print()
print(f"Total de títulos que cumplen ambos criterios: {total}")
