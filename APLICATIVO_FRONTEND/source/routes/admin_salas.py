

from flask import Blueprint, render_template, request, redirect, url_for, flash
from source import utils

admin_salas_bp = Blueprint("admin_salas_bp", __name__)


@admin_salas_bp.route("/admin/salas", methods=["GET"])
def listar_salas():
    acceso = utils.verificar_sesion("admin")
    if acceso:
        return acceso

    error, salas, codigo = utils.llamar("GET", "/salas")

    if error:
        return utils.manejar_error(salas, codigo, url_for("index"))

    error, sedes, codigo = utils.llamar("GET", "/sedes")

    if error:
        return utils.manejar_error(sedes, codigo, url_for("index"))

    return render_template(
        "admin_salas.html",
        salas=salas,
        sedes=sedes,
        seccion="backoffice"
    )


@admin_salas_bp.route("/admin/salas/crear", methods=["POST"])
def crear_sala():
    acceso = utils.verificar_sesion("admin")
    if acceso:
        return acceso

    datos = utils.tomar_campos(
        request.form, ("id_sede", "numero", "capacidad")
    )
    
    numero = datos["numero"].strip()

    if numero.isdigit():
        datos["numero"] = f"Sala {int(numero)}"

    error, resultado, codigo = utils.llamar("POST", "/salas", datos)

    if error:
        flash(resultado, "error")
    else:
        flash(resultado["message"], "ok")

    return redirect(url_for("admin_salas_bp.listar_salas"))


@admin_salas_bp.route("/admin/salas/<int:id_sala>/editar", methods=["GET"])
def formulario_editar_sala(id_sala):
    acceso = utils.verificar_sesion("admin")
    if acceso:
        return acceso

    error, sala, codigo = utils.llamar("GET", f"/salas/{id_sala}")

    if error:
        return utils.manejar_error(
            sala, codigo, url_for("admin_salas_bp.listar_salas")
        )

    error, sedes, codigo = utils.llamar("GET", "/sedes")

    if error:
        return utils.manejar_error(
            sedes, codigo, url_for("admin_salas_bp.listar_salas")
        )

    return render_template(
        "admin_sala_editar.html",
        sala=sala,
        sedes=sedes,
        seccion="backoffice"
    )


@admin_salas_bp.route("/admin/salas/<int:id_sala>/editar", methods=["POST"])
def editar_sala(id_sala):
    acceso = utils.verificar_sesion("admin")
    if acceso:
        return acceso

    datos = utils.tomar_campos(
        request.form, ("id_sede", "numero", "capacidad")
    )

    if "numero" in datos:
        numero = datos["numero"].strip()

        if numero.isdigit():
            datos["numero"] = f"Sala {int(numero)}"

    error, resultado, codigo = utils.llamar(
        "PUT", f"/salas/{id_sala}", datos
    )

    if error:
        flash(resultado, "error")
    else:
        flash(resultado["message"], "ok")

    return redirect(url_for("admin_salas_bp.listar_salas"))


@admin_salas_bp.route("/admin/salas/<int:id_sala>/eliminar", methods=["GET"])
def confirmar_eliminar_sala(id_sala):
    acceso = utils.verificar_sesion("admin")
    if acceso:
        return acceso

    error, sala, codigo = utils.llamar("GET", f"/salas/{id_sala}")

    if error:
        return utils.manejar_error(
            sala, codigo, url_for("admin_salas_bp.listar_salas")
        )

    return render_template(
        "admin_sala_eliminar.html",
        sala=sala,
        seccion="backoffice"
    )


@admin_salas_bp.route("/admin/salas/<int:id_sala>/eliminar", methods=["POST"])
def eliminar_sala(id_sala):
    acceso = utils.verificar_sesion("admin")
    if acceso:
        return acceso

    error, resultado, codigo = utils.llamar("DELETE", f"/salas/{id_sala}")

    if error:
        return utils.manejar_error(
            resultado, codigo, url_for("admin_salas_bp.listar_salas")
        )

    flash(resultado["message"], "ok")

    return redirect(url_for("admin_salas_bp.listar_salas"))

