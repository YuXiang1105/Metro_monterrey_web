import networkx as nx
import math
from datetime import date, time, timedelta, datetime

#no voy a definir horas a las que cierre el metro, mejor hacerlo en la interfaz simplemente no perimitiendo introducirlas, de paso tampoco permitir introducir
#la misma estacion de origen y destino, para ahorrarnos tener que tener en cuenta estos casos en el algoritmo

vel=500 #m/min velocidad promedio del metro, según internet

#creamos grafos individuales para cada linea (nos serviran para calcular el tiempo de pasada de los trenes por cada estacion) y un grafo general de toda la red de metro
G = nx.Graph()
L1 = nx.Graph()
estacionesL1 = {
    'TALLERES': {
        'pos': (0, 0),
        'id': 1,
        'esperanormal': 1, #estas 2 variables son el tiempo que espera el tren en la estación, no la persona, en minutos, en horario normal y horario punta
        'esperapunta': 2
    },
    'SAN BERNABÉ': {
        'pos': (666, 1204),
        'id': 2,
        'esperanormal': 1,
        'esperapunta': 2
    },
    'UNIDAD MODELO': {
        'pos': (1334, 1933),
        'id': 3,
        'esperanormal': 1,
        'esperapunta': 2
    },
    'AZTLÁN': {
        'pos': (2097, 3027),
        'id': 4,
        'esperanormal': 1,
        'esperapunta': 2
    },
    'PENITENCIARÍA': {
        'pos': (2558, 4007),
        'id': 5,
        'esperanormal': 1,
        'esperapunta': 2
    },
    'ALFONSO REYES': {
        'pos': (2556, 4838),
        'id': 6,
        'esperanormal': 1,
        'esperapunta': 2
    },
    'MITRAS': {
        'pos': (2541, 5970),
        'id': 7,
        'esperanormal': 1,
        'esperapunta': 2
    },
    'SIMÓN BOLÍVAR': {
        'pos': (2465, 6724),
        'id': 8,
        'esperanormal': 1,
        'esperapunta': 2
    },
    'HOSPITAL': {
        'pos': (2358, 7477),
        'id': 9,
        'esperanormal': 1,
        'esperapunta': 2
    },
    'EDISON': {
        'pos': (3429, 8043),
        'id': 10,
        'esperanormal': 1,
        'esperapunta': 2
    },
    'CENTRAL': {
        'pos': (4333, 8051),
        'id': 11,
        'esperanormal': 1,
        'esperapunta': 2
    },
    'CUAUHTÉMOC': {
        'pos': (5089, 8148),
        'id': 12,
        'esperanormal': 1,
        'esperapunta': 2
    },
    'DEL GOLFO': {
        'pos': (6124, 8277),
        'id': 13,
        'esperanormal': 1,
        'esperapunta': 2
    },
    'FÉLIX U. GÓMEZ': {
        'pos': (7097, 8405),
        'id': 14,
        'esperanormal': 1,
        'esperapunta': 2
    },
    'PARQUE FUNDIDORA': {
        'pos': (7973, 8441),
        'id': 15,
        'esperanormal': 1,
        'esperapunta': 2
    },
    'Y GRIEGA': {
        'pos': (8844, 8499),
        'id': 16,
        'esperanormal': 1,
        'esperapunta': 2
    },
    'ELOY CAVAZOS': {
        'pos': (10376, 8871),
        'id': 17,
        'esperanormal': 1,
        'esperapunta': 2
    },
    'LERDO DE TEJEDA': {
        'pos': (11571, 8911),
        'id': 18,
        'esperanormal': 1,
        'esperapunta': 2
    },
    'EXPOSICIÓN': {
        'pos': (12254, 8951),
        'id': 19,
        'esperanormal': 1,
        'esperapunta': 2
    }
}
for estacion, info in estacionesL1.items():
   L1.add_node(estacion, pos=info['pos'], id=info['id'], esperanormal=info['esperanormal'], esperapunta=info['esperapunta'])
