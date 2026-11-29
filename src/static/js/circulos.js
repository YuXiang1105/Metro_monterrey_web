const estaciones = [
  // Línea 1
  { nombre: 'TALLERES', x: 0.2965, y: 0.3097 },
  { nombre: 'SAN BERNABÉ', x: 0.326, y: 0.349 },
  { nombre: 'UNIDAD MODELO', x: 0.355, y: 0.381 },
  { nombre: 'AZTLÁN', x: 0.381, y: 0.417 },
  { nombre: 'PENITENCIARÍA', x: 0.432, y: 0.468 },
  { nombre: 'ALFONSO REYES', x: 0.432, y: 0.516 },
  { nombre: 'MITRAS', x: 0.432, y: 0.567 },
  { nombre: 'SIMÓN BOLÍVAR', x: 0.432, y: 0.626 },
  { nombre: 'HOSPITAL', x: 0.432, y: 0.686 },
  { nombre: 'EDISON', x: 0.466, y: 0.69 },
  { nombre: 'CENTRAL', x: 0.502, y: 0.691 },
  { nombre: 'CUAUHTÉMOC', x: 0.5385, y: 0.699 },
  { nombre: 'DEL GOLFO', x: 0.5845, y: 0.72 },
  { nombre: 'FÉLIX U. GÓMEZ', x: 0.632, y: 0.7325 },
  { nombre: 'PARQUE FUNDIDORA', x: 0.679, y: 0.764 },
  { nombre: 'Y GRIEGA', x: 0.7225, y: 0.7885 },
  { nombre: 'ELOY CAVAZOS', x: 0.769, y: 0.797 },
  { nombre: 'LERDO DE TEJEDA', x: 0.8105, y: 0.803 },
  { nombre: 'EXPOSICIÓN', x: 0.849, y: 0.804 },

  // Línea 2
  { nombre: 'SENDERO', x: 0.63, y: 0.197 },
  { nombre: 'SANTIAGO TAPIA', x: 0.6265, y: 0.248 },
  { nombre: 'SAN NICOLÁS', x: 0.614 , y: 0.306 },
  { nombre: 'ANÁHUAC', x: 0.5975, y: 0.3845 },
  { nombre: 'UNIVERSIDAD', x: 0.5815, y: 0.442 },
  { nombre: 'NIÑOS HÉROES', x: 0.5675, y: 0.509 },
  { nombre: 'REGINA', x: 0.556, y: 0.569 },
  { nombre: 'GRAL. ANAYA', x: 0.5465, y: 0.63 },
  { nombre: 'ALAMEDA', x: 0.537, y: 0.762 },
  { nombre: 'FUNDADORES', x: 0.53, y: 0.819 },
  { nombre: 'PADRE MIER', x: 0.544, y: 0.861 },
  { nombre: 'GRAL. I. ZARAGOZA', x: 0.575, y: 0.863 },

  // Línea 3
  { nombre: 'SANTA LUCÍA', x: 0.607, y: 0.837 },
  { nombre: 'COL. OBRERA', x: 0.6185, y: 0.79 },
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
      name: estacion.nombre,
      x: stage.width() * estacion.x,
      y: stage.height() * estacion.y,
      radius: stage.width()/85, //para que sea consistente entre monitores
      fill: '',
      stroke: 'transparent',
      strokeWidth: stage.width()/320, //para que sea consistente entre monitores
      listening: false,
    }));
  });



//Codigo ligeramente adaptado y sacado de: https://konvajs.org/docs/tweens/Complex_Tweening.html
let circle = null;

let scaleUpTween;
let scaleDownTween;
let gradientAnimation;
let gradientTimer;

//Estaciones q pinto
let circuloSalida = null;
let circuloDestino = null;
let circulosCamino = [];

    // sin tildes y todo uppercase (igual que formateado() en routes.py)
const sinTildes = (texto) =>
    texto.normalize('NFD').replace(/[\u0300-\u036f]/g, '').trim().toUpperCase();

const buscarCirculo = (nombre) =>
    nombre ? (layer.findOne(node => node.name() && sinTildes(node.name()) === sinTildes(nombre)) || null) : null;

