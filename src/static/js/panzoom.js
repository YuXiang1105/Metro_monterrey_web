const mapa = document.getElementById("mapa-contenido");

const min =1;
const max=4;

const panzoom = Panzoom(mapa, {
    contain: "outside",
    minScale: min,
    maxScale: max,
});

const zoomIn= document.getElementById("zoomIn");
const zoomOut= document.getElementById("zoomOut");
const reset= document.getElementById("reset");
const barra= document.getElementById("barra");
const valor= document.getElementById("valor");

// Pinta la parte "llena" de la barra en azul y muestra el porcentaje
function actualizarSlider(escala){
    barra.value = escala;
    const porcentaje =((escala - min) /max - min)) * 100;
    barra.style.setProperty("--relleno", porcentaje + "%");
    valor.textContent = Math.round(escala * 100) + "%";
}

zoomIn.addEventListener("click", panzoom.zoomIn);
zoomOut.addEventListener("click", panzoom.zoomOut);
reset.addEventListener("click", panzoom.reset);

// Mover la barra hace zoom en el mapa
barra.addEventListener("input", function (){
    panzoom.zoom(parseFloat(barra.value), { animate: false});
});

//Actualizo la barra cuando lo necesito
mapa.addEventListener("panzoomchange", function (evento){
    actualizarBarra(evento.detail.scale);
});

actualizarBarra(panzoom.getScale());
