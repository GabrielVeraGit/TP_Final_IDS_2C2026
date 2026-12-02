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

        flash(f"Nuevo email admin {request_json['new_email']} registrado!")
        return redirect(url_for('backoffice_bp.new_admin'))
    else:
        return render_template('backoff/new_admin.html')

# --------------------------------------------------------PELICULAS--------------------------------------------------------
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
        peli_a_agregar["disponible_hasta"]=f"{request.form.get('disponible_hasta')} 23:59:59"

        error, respuesta, codigo = utils.llamar("POST", f"/peliculas",datos=peli_a_agregar)
        if error:
            return utils.manejar_error(respuesta, codigo, url_for('backoffice_bp.agregar_pelicula'))

        flash(f"Pelicula {peli_a_agregar['titulo']} ({peli_a_agregar['anio']}) fue agregada, EXITO!")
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
        peli_cambios["disponible_hasta"]=f"{request.form.get('disponible_hasta')} 23:59:59"

        error, resultado, codigo = utils.llamar("PUT", f"/peliculas/{peli_cambios['id_pelicula']}", datos=peli_cambios)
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

# --------------------------------------------------------SALAS--------------------------------------------------------
@backoffice_bp.route("/backoffice/agregar_sala", methods=["GET", "POST"])
def agregar_sala():
    acceso = utils.verificar_sesion("admin")
    if acceso:
        return acceso

    if request.method == "POST":
        new_sala={
            "id_sede":request.form.get("id_sede"),
            "numero":f"Sala {request.form.get('numero')}",
            "capacidad":request.form.get("capacidad")
        }
        error, respuesta, codigo = utils.llamar("POST", f"/salas", datos=new_sala)
        if error:
            return utils.manejar_error(respuesta, codigo, url_for('backoffice_bp.agregar_sala'))
        flash("Nueva sala registrada EXITO!")
        return redirect(url_for('backoffice_bp.agregar_sala'))
    else:
        info_sede = request.args.get("info_sede", None)
        
        if info_sede:
            id_sede, nombre_sede = info_sede.split("|")
            error, registros_salas, codigo = utils.llamar("GET", f"/salas",params={"id_sede":id_sede})
            if error:
                return utils.manejar_error(registros_salas, codigo, url_for('backoffice_bp.agregar_sala'))
            return render_template('backoff/agregar_sala.html', salas=registros_salas, nombre_sede=nombre_sede, id_sede=id_sede)
        else:
            error, registros_sedes, codigo = utils.llamar("GET", f"/sedes")
            if error:
                return utils.manejar_error(registros_sedes, codigo, url_for('backoffice_bp.agregar_sala'))
            return render_template('backoff/agregar_sala.html', sedes=registros_sedes)


@backoffice_bp.route("/backoffice/cambiar_sala", methods=["GET", "POST"])
def cambiar_sala():
    acceso = utils.verificar_sesion("admin")
    if acceso:
        return acceso

    if request.method == "POST":
        cambio_sala={
                    "id_sede":request.form.get("id_sede"),
                    "numero":f"Sala {request.form.get('numero')}",
                    "capacidad":request.form.get("capacidad"),
                    "id_sala":request.form.get("id_sala")
                }
        error, respuesta, codigo = utils.llamar("PUT", f"/salas/{cambio_sala['id_sala']}", datos=cambio_sala)
        if error:
            return utils.manejar_error(respuesta, codigo, url_for('backoffice_bp.cambiar_sala'))
        flash("Cambio de sala registrada EXITO!")
        return redirect(url_for('backoffice_bp.cambiar_sala'))
    else:
        

        error, registros_sedes, codigo = utils.llamar("GET", f"/sedes")
        if error:
            return utils.manejar_error(registros_sedes, codigo, url_for('backoffice_bp.cambiar_sala'))

        info_sede = request.args.get("info_sede", None)
        if info_sede:
            id_sede, nombre_sede = info_sede.split("|")
            error, registros_salas, codigo = utils.llamar("GET", f"/salas",params={"id_sede":id_sede})
            if error:
                return utils.manejar_error(registros_salas, codigo, url_for('backoffice_bp.cambiar_sala'))
            return render_template('backoff/cambiar_sala.html', salas=registros_salas, nombre_sede=nombre_sede, sedes_ids=registros_sedes)
        
        else:
            return render_template('backoff/cambiar_sala.html', sedes=registros_sedes)


