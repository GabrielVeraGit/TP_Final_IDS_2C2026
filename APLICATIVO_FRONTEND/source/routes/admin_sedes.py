
from flask import Blueprint, render_template, request, redirect, url_for, flash
from source import utils

admin_sedes_bp = Blueprint("admin_sedes_bp", __name__)


@admin_sedes_bp.route("/admin/sedes", methods=["GET"])
def listar_sedes():
    acceso = utils.verificar_sesion("admin")
    if acceso:
        return acceso

    error, sedes, codigo = utils.llamar("GET", "/sedes")

    if error:
        return utils.manejar_error(sedes, codigo, url_for("index"))

    return render_template("admin_sedes.html", sedes=sedes, seccion="admin")


@admin_sedes_bp.route("/admin/sedes/crear", methods=["POST"])
def crear_sede():
    acceso = utils.verificar_sesion("admin")
    if acceso:
        return acceso

    datos = utils.tomar_campos(request.form, ("nombre", "direccion"))
    error, resultado, codigo = utils.llamar("POST", "/sedes", datos)

    if error:
        flash(resultado, "error")
    else:
        flash(resultado["message"], "ok")

    return redirect(url_for("admin_sedes_bp.listar_sedes"))


@admin_sedes_bp.route("/admin/sedes/<int:id_sede>/editar", methods=["POST"])
def editar_sede(id_sede):
    acceso = utils.verificar_sesion("admin")
    if acceso:
        return acceso

    datos = utils.tomar_campos(request.form, ("nombre", "direccion"))
    error, resultado, codigo = utils.llamar("PUT", f"/sedes/{id_sede}", datos)

    if error:
        flash(resultado, "error")
    else:
        flash(resultado["message"], "ok")

    return redirect(url_for("admin_sedes_bp.listar_sedes"))

