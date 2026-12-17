# Black Rose Barbershop

Landing page de una barbería ficticia, hecha como **proyecto de exhibición** del curso de HTML, CSS y JavaScript. Antes se llamaba *El Corte*; fue rediseñada por completo con un sistema de diseño propio (negro, plata y rosa metálico). Los precios, horarios, nombres del equipo, opiniones, teléfono y dirección son de ejemplo.

## Funcionalidades principales

- **Portada** con foto a pantalla completa, estado en vivo ("Abierto ahora, hasta las 20:00", según la hora de Chile) y un medallón con el logo y el texto girando en bucle.
- **Nosotros** con cifras destacadas y foto.
- **Servicios y precios** en una rejilla de 3×2 con íconos; al tocar un servicio, el formulario queda con ese servicio elegido.
- **Equipo** con tarjetas de las cuatro barberas.
- **El local**: carrusel en anillo 3D, con las fotos girando alrededor del logo que flota al centro. Se mueve solo, con flechas, con puntos, arrastrando o con el teclado, y se detiene al pasar el mouse.
- **Opiniones** con puntajes y citas.
- **Horario** en tarjetas por día, con el día de hoy resaltado.
- **Preguntas frecuentes** en acordeón de dos columnas.
- **Formulario de reserva** con validación (el nombre no admite números, el teléfono acepta solo 9 dígitos y el +56 va fijo). Es de demostración: no envía los datos a ningún servidor.
- **Diseño adaptable** a celular, con menú desplegable, y respeto por la preferencia de "menos movimiento" del sistema.

## Stack tecnológico

- **HTML5**, **CSS3** (variables, grid, flexbox, transformaciones 3D, `backdrop-filter`) y **JavaScript** sin librerías.
- Sin framework, sin dependencias y sin paso de compilación.
- Tipografías de Google Fonts: **Cormorant Garamond** (títulos) y **Montserrat** (texto).
- Despliegue en **Vercel**, conectado a este repositorio.

## Herramientas de IA utilizadas

- **Claude Code** (Anthropic, modelo Claude Sonnet 5.5): programación del sitio, rediseño por secciones, vectorización y recreación del logo, y armado del sistema de diseño.
- **ChatGPT**: concepto inicial del logo, usado como referencia para el rediseño.
- **Generadores de imágenes con IA**: las fotos de las barberas, el local y el banner final.
- **VectorCraft** y **FigCraft**: logo vectorial y sistema de diseño (`sistema-de-diseno/`).

## Requisitos de instalación

- Un navegador moderno (Chrome, Safari, Edge o Firefox actualizados).
- Opcional, para servirlo en local: **Python 3** o **Node.js**.
- No hay que instalar dependencias.

## Ejecutar el proyecto localmente

1. Clona el repositorio:

   ```bash
   git clone https://github.com/ArtThur95/el-corte-barberia.git
   cd el-corte-barberia
   git checkout dev
   ```

2. Ábrelo de una de estas formas:

   - Haz doble clic en `index.html`; o
   - sírvelo en local con Python: `python3 -m http.server 5500` y entra a <http://localhost:5500>; o
   - con Node: `npx serve .`

## Variables de entorno

Ninguna. El proyecto es estático, no usa claves, tokens ni servicios externos con credenciales, así que no necesita archivo `.env`.

## Estructura

```
index.html            Contenido de la página
css/estilos.css       Sistema de diseño y estilos de cada sección
js/script.js          Menú, formulario, horario y carrusel 3D
img/                  Fotos optimizadas y logo
sistema-de-diseno/    Sistema de diseño (FigCraft) y logos en vectores
```

Las fotos originales de mayor peso viven en `originales/`, una carpeta local que no se sube al repositorio.

## Ramas

- `dev`: desarrollo.
- `staging`: revisión antes de publicar.
- `main`: lo que se publica; cada cambio aquí se despliega solo en Vercel.

## Demo

<https://el-corte-barberia.vercel.app>

> La demo sigue mostrando la versión anterior (*El Corte*) mientras el rediseño Black Rose no llegue a `main`.
