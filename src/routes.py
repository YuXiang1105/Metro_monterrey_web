from flask import render_template
from .utils.estaciones import ESTACIONES
from .forms import buscarRutaOptima
from flask import Blueprint, render_template
#Los usa el tiempo
from .utils.algoritmo import G, ruta, tiempo_total
main = Blueprint("main", __name__)
import unicodedata #libreria para solucionar las tildes

def formateado(texto):
    #sin tildes y todo uppercase
    texto = unicodedata.normalize('NFD', texto.strip().upper())
    return ''.join(c for c in texto if unicodedata.category(c) != 'Mn')

def nombre_oficial(texto):
    #compara el nombre para que no importen las tildes
    if not texto:
        return texto
    for estacion in G:
        if formateado(estacion) == formateado(texto):
            return estacion
    return texto

@main.route("/", methods=["GET", "POST"])
def main_route():
    #importamos el form de su respectivo archivo, se pasa al render template y después, tras obtener los datos, hacemos el algoritmo
    form =  buscarRutaOptima()
    #Para que no se imprima en el frontend ni son existe
    camino = None
    tiempo = None

    form.salida.data = nombre_oficial(form.salida.data)
    form.destino.data = nombre_oficial(form.destino.data)

    if form.validate_on_submit():
        salida = form.salida.data
        destino = form.destino.data
        hora = form.hora.data
        dia = form.dia.data
        # Ejecutamos el algoritmo
        camino = ruta(salida, destino, G)
        tiempo = tiempo_total(salida, destino, G, hora, dia)

    return render_template('index.html', estaciones = ESTACIONES, form = form,camino=camino, tiempo=tiempo)