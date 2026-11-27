const mapa = document.getElementById("mapa-contenido");

const min =1;
const max =4;

const panzoom = Panzoom(mapa, {
    contain: "outside",
    minScale: min,
    maxScale: max,
});

const zoomInButton= document.getElementById("zoomInButton");
const zoomOutButton= document.getElementById("zoomOutButton");
const reset= document.getElementById("reset");
const barra= document.getElementById("barra");
const valor= document.getElementById("valor");

// Pinta la parte "llena" de la barra en azul y muestra el porcentaje
function actualizarBarra(escala){
    barra.value = escala;
    const porcentaje =((escala - min) /(max - min))* 100;
    barra.style.setProperty("--relleno", porcentaje + "%");
    valor.textContent = Math.round(escala* 100) + "%";
}

zoomIn.addEventListener("click", panzoom.zoomInButton);
zoomOut.addEventListener("click", panzoom.zoomOutButton);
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
