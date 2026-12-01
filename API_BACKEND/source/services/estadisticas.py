from source.repositories import estadisticas as repo


def obtener_ocupacion_funciones():
    return repo.obtener_ocupacion_funciones()


def obtener_ventas_por_genero():
    return repo.obtener_ventas_por_genero()

def obtener_ocupacion_peliculas():
    return repo.obtener_ocupacion_peliculas()


def obtener_ventas_por_horario():
    return repo.obtener_ventas_por_horario()


def obtener_estadisticas_cancelaciones():
    return repo.obtener_estadisticas_cancelaciones()