
//source del codigo: https://konvajs.org/docs/sandbox/Zoom_Layer_On_hover.html

const photo = document.getElementById('foto_monterrey');
let layer;
let zoomActivo = false;

//Esto no esta en el src del codigo, solamente cambia el contenido del boton y despues dependiendo de si esta activado o no funciona lo de abajo
//Solo esto es escrito por mi (solo la introduccion de la funcion)
const toggleZoomButton = document.getElementById('toggleZoom')
toggleZoomButton.addEventListener('click', function () {
  zoomActivo = !zoomActivo;
  this.innerHTML = zoomActivo
  ? '<i data-feather="zoom-out"></i> Desactivar zoom'
  : '<i data-feather="zoom-in"></i> Activar zoom';

feather.replace();

  if (!zoomActivo && layer) {
    layer.scale({ x: 1, y: 1 });
    layer.position({ x: 0, y: 0 });
    layer.batchDraw();
  }
});

const imageObj = new Image();
imageObj.onload = function () {
  const { width, height } = photo.getBoundingClientRect();
  const stage = new Konva.Stage({
    container: 'container',
    width,
    height,
  });

  layer = new Konva.Layer();
  stage.add(layer);

  const backgroundImage = new Konva.Image({
    x: 0,
    y: 0,
    width,
    height,
    image: imageObj,
  });
  layer.add(backgroundImage);
  window.addMapCircle(stage, layer);
  if (Array.isArray(window.camino)) {
    window.animarTren(stage, layer, window.camino);
  }

  const zoomLevel = 2;
  layer.on('mouseenter', function () {
    if (!zoomActivo) return;
    layer.scale({
      x: zoomLevel,
      y: zoomLevel,
    });
  });

  layer.on('mousemove', function () {
    if (!zoomActivo) return;
    const pos = stage.getPointerPosition();
    if (!pos) return;
    layer.x(-pos.x);
    layer.y(-pos.y);
  });

  layer.on('mouseleave', function () {
    layer.x(0);
    layer.y(0);
    layer.scale({
      x: 1,
      y: 1,
    });
  });
};

imageObj.src = photo.src;