@backoffice_bp.route("/backoffice/eliminar_sala", methods=["GET", "POST"])
def eliminar_sala():
    acceso = utils.verificar_sesion("admin")
    if acceso:
        return acceso

    if request.method == "POST":
        sala_eliminada={
                    "id_sala":request.form.get("id_sala")
                }
        error, respuesta, codigo = utils.llamar("DELETE", f"/salas/{sala_eliminada['id_sala']}")
        if error:
            return utils.manejar_error(respuesta, codigo, url_for('backoffice_bp.eliminar_sala'))
        flash("Eliminacion de sala EXITO!")
        return redirect(url_for('backoffice_bp.eliminar_sala'))
    else:
        
        info_sede = request.args.get("info_sede", None)
        if info_sede:
            id_sede, nombre_sede = info_sede.split("|")
            error, registros_salas, codigo = utils.llamar("GET", f"/salas",params={"id_sede":id_sede})
            if error:
                return utils.manejar_error(registros_salas, codigo, url_for('backoffice_bp.eliminar_sala'))
            return render_template('backoff/eliminar_sala.html', salas=registros_salas, nombre_sede=nombre_sede)
        
        else:
            error, registros_sedes, codigo = utils.llamar("GET", f"/sedes")
            if error:
                return utils.manejar_error(registros_sedes, codigo, url_for('backoffice_bp.eliminar_sala'))
            return render_template('backoff/eliminar_sala.html', sedes=registros_sedes)

# --------------------------------------------------------SEDES--------------------------------------------------------
@backoffice_bp.route("/backoffice/agregar_sede", methods=["GET", "POST"])
def agregar_sede():
    acceso = utils.verificar_sesion("admin")
    if acceso:
        return acceso

    if request.method == "POST":
        new_sede={
                    "nombre":request.form.get("nombre"),
                    "direccion":request.form.get("direccion")
                }
        error, respuesta, codigo = utils.llamar("POST", f"/sedes", datos=new_sede)
        if error:
            return utils.manejar_error(respuesta, codigo, url_for('backoffice_bp.agregar_sede'))
        flash("Nueva sede agregada EXITO!")
        return redirect(url_for('backoffice_bp.agregar_sede'))    
    else:
        error, registros_sedes, codigo = utils.llamar("GET", f"/sedes")
        if error:
            return utils.manejar_error(registros_sedes, codigo, url_for('backoffice_bp.agregar_sede'))
        return render_template('backoff/agregar_sede.html', sedes=registros_sedes)

@backoffice_bp.route("/backoffice/cambiar_sede", methods=["GET", "POST"])
def cambiar_sede():
    acceso = utils.verificar_sesion("admin")
    if acceso:
        return acceso

    if request.method == "POST":
        cambio_sede={
                "id_sede":request.form.get("id_sede"),
                "nombre":request.form.get("nombre"),
                "direccion":request.form.get("direccion")
                }
        error, respuesta, codigo = utils.llamar("PUT", f"/sedes/{cambio_sede['id_sede']}", datos=cambio_sede)
        if error:
            return utils.manejar_error(respuesta, codigo, url_for('backoffice_bp.cambiar_sede'))
        flash("Cambio de sede registrada EXITO!")
        return redirect(url_for('backoffice_bp.cambiar_sede'))    
    else:
        error, registros_sedes, codigo = utils.llamar("GET", f"/sedes")
        if error:
            return utils.manejar_error(registros_sedes, codigo, url_for('backoffice_bp.cambiar_sede'))
        return render_template('backoff/cambiar_sede.html', sedes=registros_sedes)

