// Menú del celular
const boton = document.getElementById("menu-boton");
const menu = document.getElementById("menu");
function abrirMenu(abierto) {
  menu.classList.toggle("abierto", abierto);
  boton.setAttribute("aria-expanded", abierto);
}
boton.addEventListener("click", () => abrirMenu(!menu.classList.contains("abierto")));
menu.addEventListener("click", () => abrirMenu(false));

// Formulario: el navegador ya revisa los campos obligatorios antes de llegar aquí
document.getElementById("formulario").addEventListener("submit", (evento) => {
  evento.preventDefault();
  const nombre = document.getElementById("nombre").value.trim();
  // Demostración: para recibir los mensajes hay que conectarlo a un servicio de formularios.
  document.getElementById("respuesta").textContent =
    "Gracias, " + nombre + ". Esto es una demostración: el mensaje todavía no se envía.";
  evento.target.reset();
});

// No deja escribir números en el nombre ni letras en el teléfono
function permitirSolo(id, prohibidos) {
  document.getElementById(id).addEventListener("input", (evento) => {
    const campo = evento.target;
    const limpio = campo.value.replace(prohibidos, "");
    if (limpio !== campo.value) campo.value = limpio;
  });
}
permitirSolo("nombre", /[^\p{L}\p{M}' .-]/gu);
// Teléfono: el +56 va fuera del campo; aquí entran solo 9 números
const telefono = document.getElementById("telefono");
telefono.addEventListener("input", () => {
  let digitos = telefono.value.replace(/\D/g, "");
  if (digitos.length >= 11 && digitos.startsWith("56")) digitos = digitos.slice(2);
  telefono.value = digitos.slice(0, 9);
});

// Año del pie de página
document.getElementById("anio").textContent = new Date().getFullYear();

// Al tocar un precio, el formulario queda con ese servicio elegido
document.querySelectorAll("[data-servicio]").forEach((fila) => fila.addEventListener("click", () => {
  document.getElementById("servicio").value = fila.dataset.servicio;
  document.getElementById("contacto").scrollIntoView();
  document.getElementById("nombre").focus({ preventScroll: true });
}));

// Marca el día de hoy y avisa si está abierto (hora de Chile)
const ahora = new Date(new Date().toLocaleString("en-US", { timeZone: "America/Santiago" }));
const dia = ahora.getDay();
document.querySelector(`tr[data-dias*="${dia}"]`).classList.add("hoy");
const cierra = dia === 6 ? 18 : 20;
const abierto = dia !== 0 && ahora.getHours() >= 10 && ahora.getHours() < cierra;
const estado = document.getElementById("estado");
estado.textContent = abierto ? `Abierto ahora, hasta las ${cierra}:00` : "Cerrado ahora, pide tu hora igual";
estado.classList.toggle("abierto", abierto);
