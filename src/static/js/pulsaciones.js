const partida = document.getElementById("estacionDestino");

let partidaAlternar = false;
const salida = document.getElementById("estacionSalida");
let salidaAlternar = false;
//apaño para evitar que se quede en rojo, abajo esta la explicacion
let partidaAnterior = "";
let salidaAnterior = "";

function obtenerElementoEstacion(nombre) {
    return document.getElementById(nombre.toLocaleLowerCase("es-MX"));
}

setInterval(() => {
    const estacsalida = salida.value;
        //mira si ha puesto algo
    if (!estacsalida) return;
    //un error que me encontre, si cambias justo en rojo se queda en rojo, añado esto para evitar eso
    if (salidaAnterior && salidaAnterior !== estacsalida) {
    const anterior = obtenerElementoEstacion(salidaAnterior);
    if (anterior) anterior.style.backgroundColor = "transparent";
}
salidaAnterior = estacsalida;
    // Busca el div cuyo id coincide con el nombre de la estación
const divEstacion = obtenerElementoEstacion(estacsalida);
    // Si no existe ese div, no hacemos nada
    if (!divEstacion) return;
    // Cambia entre rojo y transparente
    salidaAlternar = !salidaAlternar;
        //TODO CAMBIAR LOS COLORES SI ES FEO
    divEstacion.style.backgroundColor = salidaAlternar
        ? "red"
        : "transparent";
}, 500);

setInterval(() => {
    const estacpartida = partida.value;
    //mira si ha puesto algo
    if (!estacpartida) return;
    if (partidaAnterior && partidaAnterior !== estacpartida) {
        const anterior = obtenerElementoEstacion(partidaAnterior);
        if (anterior) anterior.style.backgroundColor = "transparent";
    }

    partidaAnterior = estacpartida;
    // Busca el div con ese nombre
    const divEstacion = obtenerElementoEstacion(estacpartida);
    //Si los nombres estan bien esto no seria necesario, pero por sia caso
    if (!divEstacion) return;
    //cambia color
    partidaAlternar = !partidaAlternar;
    //TODO CAMBIAR LOS COLORES SI ES FEO
    divEstacion.style.backgroundColor = partidaAlternar
        ? "red"
        : "transparent";

}, 500);