@backoffice_bp.route("/backoffice/eliminar_sede", methods=["GET", "POST"])
def eliminar_sede():
    acceso = utils.verificar_sesion("admin")
    if acceso:
        return acceso

    if request.method == "POST":
        id_sede_eliminar=request.form.get("id_sede")
        error, respuesta, codigo = utils.llamar("DELETE", f"/sedes/{id_sede_eliminar}")
        if error:
            return utils.manejar_error(respuesta, codigo, url_for('backoffice_bp.eliminar_sede'))
        flash("Eliminacion de sede EXITO!")
        return redirect(url_for('backoffice_bp.eliminar_sede'))    
    else:
        error, registros_sedes, codigo = utils.llamar("GET", f"/sedes")
        if error:
            return utils.manejar_error(registros_sedes, codigo, url_for('backoffice_bp.eliminar_sede'))
        return render_template('backoff/eliminar_sede.html', sedes=registros_sedes)

# --------------------------------------------------------FUNCIONES--------------------------------------------------------

@backoffice_bp.route("/backoffice/agregar_funcion", methods=["GET", "POST"])
def agregar_funcion():
    acceso = utils.verificar_sesion("admin")
    if acceso:
        return acceso


    if request.method == "POST":
        new_funcion={
            "id_sala":request.form.get("id_sala"),
            "id_pelicula":request.form.get("id_pelicula"),
            "fecha_hora":f"{request.form.get('disponible_fecha')} {request.form.get('disponible_hora')}:00",
            "precio_entrada":request.form.get("precio_entrada")
        }
        error, resultado, codigo = utils.llamar("POST", "/funciones", datos=new_funcion)
        if error:
            return utils.manejar_error(resultado, codigo, url_for('backoffice_bp.agregar_funcion'))

        flash("Se agrego nueva funcion EXITO!")
        return redirect(url_for('backoffice_bp.agregar_funcion'))
        
    else:
        resultados = []
        for endpoint in ("/sedes", "/salas", "/peliculas"):
            error, registros, codigo = utils.llamar("GET", endpoint)
            if error:
                return utils.manejar_error(registros, codigo, url_for('backoffice_bp.agregar_funcion'))
            resultados.append(registros)

        registros_sedes, registros_salas, registros_peliculas = resultados

        return render_template('backoff/agregar_funcion.html', sedes=registros_sedes, salas=registros_salas, peliculas=registros_peliculas)

@backoffice_bp.route("/backoffice/cambiar_funcion", methods=["GET", "POST"])
def cambiar_funcion():
    acceso = utils.verificar_sesion("admin")
    if acceso:
        return acceso

    if request.method == "POST":
        cambios_funcion={
            "id_funcion":request.form.get("id_funcion"),
            "precio_entrada":request.form.get("precio_entrada")
        }

        if request.form.get("todo") == 'True':
            cambios_funcion["id_sala"] =request.form.get("id_sala")
            cambios_funcion["id_pelicula"] =request.form.get("id_pelicula")
            cambios_funcion["fecha_hora"] =f"{request.form.get('disponible_fecha')} {request.form.get('disponible_hora')}:00"

        print(cambios_funcion)
        error, resultado, codigo = utils.llamar("PUT", f"/funciones/{cambios_funcion['id_funcion']}", datos=cambios_funcion)
        if error:
            return utils.manejar_error(resultado, codigo, url_for('backoffice_bp.cambiar_funcion'))
        
        flash("Cambio de funcion registrada EXITO!")
        return redirect(url_for('backoffice_bp.cambiar_funcion'))
    else:
        info_sede = request.args.get("info_sede", None)
        id_funcion = request.args.get("id_funcion", None)

        if info_sede:
            id_sede, nombre_sede = info_sede.split("|")

            resultados=[]
            for enpoint in ("/funciones", "/salas"):

                error, registros, codigo = utils.llamar("GET", enpoint, params={"id_sede":id_sede})
                if error:
                    return utils.manejar_error(registros, codigo, url_for('backoffice_bp.cambiar_funcion'))
                resultados.append(registros)
            registros_funciones, registros_salas = resultados

            if id_funcion:
                error, registros_reservas, codigo = utils.llamar("GET", "/reservas", params={"id_funcion":id_funcion})
                if error:
                    return utils.manejar_error(registros, codigo, url_for('backoffice_bp.cambiar_funcion'))
                
                if len(registros_reservas["registros"]) != 0:#solo se cambia el precio
                    
                    return render_template('backoff/cambiar_funcion.html', funciones=registros_funciones, nombre_sede=nombre_sede, id_sede=id_sede, id_funcion=id_funcion, todo=False)
                else:
                    return render_template('backoff/cambiar_funcion.html', funciones=registros_funciones, salas=registros_salas, nombre_sede=nombre_sede, id_sede=id_sede, id_funcion=id_funcion, todo=True)
            else:
                return render_template('backoff/cambiar_funcion.html', funciones=registros_funciones, nombre_sede=nombre_sede, id_sede=id_sede, id_funcion=None)

        else:
            error, registros_sedes, codigo = utils.llamar("GET", f"/sedes")
            if error:
                return utils.manejar_error(registros_sedes, codigo, url_for('backoffice_bp.cambiar_funcion'))
            return render_template('backoff/cambiar_funcion.html', sedes=registros_sedes)

