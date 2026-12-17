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
document.querySelector(`.dia[data-dias*="${dia}"]`).classList.add("hoy");
const cierra = dia === 6 ? 18 : 20;
const abierto = dia !== 0 && ahora.getHours() >= 10 && ahora.getHours() < cierra;
const estado = document.getElementById("estado");
estado.textContent = abierto ? `Abierto ahora, hasta las ${cierra}:00` : "Cerrado ahora, pide tu hora igual";
estado.classList.toggle("abierto", abierto);

// Carrusel en anillo 3D: las fotos giran alrededor del logo
const anillo = document.querySelector(".anillo");
if (anillo) {
  const rotor = anillo.querySelector(".rotor");
  const laminas = [...rotor.children];
  const n = laminas.length;
  const paso = 360 / n;
  const puntosCar = document.querySelector(".puntos-car");
  laminas.forEach(() => puntosCar.append(document.createElement("i")));
  const puntos = [...puntosCar.children];
  const sinMovimiento = matchMedia("(prefers-reduced-motion: reduce)").matches;
  let giro = 0;          // grados que lleva girado el anillo
  let destino = null;    // giro al que va una animación de flecha o punto
  let animacion = null;
  let pausado = false;
  let visible = true;
  let frente = -1;

  const medidas = () => {
    const chico = anillo.clientWidth < 700;
    const ancho = chico ? 170 : Math.min(330, anillo.clientWidth * .26);
    const alto = ancho * .82;
    const radio = Math.max(ancho * .5 / Math.tan(Math.PI / n), ancho * 1.25);
    anillo.style.setProperty("--ancho", ancho + "px");
    anillo.style.setProperty("--alto", alto + "px");
    laminas.forEach((l, i) => l.style.transform = `rotateY(${i * paso}deg) translateZ(${radio}px)`);
    rotor.dataset.radio = radio;
    anillo.style.setProperty("--radio", radio + "px");
    anillo.style.setProperty("--alza", alto * .12 + "px");
  };
  const pintar = () => {
    const radio = Number(rotor.dataset.radio);
    rotor.style.transform = `translateZ(${-radio}px) rotateY(${giro}deg)`;
    let mejor = 0, mejorCos = -2;
    laminas.forEach((l, i) => {
      const cos = Math.cos(((i * paso + giro) * Math.PI) / 180);
      l.firstElementChild.style.filter = `brightness(${(.3 + .7 * (cos + 1) / 2).toFixed(2)})`;
      if (cos > mejorCos) { mejorCos = cos; mejor = i; }
      l.classList.toggle("frente", cos > .8);
    });
    if (mejor !== frente) {
      frente = mejor;
      puntos.forEach((p, i) => p.classList.toggle("activa", i === frente));
    }
  };
  // Anima el giro hasta un destino (flechas y puntos)
  const girarA = (g) => {
    cancelAnimationFrame(animacion);
    const desde = giro, inicio = performance.now(), dur = 800;
    const paso1 = (t) => {
      const k = Math.min(1, (t - inicio) / dur);
      giro = desde + (g - desde) * (1 - Math.pow(1 - k, 3));
      pintar();
      if (k < 1) animacion = requestAnimationFrame(paso1); else { giro = g; animacion = null; pintar(); }
    };
    animacion = requestAnimationFrame(paso1);
  };
  const ir = (dir) => girarA(Math.round(giro / paso) * paso - dir * paso);
  document.querySelectorAll(".flecha").forEach((f) => f.addEventListener("click", () => ir(Number(f.dataset.dir))));
  puntos.forEach((p, i) => p.addEventListener("click", () => {
    let g = -i * paso;
    while (g - giro > 180) g -= 360;
    while (g - giro < -180) g += 360;
    girarA(g);
  }));
  rotor.addEventListener("keydown", (e) => {
    if (e.key === "ArrowRight") { e.preventDefault(); ir(1); }
    if (e.key === "ArrowLeft") { e.preventDefault(); ir(-1); }
  });

  // Arrastrar con el dedo o el mouse, y al soltar queda alineado
  let x0 = null, g0 = 0;
  anillo.addEventListener("pointerdown", (e) => { x0 = e.clientX; g0 = giro; cancelAnimationFrame(animacion); animacion = null; });
  window.addEventListener("pointermove", (e) => { if (x0 !== null) { giro = g0 + (e.clientX - x0) * .35; pintar(); } });
  window.addEventListener("pointerup", () => { if (x0 !== null) { x0 = null; girarA(Math.round(giro / paso) * paso); } });

  // Giro lento y continuo; se detiene al pasar el mouse, al arrastrar o si no se ve
  anillo.addEventListener("pointerenter", () => pausado = true);
  anillo.addEventListener("pointerleave", () => pausado = false);
  new IntersectionObserver(([en]) => visible = en.isIntersecting).observe(anillo);
  let antes = performance.now();
  const auto = (t) => {
    const dt = Math.min(.05, (t - antes) / 1000);
    antes = t;
    if (!sinMovimiento && visible && !pausado && x0 === null && !animacion) { giro -= dt * 7; pintar(); }
    requestAnimationFrame(auto);
  };
  medidas();
  pintar();
  requestAnimationFrame(auto);
  window.addEventListener("resize", () => { medidas(); pintar(); });
}