L1.add_edge('TALLERES', 'SAN BERNABÉ', tiempo=1390/vel) 
L1.add_edge('SAN BERNABÉ', 'UNIDAD MODELO', tiempo=1000/vel)
L1.add_edge('UNIDAD MODELO', 'AZTLÁN', tiempo=1340/vel)
L1.add_edge('AZTLÁN', 'PENITENCIARÍA', tiempo=1090/vel)
L1.add_edge('PENITENCIARÍA', 'ALFONSO REYES', tiempo=840/vel)
L1.add_edge('ALFONSO REYES', 'MITRAS', tiempo=1140/vel)
L1.add_edge('MITRAS', 'SIMÓN BOLÍVAR', tiempo=760/vel)
L1.add_edge('SIMÓN BOLÍVAR', 'HOSPITAL', tiempo=770/vel)
L1.add_edge('HOSPITAL', 'EDISON', tiempo=1220/vel)
L1.add_edge('EDISON', 'CENTRAL', tiempo=910/vel)
L1.add_edge('CENTRAL', 'CUAUHTÉMOC', tiempo=770/vel)
L1.add_edge('CUAUHTÉMOC', 'DEL GOLFO', tiempo=1050/vel)
L1.add_edge('DEL GOLFO', 'FÉLIX U. GÓMEZ', tiempo=990/vel)
L1.add_edge('FÉLIX U. GÓMEZ', 'PARQUE FUNDIDORA', tiempo=880/vel)
L1.add_edge('PARQUE FUNDIDORA', 'Y GRIEGA', tiempo=880/vel)
L1.add_edge('Y GRIEGA', 'ELOY CAVAZOS', tiempo=1590/vel)
L1.add_edge('ELOY CAVAZOS', 'LERDO DE TEJEDA', tiempo=1200/vel)
L1.add_edge('LERDO DE TEJEDA', 'EXPOSICIÓN', tiempo=690/vel)

L2 = nx.Graph()
estacionesL2 = {
    'SENDERO': {
        'pos': (7590, -986),
        'id': 1,
        'esperanormal': 1,
        'esperapunta': 2
    },
    'SANTIAGO TAPIA': {
        'pos': (7301, 57),
        'id': 2,
        'esperanormal': 1,
        'esperapunta': 2
    },
    'SAN NICOLÁS': {
        'pos': (7054, 797),
        'id': 3,
        'esperanormal': 1,
        'esperapunta': 2
    },
    'ANÁHUAC': {
        'pos': (6579, 2212),
        'id': 4,
        'esperanormal': 1,
        'esperapunta': 2
    },
    'UNIVERSIDAD': {
        'pos': (6003, 3920),
        'id': 5,
        'esperanormal': 1,
        'esperapunta': 2
    },
    'NIÑOS HÉROES': {
        'pos': (5734, 4731),
        'id': 6,
        'esperanormal': 1,
        'esperapunta': 2
    },
    'REGINA': {
        'pos': (5399, 5720),
        'id': 7,
        'esperanormal': 1,
        'esperapunta': 2
    },
    'GRAL. ANAYA': {
        'pos': (5103, 6984),
        'id': 8,
        'esperanormal': 1,
        'esperapunta': 2
    },
    'CUAUHTÉMOC': {
        'pos': (5089, 8148),
        'id': 9,
        'esperanormal': 1,
        'esperapunta': 2
    },
    'ALAMEDA': {
        'pos': (4949, 9157),
        'id': 10,
        'esperanormal': 1,
        'esperapunta': 2
    },
    'FUNDADORES': {
        'pos': (4884, 9680),
        'id': 11,
        'esperanormal': 1,
        'esperapunta': 2
    },
    'PADRE MIER': {
        'pos': (5203, 10090),
        'id': 12,
        'esperanormal': 1,
        'esperapunta': 2
    },
    'GRAL. I. ZARAGOZA': {
        'pos': (5733, 10187),
        'id': 13,
        'esperanormal': 1,
        'esperapunta': 2
    }
}
for estacion, info in estacionesL2.items():
   L2.add_node(estacion, pos=info['pos'], id=info['id'], esperanormal=info['esperanormal'], esperapunta=info['esperapunta'])