//Los circulos empiexan transparentes y los vamos coloreando
const pintarSeleccion = () => {
    layer.find('Circle').forEach(c => c.stroke('transparent'));

    circulosCamino.forEach(c => c.stroke('#7C3AED'));
    if (circuloSalida) circuloSalida.stroke('#013A73');
    if (circuloDestino) circuloDestino.stroke('#7A1F3D');

    layer.batchDraw();
};

const stopAnimation = () => {
    scaleUpTween?.destroy();
    scaleDownTween?.destroy();
    gradientAnimation?.stop();
    clearTimeout(gradientTimer);
    scaleUpTween = undefined;
    scaleDownTween = undefined;
    gradientAnimation = undefined;
    gradientTimer = undefined;

    if (circle) {
        circle.scaleX(1);
        circle.scaleY(1);
        circle.fillLinearGradientColorStops([]);
        circle.fill(''); //he quitado el color, se bugueaba
    }
};

window.animarEstacion = (nuevoCirculo) => {
    stopAnimation();

    circle = nuevoCirculo;

    if (!circle) return;

    // using regular Konva tween
    scaleUpTween = new Konva.Tween({
        node: circle,
        duration: 1,
        scaleX: 1.5,
        scaleY: 1.5,
        easing: Konva.Easings.EaseInOut,
        onFinish: () => {
            scaleUpTween.destroy();
            scaleUpTween = undefined;
            // scale back with another tween
            scaleDownTween = new Konva.Tween({
                node: circle,
                duration: 1,
                scaleX: 1,
                scaleY: 1,
                easing: Konva.Easings.BounceEaseOut,
                onFinish: () => {
                    scaleDownTween.destroy();
                    scaleDownTween = undefined;
                },
            });
            scaleDownTween.play();
        },
    });
    scaleUpTween.play();

    // manually update gradient
    let ratio = 0;
    gradientAnimation = new Konva.Animation((frame) => {
        ratio += frame.timeDiff / 1000;
        if (ratio > 1) {
            ratio = 0;
        }
        circle.fillLinearGradientColorStops([
            0,
            'red',
            ratio,
            'yellow',
            1,
            'blue',
        ]);
    }, layer);
    gradientAnimation.start();

    gradientTimer = setTimeout(() => {
        gradientAnimation.stop();
        gradientAnimation = undefined;
        gradientTimer = undefined;
    }, 2000);
};

const alCambiarEstacion = (tipo) => function () {
    const circulo = buscarCirculo(this.value.trim().toUpperCase());

    if (tipo === 'salida') circuloSalida = circulo;
    else circuloDestino = circulo;

    pintarSeleccion();

    if (circulo) {
        animarEstacion(circulo);
    } else {
        stopAnimation();
        circle = null;
    }
};

document.getElementById('estacionSalida').addEventListener('input', alCambiarEstacion('salida'));
document.getElementById('estacionDestino').addEventListener('input', alCambiarEstacion('destino'));
  
  
  //Dibujamos el comaino
  //Codigo basado en el de arriba y en: https://konvajs.org/docs/animations/Moving.html
  window.animarTren = function (stage, layer, camino) {
    if (camino.length < 2) return;

    //colorearmos el caminito
    circulosCamino = camino.map(buscarCirculo).filter(c => c);
    circuloSalida = buscarCirculo(camino[0]);
    circuloDestino = buscarCirculo(camino[camino.length - 1]);
    pintarSeleccion();


   //dibujamos el tren tomas
    const imagenTren = new Image();
    imagenTren.onload = () => layer.batchDraw(); // redibuja cuando termine de cargar
    imagenTren.src = '/static/images/tren tomas.png';

    const ANCHO_TREN = 35;
    const ALTO_TREN = 35;

    const tren = new Konva.Image({
      image: imagenTren,
      x: 0,
      y: 0,
      width: ANCHO_TREN,
      height: ALTO_TREN,
      offsetX: ANCHO_TREN / 2,
      offsetY: ALTO_TREN / 2,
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
