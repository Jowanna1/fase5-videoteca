peliculas=[
    ["Dune", 2021, 8.5, "Ciencia ficción"],
    ["Barbie", 2023, 7.2, "Comedia"],
    ["Oppenheimer", 2023, 8.8, "Drama"],
    ["Spider-Man: A través del Spider-Verso", 2023, 9.0, "Animación"],
    ["Intensamente 2", 2024, 8.1, "Animación"],
    ["El padrino", 1972, 9.5, "Drama"],
    ["John Wick 4", 2023, 8.0, "Acción"]
]

#definimos la función
def mostrar_mejores_peliculas(peliculas):
    contador=0
    for i in peliculas:
        if i[2] >= 8.0:
            if i[1] >= 2021:
                contador += 1
    return contador


total=mostrar_mejores_peliculas(peliculas)
print("El total de películas con calificación mayor o igual a 8.0 y estrenadas a partir del año 2021 es:", total) 