L2.add_edge('SENDERO', 'SANTIAGO TAPIA', tiempo=1210/vel)
L2.add_edge('SANTIAGO TAPIA', 'SAN NICOLÁS', tiempo=870/vel)
L2.add_edge('SAN NICOLÁS', 'ANÁHUAC', tiempo=1660/vel)
L2.add_edge('ANÁHUAC', 'UNIVERSIDAD', tiempo=2010/vel)
L2.add_edge('UNIVERSIDAD', 'NIÑOS HÉROES', tiempo=950/vel)
L2.add_edge('NIÑOS HÉROES', 'REGINA', tiempo=1160/vel)
L2.add_edge('REGINA', 'GRAL. ANAYA', tiempo=1450/vel)
L2.add_edge('GRAL. ANAYA', 'CUAUHTÉMOC', tiempo=1300/vel)
L2.add_edge('CUAUHTÉMOC', 'ALAMEDA', tiempo=1130/vel)
L2.add_edge('ALAMEDA', 'FUNDADORES', tiempo=590/vel)
L2.add_edge('FUNDADORES', 'PADRE MIER', tiempo=580/vel)
L2.add_edge('PADRE MIER', 'GRAL. I. ZARAGOZA', tiempo=580/vel)

L3 = nx.Graph()
estacionesL3 = {
    'GRAL. I. ZARAGOZA': {
        'pos': (5733, 10187),
        'id': 1,
        'esperanormal': 1,
        'esperapunta': 2
    },
    'SANTA LUCÍA': {
        'pos': (6918, 9787),
        'id': 2,
        'esperanormal': 1,
        'esperapunta': 2
    },
    'COL. OBRERA': {
        'pos': (7017, 9029),
        'id': 3,
        'esperanormal': 1,
        'esperapunta': 2
    },
    'FÉLIX U. GÓMEZ': {
        'pos': (7097, 8405),
        'id': 4,
        'esperanormal': 1,
        'esperapunta': 2
    },
    'METALÚRGICOS': {
        'pos': (7192, 7744),
        'id': 5,
        'esperanormal': 1,
        'esperapunta': 2
    },
    'COL. MODERNA': {
        'pos': (7526, 6599),
        'id': 6,
        'esperanormal': 1,
        'esperapunta': 2
    },
    'RUIZ CORTINES': {
        'pos': (7951, 6275),
        'id': 7,
        'esperanormal': 1,
        'esperapunta': 2
    },
    'LOS ÁNGELES': {
        'pos': (8513, 5848),
        'id': 8,
        'esperanormal': 1,
        'esperapunta': 2
    },
    'HOSPITAL METROPOLITANO': {
        'pos': (9501, 5106),
        'id': 9,
        'esperanormal': 1,
        'esperapunta': 2
    }
}
for estacion, info in estacionesL3.items():
   L3.add_node(estacion, pos=info['pos'], id=info['id'], esperanormal=info['esperanormal'], esperapunta=info['esperapunta'])
L3.add_edge('GRAL. I. ZARAGOZA', 'SANTA LUCÍA', tiempo=1400/vel)
L3.add_edge('SANTA LUCÍA', 'COL. OBRERA', tiempo=850/vel)
L3.add_edge('COL. OBRERA', 'FÉLIX U. GÓMEZ', tiempo=700/vel)
L3.add_edge('FÉLIX U. GÓMEZ', 'METALÚRGICOS', tiempo=750/vel)
L3.add_edge('METALÚRGICOS', 'COL. MODERNA', tiempo=1330/vel)
L3.add_edge('COL. MODERNA', 'RUIZ CORTINES', tiempo=600/vel)
L3.add_edge('RUIZ CORTINES', 'LOS ÁNGELES', tiempo=790/vel)
L3.add_edge('LOS ÁNGELES', 'HOSPITAL METROPOLITANO', tiempo=1380/vel)