@backoffice_bp.route("/backoffice/eliminar_funcion", methods=["GET", "POST"])
def eliminar_funcion():
    acceso = utils.verificar_sesion("admin")
    if acceso:
        return acceso

    if request.method == "POST":
        
        id_funcion_eliminar=request.form.get("id_funcion")


        error, resultado, codigo = utils.llamar("DELETE", f"/funciones/{id_funcion_eliminar}")
        if error:
            return utils.manejar_error(resultado, codigo, url_for('backoffice_bp.eliminar_funcion'))
        
        flash("Funcion eliminada EXITO!")
        return redirect(url_for('backoffice_bp.eliminar_funcion'))
    else:
        info_sede = request.args.get("info_sede", None)
        
        if info_sede:
            id_sede, nombre_sede = info_sede.split("|")

            error, registros_func, codigo = utils.llamar("GET", "/funciones", params={"id_sede":id_sede})
            if error:
                return utils.manejar_error(registros_func, codigo, url_for('backoffice_bp.eliminar_funcion'))
            
            return render_template('backoff/eliminar_funcion.html', funciones=registros_func, nombre_sede=nombre_sede, id_sede=id_sede)
        else:
            error, registros_sedes, codigo = utils.llamar("GET", f"/sedes")
            if error:
                return utils.manejar_error(registros_sedes, codigo, url_for('backoffice_bp.eliminar_funcion'))
            return render_template('backoff/eliminar_funcion.html', sedes=registros_sedes)

        
@backoffice_bp.route("/backoffice/estadisticas", methods=["GET"])
def estadisticas():
    acceso = utils.verificar_sesion("admin")
    if acceso:
        return acceso

    endpoints = [
        ("Ocupación general", "/admin/estadisticas/ocupacion"),
        ("Ventas por género", "/admin/estadisticas/ventas-genero"),
        ("Ocupación por película", "/admin/estadisticas/ocupacion-peliculas"),
        ("Ventas por horario", "/admin/estadisticas/ventas-horario"),
        ("Cancelaciones", "/admin/estadisticas/cancelaciones")
    ]

    secciones = []

    for titulo, endpoint in endpoints:
        error, respuesta, codigo = utils.llamar("GET", endpoint)

        if error:
            secciones.append({
                "titulo": titulo,
                "registros": [],
                "error": respuesta
            })
        else:
            secciones.append({
                "titulo": titulo,
                "registros": respuesta.get("registros", []),
                "error": None
            })

    return render_template(
        "backoff/estadisticas.html",
        secciones=secciones
    )
