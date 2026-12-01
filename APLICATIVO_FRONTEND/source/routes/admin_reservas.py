
from flask import Blueprint, request, render_template, url_for
from source import utils

admin_reservas_bp = Blueprint("admin_reservas_bp", __name__)


@admin_reservas_bp.route("/admin/reservas", methods=["GET"])
def listar_reservas():
    acceso = utils.verificar_sesion("admin")
    if acceso:
        return acceso

    campos = (
        "id_reserva",
        "id_funcion",
        "id_usuario",
        "estado_compra",
        "fecha_desde",
        "fecha_hasta",
        "qr"
    )

    filtros = utils.tomar_campos(request.args, campos)
    
    for campo in ("fecha_desde", "fecha_hasta"):
        if filtros.get(campo):
            filtros[campo] = filtros[campo].replace("T", " ")

    error, respuesta, codigo = utils.llamar(
        "GET", "/reservas", params=filtros
    )

    if error:
        return utils.manejar_error(
            respuesta, codigo, url_for("backoffice_bp.backoffice")
        )

    reservas = respuesta.get("registros", [])

    return render_template(
        "admin_reservas.html",
        reservas=reservas,
        filtros=filtros,
        seccion="backoffice"
    )