#añadir nodos al grafo
#tomamos coordenadas en metros de cada estacion con talleres como el origen
estaciones = {
    # Línea 1
    'TALLERES': {
        'pos': (0, 0),
        'esperanormal': 1, 
        'esperapunta': 2
    },
    'SAN BERNABÉ': {
        'pos': (666, 1204),
        'esperanormal': 1,
        'esperapunta': 2
    },
    'UNIDAD MODELO': {
        'pos': (1334, 1933),
        'esperanormal': 1,
        'esperapunta': 2
    },
    'AZTLÁN': {
        'pos': (2097, 3027),
        'esperanormal': 1,
        'esperapunta': 2
    },
    'PENITENCIARÍA': {
        'pos': (2558, 4007),
        'esperanormal': 1,
        'esperapunta': 2
    },
    'ALFONSO REYES': {
        'pos': (2556, 4838),
        'esperanormal': 1,
        'esperapunta': 2
    },
    'MITRAS': {
        'pos': (2541, 5970),
        'esperanormal': 1,
        'esperapunta': 2
    },
    'SIMÓN BOLÍVAR': {
        'pos': (2465, 6724),
        'esperanormal': 1,
        'esperapunta': 2
    },
    'HOSPITAL': {
        'pos': (2358, 7477),
        'esperanormal': 1,
        'esperapunta': 2
    },
    'EDISON': {
        'pos': (3429, 8043),
        'esperanormal': 1,
        'esperapunta': 2
    },
    'CENTRAL': {
        'pos': (4333, 8051),
        'esperanormal': 1,
        'esperapunta': 2
    },
    'CUAUHTÉMOC': {
        'pos': (5089, 8148),
        'esperanormal': 1,
        'esperapunta': 2
    },
    'DEL GOLFO': {
        'pos': (6124, 8277),
        'esperanormal': 1,
        'esperapunta': 2
    },
    'FÉLIX U. GÓMEZ': {
        'pos': (7097, 8405),
        'esperanormal': 1,
        'esperapunta': 2
    },
    'PARQUE FUNDIDORA': {
        'pos': (7973, 8441),
        'esperanormal': 1,
        'esperapunta': 2
    },
    'Y GRIEGA': {
        'pos': (8844, 8499),
        'esperanormal': 1,
        'esperapunta': 2
    },
    'ELOY CAVAZOS': {
        'pos': (10376, 8871),
        'esperanormal': 1,
        'esperapunta': 2
    },
    'LERDO DE TEJEDA': {
        'pos': (11571, 8911),
        'esperanormal': 1,
        'esperapunta': 2
    },
    'EXPOSICIÓN': {
        'pos': (12254, 8951),
        'esperanormal': 1,
        'esperapunta': 2
    },

    # Línea 2
    'SENDERO': {
        'pos': (7590, -986),
        'esperanormal': 1,
        'esperapunta': 2
    },
    'SANTIAGO TAPIA': {
        'pos': (7301, 57),
        'esperanormal': 1,
        'esperapunta': 2
    },
    'SAN NICOLÁS': {
        'pos': (7054, 797),
        'esperanormal': 1,
        'esperapunta': 2
    },
    'ANÁHUAC': {
        'pos': (6579, 2212),
        'esperanormal': 1,
        'esperapunta': 2
    },
    'UNIVERSIDAD': {
        'pos': (6003, 3920),
        'esperanormal': 1,
        'esperapunta': 2
    },
    'NIÑOS HÉROES': {
        'pos': (5734, 4731),
        'esperanormal': 1,
        'esperapunta': 2
    },
    'REGINA': {
        'pos': (5399, 5720),
        'esperanormal': 1,
        'esperapunta': 2
    },
    'GRAL. ANAYA': {
        'pos': (5103, 6984),
        'esperanormal': 1,
        'esperapunta': 2
    },
    'ALAMEDA': {
        'pos': (4949, 9157),
        'esperanormal': 1,
        'esperapunta': 2
    },
    'FUNDADORES': {
        'pos': (4884, 9680),
        'esperanormal': 1,
        'esperapunta': 2
    },
    'PADRE MIER': {
        'pos': (5203, 10090),
        'esperanormal': 1,
        'esperapunta': 2
    },
    'GRAL. I. ZARAGOZA': {
        'pos': (5733, 10187),
        'esperanormal': 1,
        'esperapunta': 2
    },

    # Línea 3
    'SANTA LUCÍA': {
        'pos': (6918, 9787),
        'esperanormal': 1,
        'esperapunta': 2
    },
    'COL. OBRERA': {
        'pos': (7017, 9029),
        'esperanormal': 1,
        'esperapunta': 2
    },
    'FÉLIX U. GÓMEZ': {
        'pos': (7097, 8405),
        'esperanormal': 1,
        'esperapunta': 2
    },
    'METALÚRGICOS': {
        'pos': (7192, 7744),
        'esperanormal': 1,
        'esperapunta': 2
    },
    'COL. MODERNA': {
        'pos': (7526, 6599),
        'esperanormal': 1,
        'esperapunta': 2
    },
    'RUIZ CORTINES': {
        'pos': (7951, 6275),
        'esperanormal': 1,
        'esperapunta': 2
    },
    'LOS ÁNGELES': {
        'pos': (8513, 5848),
        'esperanormal': 1,
        'esperapunta': 2
    },
    'HOSPITAL METROPOLITANO': {
        'pos': (9501, 5106),
        'esperanormal': 1,
        'esperapunta': 2
    }
}

