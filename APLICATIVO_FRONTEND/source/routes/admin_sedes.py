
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

    return render_template("admin_sedes.html", sedes=sedes, seccion="backoffice")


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


@admin_sedes_bp.route("/admin/sedes/<int:id_sede>/editar", methods=["GET"])
def formulario_editar_sede(id_sede):
    acceso = utils.verificar_sesion("admin")
    if acceso:
        return acceso

    error, sede, codigo = utils.llamar("GET", f"/sedes/{id_sede}")

    if error:
        return utils.manejar_error(
            sede, codigo, url_for("admin_sedes_bp.listar_sedes")
        )

    return render_template("admin_sede_editar.html", sede=sede, seccion="backoffice")


@admin_sedes_bp.route("/admin/sedes/<int:id_sede>/eliminar", methods=["GET"])
def confirmar_eliminar_sede(id_sede):
    acceso = utils.verificar_sesion("admin")
    if acceso:
        return acceso

    error, sede, codigo = utils.llamar("GET", f"/sedes/{id_sede}")

    if error:
        return utils.manejar_error(
            sede, codigo, url_for("admin_sedes_bp.listar_sedes")
        )

    return render_template("admin_sede_eliminar.html", sede=sede, seccion="backoffice")


@admin_sedes_bp.route("/admin/sedes/<int:id_sede>/eliminar", methods=["POST"])
def eliminar_sede(id_sede):
    acceso = utils.verificar_sesion("admin")
    if acceso:
        return acceso

    error, resultado, codigo = utils.llamar("DELETE", f"/sedes/{id_sede}")

    if error:
        return utils.manejar_error(
            resultado, codigo, url_for("admin_sedes_bp.listar_sedes")
        )

    flash(resultado["message"], "ok")

    return redirect(url_for("admin_sedes_bp.listar_sedes"))

