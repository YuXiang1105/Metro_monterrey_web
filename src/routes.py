from flask import render_template
from .utils.estaciones import ESTACIONES
from .forms import buscarRutaOptima
from flask import Blueprint, render_template
#Los usa el tiempo
from .utils.algoritmo import G, ruta, tiempo_total
main = Blueprint("main", __name__)


@main.route("/", methods=["GET", "POST"])
def main_route():
    #importamos el form de su respectivo archivo, se pasa al render template y después, tras obtener los datos, hacemos el algoritmo
    form =  buscarRutaOptima()
    #Para que no se imprima en el frontend ni son existe
    camino = None
    tiempo = None
    #Se pone a none ya que el front puede diferenciar entre None o un valor, si hay valor, la salid y destino anteriores salen
    #en la seleccion al pulsar el boton
    salida = None
    destino = None
    if form.validate_on_submit():
        #recibimos una solucitud form(en html) y ponemos las estaciones en mayuscula
        salida = form.salida.data.upper()
        destino = form.destino.data.upper()
        hora = form.hora.data
        dia = form.dia.data
        # Ejecutamos el algoritmo
        camino = ruta(salida, destino, G)
        tiempo = tiempo_total(salida, destino, G, hora, dia)

    return render_template('index.html', estaciones = ESTACIONES, form = form,camino=camino, tiempo=tiempo, salida = salida, destino = destino)