for estacion, info in estaciones.items():
    G.add_node(
        estacion,
        pos=info['pos'],
        esperanormal=info['esperanormal'],
        esperapunta=info['esperapunta']
    )

#añadir aristas al grafo
#los tiempos de viaje se calculan en minutos, tomando como velocidad promedio según internet 30km/h = 500 m/min y la distancia real del recorrido entre estaciones
G.add_edge('TALLERES', 'SAN BERNABÉ', tiempo=1390/vel) 
G.add_edge('SAN BERNABÉ', 'UNIDAD MODELO', tiempo=1000/vel)
G.add_edge('UNIDAD MODELO', 'AZTLÁN', tiempo=1340/vel)
G.add_edge('AZTLÁN', 'PENITENCIARÍA', tiempo=1090/vel)
G.add_edge('PENITENCIARÍA', 'ALFONSO REYES', tiempo=840/vel)
G.add_edge('ALFONSO REYES', 'MITRAS', tiempo=1140/vel)
G.add_edge('MITRAS', 'SIMÓN BOLÍVAR', tiempo=760/vel)
G.add_edge('SIMÓN BOLÍVAR', 'HOSPITAL', tiempo=770/vel)
G.add_edge('HOSPITAL', 'EDISON', tiempo=1220/vel)
G.add_edge('EDISON', 'CENTRAL', tiempo=910/vel)
G.add_edge('CENTRAL', 'CUAUHTÉMOC', tiempo=770/vel)
G.add_edge('CUAUHTÉMOC', 'DEL GOLFO', tiempo=1050/vel)
G.add_edge('DEL GOLFO', 'FÉLIX U. GÓMEZ', tiempo=990/vel)
G.add_edge('FÉLIX U. GÓMEZ', 'PARQUE FUNDIDORA', tiempo=880/vel)
G.add_edge('PARQUE FUNDIDORA', 'Y GRIEGA', tiempo=880/vel)
G.add_edge('Y GRIEGA', 'ELOY CAVAZOS', tiempo=1590/vel)
G.add_edge('ELOY CAVAZOS', 'LERDO DE TEJEDA', tiempo=1200/vel)
G.add_edge('LERDO DE TEJEDA', 'EXPOSICIÓN', tiempo=690/vel)

G.add_edge('SENDERO', 'SANTIAGO TAPIA', tiempo=1210/vel)
G.add_edge('SANTIAGO TAPIA', 'SAN NICOLÁS', tiempo=870/vel)
G.add_edge('SAN NICOLÁS', 'ANÁHUAC', tiempo=1660/vel)
G.add_edge('ANÁHUAC', 'UNIVERSIDAD', tiempo=2010/vel)
G.add_edge('UNIVERSIDAD', 'NIÑOS HÉROES', tiempo=950/vel)
G.add_edge('NIÑOS HÉROES', 'REGINA', tiempo=1160/vel)
G.add_edge('REGINA', 'GRAL. ANAYA', tiempo=1450/vel)
G.add_edge('GRAL. ANAYA', 'CUAUHTÉMOC', tiempo=1300/vel)
G.add_edge('CUAUHTÉMOC', 'ALAMEDA', tiempo=1130/vel)
G.add_edge('ALAMEDA', 'FUNDADORES', tiempo=590/vel)
G.add_edge('FUNDADORES', 'PADRE MIER', tiempo=580/vel)
G.add_edge('PADRE MIER', 'GRAL. I. ZARAGOZA', tiempo=580/vel)

