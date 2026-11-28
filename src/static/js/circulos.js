const estaciones = [
  // Línea 1
  { nombre: 'TALLERES', x: 0.2965, y: 0.3097 },
  { nombre: 'SAN BERNABÉ', x: 0.326, y: 0.347 },
  { nombre: 'UNIDAD MODELO', x: 0.3555, y: 0.381 },
  { nombre: 'AZTLÁN', x: 0.38, y: 0.418 },
  { nombre: 'PENITENCIARÍA', x: 0.432, y: 0.468 },
  { nombre: 'ALFONSO REYES', x: 0.432, y: 0.516 },
  { nombre: 'MITRAS', x: 0.432, y: 0.565 },
  { nombre: 'SIMÓN BOLÍVAR', x: 0.432, y: 0.626 },
  { nombre: 'HOSPITAL', x: 0.432, y: 0.69 },
  { nombre: 'EDISON', x: 0.467, y: 0.69 },
  { nombre: 'CENTRAL', x: 0.502, y: 0.69 },
  { nombre: 'CUAUHTÉMOC', x: 0.5385, y: 0.698 },
  { nombre: 'DEL GOLFO', x: 0.5845, y: 0.72 },
  { nombre: 'FÉLIX U. GÓMEZ', x: 0.632, y: 0.7325 },
  { nombre: 'PARQUE FUNDIDORA', x: 0.679, y: 0.764 },
  { nombre: 'Y GRIEGA', x: 0.722, y: 0.7866 },
  { nombre: 'ELOY CAVAZOS', x: 0.769, y: 0.797 },
  { nombre: 'LERDO DE TEJEDA', x: 0.8105, y: 0.803 },
  { nombre: 'EXPOSICIÓN', x: 0.8475, y: 0.804 },

  // Línea 2
  { nombre: 'SENDERO', x: 0.6285, y: 0.197 },
  { nombre: 'SANTIAGO TAPIA', x: 0.628, y: 0.248 },
  { nombre: 'SAN NICOLÁS', x: 0.6145, y: 0.306 },
  { nombre: 'ANÁHUAC', x: 0.5975, y: 0.3845 },
  { nombre: 'UNIVERSIDAD', x: 0.5815, y: 0.442 },
  { nombre: 'NIÑOS HÉROES', x: 0.5675, y: 0.506 },
  { nombre: 'REGINA', x: 0.555, y: 0.567 },
  { nombre: 'GRAL. ANAYA', x: 0.5465, y: 0.628 },
  { nombre: 'ALAMEDA', x: 0.537, y: 0.762 },
  { nombre: 'FUNDADORES', x: 0.53, y: 0.819 },
  { nombre: 'PADRE MIER', x: 0.544, y: 0.861 },
  { nombre: 'GRAL. I. ZARAGOZA', x: 0.575, y: 0.863 },

  // Línea 3
  { nombre: 'SANTA LUCÍA', x: 0.607, y: 0.837 },
  { nombre: 'COL. OBRERA', x: 0.6185, y: 0.788 },
  { nombre: 'METALÚRGICOS', x: 0.639, y: 0.674 },
  { nombre: 'COL. MODERNA', x: 0.649, y: 0.621 },
  { nombre: 'RUIZ CORTINES', x: 0.6835, y: 0.579 },
  { nombre: 'LOS ÁNGELES', x: 0.7115, y: 0.545 },
  { nombre: 'HOSPITAL METROPOLITANO', x: 0.739, y: 0.51 },
];

//Codigo en el que se basa esta funcion: https://konvajs.org/docs/shapes/Circle.html
//Dibujamos estaciones invisibles para hacer mini animaciones
window.addMapCircle = function (stage, layer) {
  estaciones.forEach((estacion) => {
    layer.add(new Konva.Circle({
      x: stage.width() * estacion.x,
      y: stage.height() * estacion.y,
      radius: 20,
      fill: 'red',
      stroke: 'black',
      strokeWidth: 4,
      listening: false,
    }));
  });

  //Dibujamos el comaino
  //Codigo basado en el de arriba y en: https://konvajs.org/docs/animations/Moving.html
  window.animarTren = function (stage, layer, camino) {
    if (camino.length < 2) return;

    //dibujamos el circulo
    const tren = new Konva.Circle({
      x: 0,
      y: 0,
      radius: 12,
      fill: 'blue',
      stroke: 'black',
      strokeWidth: 2,
    });
    layer.add(tren);
    let j = 0;
    let primer_EStacion = null;

    //Buscamos siguiente estacion
    for (let i = 0; i < estaciones.length; i++) {
      if (estaciones[i].nombre === camino[j]) {
        primer_EStacion = estaciones[i];
        break;
      }
    }
    //Para si no encuentra
    if (primer_EStacion === null) return;

    tren.position({
      x: stage.width() * primer_EStacion.x,
      y: stage.height() * primer_EStacion.y,
    });
    //Mueve a sig estacion, al inicio espera 1 s
    function siguienteEstacion() {
      j++;
      if (j >= camino.length) {
        setTimeout(() => {
          j = 0;
          tren.position({
            x: stage.width() * primer_EStacion.x,
            y: stage.height() * primer_EStacion.y,
          });
          layer.batchDraw();
          setTimeout(siguienteEstacion, 1000);
        }, 1000);
        return;
      }
      let estacion = null;

      // Buscar sig estacion
      for (let i = 0; i < estaciones.length; i++) {
        if (estaciones[i].nombre === camino[j]) {
          estacion = estaciones[i];
          break;
        }
      }

      tren.to({
        x: stage.width() * estacion.x,
        y: stage.height() * estacion.y,
        duration: 1,
        onFinish: siguienteEstacion,
      });
    }

    setTimeout(siguienteEstacion, 1000); //1seg de espera entre animaciones
    layer.batchDraw();
  };
  layer.batchDraw();
};
