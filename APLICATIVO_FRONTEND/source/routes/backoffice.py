from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from source import API
from source import utils

def obtener_id_peli(registros:list):
    return registros["id_pelicula"]

backoffice_bp = Blueprint("backoffice_bp", __name__)


@backoffice_bp.route("/backoffice", methods=["GET"])
def backoffice():
    return render_template('backoff/backoffice.html')

@backoffice_bp.route("/new_admin", methods=["GET", "POST"])
def new_admin():
    acceso = utils.verificar_sesion("admin")
    if acceso:
        return acceso
    
    request_json=dict()
    if request.method == "POST":
        request_json["email"]=session["email"]
        request_json["password"]=request.form.get("password")
        request_json["new_email"]=request.form.get("new_email")
        
        error, respuesta, codigo = utils.llamar("POST", "/emails-admin", request_json)
        if error:
            return utils.manejar_error(respuesta, codigo, url_for('backoffice_bp.new_admin'))

        flash(f"Nuevo email admin {request_json["new_email"]} registrado!")
        return redirect(url_for('backoffice_bp.new_admin'))
    else:
        return render_template('backoff/new_admin.html')

@backoffice_bp.route("/backoffice/agregar_pelicula", methods=["GET", "POST"])
def agregar_pelicula():
    acceso = utils.verificar_sesion("admin")
    if acceso:
        return acceso
    
    peli_a_agregar={}
    if request.method == "POST":
        peli_a_agregar["titulo"]=request.form.get("titulo")#form tipo post
        peli_a_agregar["anio"]=request.form.get("anio")
        peli_a_agregar["disponible_desde"]=request.form.get("disponible_desde")
        peli_a_agregar["disponible_hasta"]=f"{request.form.get("disponible_hasta")} 23:59:59"

        error, respuesta, codigo = utils.llamar("POST", f"/peliculas",datos=peli_a_agregar)
        if error:
            return utils.manejar_error(respuesta, codigo, url_for('backoffice_bp.agregar_pelicula'))
        flash(f"Pelicula {peli_a_agregar["titulo"]} ({peli_a_agregar["anio"]}) fue agregada, EXITO!")
        return render_template('backoff/agregar_pelicula.html')

    
    descripcion_pelicula=request.args.get("descripcion_pelicula", None)#form tipo get
    if descripcion_pelicula:
        error, respuesta, codigo = utils.llamar("GET", "/buscar_pelicula",datos={"descripcion":descripcion_pelicula})
        if error:
            return utils.manejar_error(respuesta, codigo, url_for('backoffice_bp.agregar_pelicula'))
        return render_template('backoff/agregar_pelicula.html', pelicula=respuesta )    
    else:
        return render_template('backoff/agregar_pelicula.html')


@backoffice_bp.route("/backoffice/disponibilidad_pelicula", methods=["GET", "POST"])
def disponibilidad_pelicula():
    acceso = utils.verificar_sesion("admin")
    if acceso:
        return acceso
    
    if request.method == "POST":
        peli_cambios={}
        peli_cambios["id_pelicula"]=request.form.get("id_pelicula")#form tipo post
        peli_cambios["disponible_desde"]=request.form.get("disponible_desde")
        peli_cambios["disponible_hasta"]=f"{request.form.get("disponible_hasta")} 23:59:59"

        error, resultado, codigo = utils.llamar("PUT", f"/peliculas/{peli_cambios["id_pelicula"]}", datos=peli_cambios)
        if error:
            return utils.manejar_error(resultado, codigo, url_for('backoffice_bp.disponibilidad_pelicula'))
        
        flash("Cambio de disponibilidad EXITO!")
        return redirect(url_for('backoffice_bp.disponibilidad_pelicula'))
    else:
        error, registro_peliculas, codigo = utils.llamar("GET", f"/peliculas")
        if error:
            return utils.manejar_error(registro_peliculas, codigo, url_for('backoffice_bp.disponibilidad_pelicula'))
        registro_peliculas.sort(key=obtener_id_peli)
        return render_template('backoff/disponibilidad_pelicula.html', peliculas=registro_peliculas)


@backoffice_bp.route("/backoffice/eliminar_pelicula", methods=["GET", "POST"])
def eliminar_pelicula():
    acceso = utils.verificar_sesion("admin")
    if acceso:
        return acceso
    
    if request.method == "POST":
        id_peli_eliminar=request.form.get("id_pelicula")#form tipo post

        error, resultado, codigo = utils.llamar("DELETE", f"/peliculas/{id_peli_eliminar}")
        if error:
            return utils.manejar_error(resultado, codigo, url_for('backoffice_bp.eliminar_pelicula'))
        
        flash("Pelicula eliminada EXITO!")
        return redirect(url_for('backoffice_bp.eliminar_pelicula'))
    else:
        error, registro_peliculas, codigo = utils.llamar("GET", f"/peliculas")
        if error:
            return utils.manejar_error(registro_peliculas, codigo, url_for('backoffice_bp.eliminar_pelicula'))
        registro_peliculas.sort(key=obtener_id_peli)
        return render_template('backoff/eliminar_pelicula.html', peliculas=registro_peliculas)