G.add_edge('GRAL. I. ZARAGOZA', 'SANTA LUCÍA', tiempo=1400/vel)
G.add_edge('SANTA LUCÍA', 'COL. OBRERA', tiempo=850/vel)
G.add_edge('COL. OBRERA', 'FÉLIX U. GÓMEZ', tiempo=700/vel)
G.add_edge('FÉLIX U. GÓMEZ', 'METALÚRGICOS', tiempo=750/vel)
G.add_edge('METALÚRGICOS', 'COL. MODERNA', tiempo=1330/vel)
G.add_edge('COL. MODERNA', 'RUIZ CORTINES', tiempo=600/vel)
G.add_edge('RUIZ CORTINES', 'LOS ÁNGELES', tiempo=790/vel)
G.add_edge('LOS ÁNGELES', 'HOSPITAL METROPOLITANO', tiempo=1380/vel)

#heurística
def heuristica(nodoA, nodoB, grafo):
    velocidad_promedio = 583.33 #m/min #más rápido que en la realidad para asegurarnos de que esta heurística funcione correctamente
    x1, y1 = grafo.nodes[nodoA]['pos']
    x2, y2 = grafo.nodes[nodoB]['pos']
    dist= math.hypot(x2 - x1, y2 - y1)
    tiempo= dist / velocidad_promedio
    return tiempo

#devuelve la lista de estaciones que forman la ruta más rápida entre nodoA y nodoB
def ruta(nodoA, nodoB, grafo):
    return nx.astar_path(
        grafo,
        source=nodoA,
        target=nodoB,
        heuristic=lambda a, b: heuristica(a, b, grafo),
        weight='tiempo'
    )

#devuelve el costo total de la ruta sin tomar en cuenta otros tiempos de espera, solo el tiempo de viaje entre estaciones, en minutos, usar la funcion tiempo total para 
#el tiempo real de viaje que incluye tiempos de espera y transbordos
def costo_total(nodoA, nodoB, grafo):
    return nx.astar_path_length(
        grafo,
        source=nodoA,
        target=nodoB,
        heuristic=lambda a, b: heuristica(a, b, grafo),
        weight='tiempo'
    )

#devuelve el tiempo total ya teniendo en cuenta las esperas en estaciones y transbordos
def tiempo_total(nodoA, nodoB, grafo, hora, dia):

    if dia == "Sábado" or dia == "Domingo":
        mod = 20
    else:
        mod = 5

    listaparadas = ruta(nodoA, nodoB, grafo)
    tiempoInicial = costo_total(nodoA, nodoB, grafo)
    tiempo = tiempoInicial

    # Calculamos la espera inicial del pasajero
    minuto = (hora.minute + hora.second / 60 +
              hora.microsecond / 60000000) % mod

    sigTren = tiempoSigTren(nodoA, listaparadas[1], dia, hora)
    duracionParada = grafo.nodes[nodoA][tipoEspera(hora)]

    esperaInicial = (sigTren + duracionParada - minuto) % mod

    tiempo += esperaInicial
    horaActual = sumarMinutos(hora, esperaInicial)

    for parada in listaparadas[1:-1]:

        indice = listaparadas.index(parada)

        paradaAnterior = listaparadas[indice - 1]
        paradaSiguiente = listaparadas[indice + 1]

        # El tren llega a la estación
        horaActual = sumarMinutos(
            horaActual,
            grafo[paradaAnterior][parada]['tiempo']
        )

        espera = tipoEspera(horaActual)

        if esTransbordo(paradaAnterior, parada, paradaSiguiente):

            # Tiempo de cambio de andén
            tiempo += 3
            horaActual = sumarMinutos(horaActual, 3)

            minuto = (horaActual.minute + horaActual.second / 60 +
                      horaActual.microsecond / 60000000) % mod

            # Calculamos cuándo sale el siguiente tren
            sigTren = tiempoSigTren(
                parada, paradaSiguiente, dia, horaActual
            )

            duracionParada = grafo.nodes[parada][tipoEspera(horaActual)]

            esperaTransbordo = (
                sigTren + duracionParada - minuto
            ) % mod

            tiempo += esperaTransbordo
            horaActual = sumarMinutos(horaActual, esperaTransbordo)

        else:

            # Tiempo que permanece el tren en la estación
            tiempo += grafo.nodes[parada][espera]

            horaActual = sumarMinutos(
                horaActual,
                grafo.nodes[parada][espera]
            )

    return tiempo
    
    

