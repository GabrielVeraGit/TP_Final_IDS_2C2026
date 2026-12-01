from source.db import ejecutar_instruccion
from errors_code import ERROR_SERVIDOR


def obtener_ocupacion_funciones():
    query = """
        SELECT
            F.id_funcion,
            P.titulo AS pelicula,
            F.fecha_hora,
            SA.numero AS sala,
            SA.capacidad AS capacidad_total,
            CAST(COALESCE(SUM(R.cant_entradas), 0) AS SIGNED) AS entradas_ocupadas,
            SA.capacidad - CAST(COALESCE(SUM(R.cant_entradas), 0) AS SIGNED) AS entradas_disponibles,
            ROUND(
                COALESCE(SUM(R.cant_entradas), 0) * 100.0 / NULLIF(SA.capacidad, 0),
                2
            ) AS porcentaje_ocupacion
        FROM FUNCIONES F
        INNER JOIN PELICULAS P ON P.id_pelicula = F.id_pelicula
        INNER JOIN SALAS SA ON SA.id_sala = F.id_sala
        LEFT JOIN RESERVAS R
            ON R.id_funcion = F.id_funcion
            AND R.estado_compra <> 'cancelada'
        GROUP BY
            F.id_funcion, P.titulo, F.fecha_hora,
            SA.numero, SA.capacidad
        ORDER BY F.fecha_hora;
    """

    try:
        return False, ejecutar_instruccion(query)
    except Exception as e:
        return True, ERROR_SERVIDOR["INTERNAL_SERVER_ERROR"](
            f"Error DB obtener_ocupacion_funciones: {str(e)}"
        )


def obtener_ventas_por_genero():
    query = """
        SELECT
            P.genero,
            COALESCE(SUM(R.monto_a_pagar), 0) AS total_ventas,
            COUNT(R.id_reserva) AS cantidad_reservas,
            COALESCE(SUM(R.cant_entradas), 0) AS entradas_vendidas
        FROM PELICULAS P
        INNER JOIN FUNCIONES F ON F.id_pelicula = P.id_pelicula
        LEFT JOIN RESERVAS R
            ON R.id_funcion = F.id_funcion
            AND R.estado_compra <> 'cancelada'
        GROUP BY P.genero
        ORDER BY total_ventas DESC;
    """

    try:
        return False, ejecutar_instruccion(query)
    except Exception as e:
        return True, ERROR_SERVIDOR["INTERNAL_SERVER_ERROR"](
            f"Error DB obtener_ventas_por_genero: {str(e)}"
        )


def obtener_ocupacion_peliculas():
    query = """
        SELECT
            P.id_pelicula,
            P.titulo AS pelicula,
            COALESCE(SUM(SA.capacidad), 0) AS capacidad_total,
            COALESCE(SUM(V.entradas), 0) AS entradas_ocupadas,
            ROUND(
                COALESCE(SUM(V.entradas), 0) * 100.0 /
                NULLIF(SUM(SA.capacidad), 0),
                2
            ) AS porcentaje_ocupacion
        FROM PELICULAS P
        INNER JOIN FUNCIONES F ON F.id_pelicula = P.id_pelicula
        INNER JOIN SALAS SA ON SA.id_sala = F.id_sala
        LEFT JOIN (
            SELECT
                id_funcion,
                SUM(cant_entradas) AS entradas
            FROM RESERVAS
            WHERE estado_compra <> 'cancelada'
            GROUP BY id_funcion
        ) V ON V.id_funcion = F.id_funcion
        GROUP BY P.id_pelicula, P.titulo
        ORDER BY porcentaje_ocupacion DESC;
    """

    try:
        return False, ejecutar_instruccion(query)
    except Exception as e:
        return True, ERROR_SERVIDOR["INTERNAL_SERVER_ERROR"](
            f"Error DB obtener_ocupacion_peliculas: {str(e)}"
        )


def obtener_ventas_por_horario():
    query = """
        SELECT
            HOUR(F.fecha_hora) AS hora,
            COALESCE(SUM(R.cant_entradas), 0) AS entradas_vendidas,
            COALESCE(SUM(R.monto_a_pagar), 0) AS total_ventas
        FROM FUNCIONES F
        INNER JOIN RESERVAS R ON R.id_funcion = F.id_funcion
        WHERE R.estado_compra <> 'cancelada'
        GROUP BY HOUR(F.fecha_hora)
        ORDER BY entradas_vendidas DESC;
    """

    try:
        return False, ejecutar_instruccion(query)
    except Exception as e:
        return True, ERROR_SERVIDOR["INTERNAL_SERVER_ERROR"](
            f"Error DB obtener_ventas_por_horario: {str(e)}"
        )


def obtener_estadisticas_cancelaciones():
    query = """
        SELECT
            COUNT(*) AS total_reservas,
            COALESCE(SUM(CASE
                WHEN estado_compra = 'cancelada' THEN 1
                ELSE 0
            END), 0) AS reservas_canceladas,
            COALESCE(SUM(CASE
                WHEN estado_compra = 'cancelada' THEN cant_entradas
                ELSE 0
            END), 0) AS entradas_canceladas,
            COALESCE(ROUND(
                COALESCE(SUM(CASE
                    WHEN estado_compra = 'cancelada' THEN 1
                    ELSE 0
                END), 0) * 100.0 / NULLIF(COUNT(*), 0),
                2
            ), 0) AS porcentaje_cancelaciones
        FROM RESERVAS;
    """

    try:
        return False, ejecutar_instruccion(query)
    except Exception as e:
        return True, ERROR_SERVIDOR["INTERNAL_SERVER_ERROR"](
            f"Error DB obtener_estadisticas_cancelaciones: {str(e)}"
        )