#devuelve el minuto de cada intervalo de 5 o 20 minutos dependiendo del dia en el que va a llegar el proximo tren a la estacion de origen
def tiempoSigTren(nodoA, nodoB, dia, hora):
    if dia == "Sábado" or dia == "Domingo":
        mod=20
    else:
        mod=5
    if nodoA in L1 and nodoB in L1:
        origen = L1.nodes[nodoA]['id']
        destino = L1.nodes[nodoB]['id']
        grafousado = L1
        if destino > origen:
            sentido = 1
        else:
            sentido = -1
    elif nodoA in L2 and nodoB in L2:
        origen = L2.nodes[nodoA]['id']
        destino = L2.nodes[nodoB]['id']
        grafousado = L2
        if destino > origen:
            sentido = 1
        else:
            sentido = -1
    elif nodoA in L3 and nodoB in L3:
        origen = L3.nodes[nodoA]['id']
        destino = L3.nodes[nodoB]['id']
        grafousado = L3
        if destino > origen:
            sentido = 1
        else:
            sentido = -1
    if hora >= time(7, 0) and hora <= time(9, 0) or hora >= time(16, 0) and hora <= time(18, 0):
        if sentido==1:
            if grafousado == L1:
                inicio = 'TALLERES'
            elif grafousado == L2:
                inicio = 'SENDERO'
            elif grafousado == L3:
                inicio = 'GRAL. I. ZARAGOZA'
        else:
            if grafousado == L1:
                inicio = 'EXPOSICIÓN'
            elif grafousado == L2:
                inicio = 'GRAL. I. ZARAGOZA'
            elif grafousado == L3:
                inicio = 'HOSPITAL METROPOLITANO'
        listaparadas = ruta(inicio, nodoA, grafousado)
        tiempo = costo_total(inicio, nodoA, grafousado)
        for parada in listaparadas:
            tiempo += grafousado.nodes[parada]['esperapunta']
        tiempo -= grafousado.nodes[nodoA]['esperapunta']
    else:
        if sentido==1:
            if grafousado == L1:
                inicio = 'TALLERES'
            elif grafousado == L2:
                inicio = 'SENDERO'
            elif grafousado == L3:
                inicio = 'GRAL. I. ZARAGOZA'
        else:
            if grafousado == L1:
                inicio = 'EXPOSICIÓN'
            elif grafousado == L2:
                inicio = 'GRAL. I. ZARAGOZA'
            elif grafousado == L3:
                inicio = 'HOSPITAL METROPOLITANO'
        listaparadas = ruta(inicio, nodoA, grafousado)
        tiempo = costo_total(inicio, nodoA, grafousado)
        for parada in listaparadas:
            tiempo += grafousado.nodes[parada]['esperanormal']
        tiempo -= grafousado.nodes[nodoA]['esperanormal']
    tiempo = tiempo % mod
    return tiempo
#suma tiempos
def sumarMinutos(hora, minutos):
    return (
        datetime.combine(date(2000, 1, 1), hora)
        + timedelta(minutes=minutos)
    ).time()
#devuelve si estamos en hora punta o no
def tipoEspera(hora):
    if time(7, 0) <= hora <= time(9, 0) or \
       time(16, 0) <= hora <= time(18, 0):
        return 'esperapunta'
    else:
        return 'esperanormal'
#comprueba si una parada es transbordo en la ruta actual
def esTransbordo(anterior, actual, siguiente):
    for linea in [L1, L2, L3]:
        if linea.has_edge(anterior, actual) and \
           linea.has_edge(actual, siguiente):
            return False

    return True