# Black Rose Barbershop · Design System Context v1.0
Rubro: Barbería. Última actualización: diciembre 2026. Sale de configs/black-rose.json y de las capturas del sitio.
Úsalo así: "Usa este Design System Context para crear <pieza>. Usa solo los tokens, componentes y reglas del documento. No inventes estilos nuevos."

## 1. Color (tokens)
| Token | Valor | Uso |
|---|---|---|
| --color-primary | #DA8C9C | Acción principal |
| --color-on-primary | #0B0B0D | Texto sobre primario |
| --color-accent | #884858 | Destacados |
| --color-bg | #0B0B0C | Fondo de página |
| --color-surface | #131314 | Tarjetas y bloques |
| --color-surface-2 | #1D1D1E | Campos y elevación |
| --color-text | #D8D8D8 | Texto principal |
| --color-text-muted | #A0A0A0 | Texto secundario |
| --color-border | #232327 | Líneas |

Estados (propuesta): éxito #4CC38A, aviso #F2B84B, error #F06A6A, info #6AA6F8.
Proporción: 70 % fondos y superficies, 20 % texto, 10 % acento.

## 2. Tipografía
- Títulos: Cormorant Garamond (Bold). Texto: Montserrat (Regular), énfasis en Medium.
- Display: 96 / 104 px
- H1: 64 / 72 px
- H2: 44 / 52 px
- H3: 30 / 38 px
- H4: 20 / 28 px
- Cuerpo L: 18 / 30 px
- Cuerpo: 16 / 26 px
- Pequeño: 13 / 20 px
- Etiqueta: 12 / 16 px
- Botón: 14 / 20 px

## 3. Espaciado, forma y capas
- Espaciado (base 8): 4, 8, 16, 24, 32, 48, 64 px. Entre secciones 120 / 80 / 60 px (escritorio / tablet / móvil).
- Radios: campo 14 px, tarjeta 20 px, botón 999 px (completamente redondeado).
- Borde: 1,5 px en #232327; 2 px en #DA8C9C cuando el elemento está activo o seleccionado.
- Capas (propuesta, sin sombras): fondo #0B0B0C, superficie #131314, superficie 2 #1D1D1E.
- Movimiento (propuesta): 150 / 300 / 500 ms, ease-out cubic-bezier(.2,.8,.2,1). Reducir con prefers-reduced-motion.
- Breakpoints (propuesta): móvil < 768, tablet 768–1023, laptop 1024–1439, escritorio ≥ 1440. Grilla de 12 / 8 / 4 columnas.

## 4. Componentes y estados
- Botón: variantes primario, contorno y texto; estados normal, hover, active, focus (anillo de 2 px en #DA8C9C), desactivado y cargando. Alto mínimo 44 px en móvil.
- Campo: default, focus, rellenado, error (texto de ayuda en rojo de error), desactivado. Siempre con etiqueta visible.
- Etiquetas: rubro, nuevo, éxito, aviso, error, agotado.
- Tarjeta: normal, hover (borde hacia el primario) y seleccionada (borde de 2 px en primario).
- Acordeón, ventana modal, alertas (éxito y error con texto, ícono y borde) y ayuda contextual.
- Botón principal: «Reservar mi hora». Secundario: «Pedir hora».

## 5. Patrones de sección
Hero, beneficios, tarjetas destacadas, preguntas frecuentes, llamada a la acción y formulario. Se arman solo con los componentes anteriores.

## 6. Reglas
Sí puedes:
- Usar solo los colores del sistema. El primario es #DA8C9C.
- Títulos en Cormorant Garamond y texto en Montserrat.
- Botones con radio pill, tarjetas 20 y campos 14.
- Un solo botón primario por pantalla.
- Borde de 1,5 px en el tono de línea y 2 px en el color primario cuando está activo.
- Armar secciones nuevas con componentes que ya existen.
- Revisar cada pieza en escritorio y celular.
- Comprobar el contraste de cualquier combinación nueva.

No puedes:
- Agregar colores que no estén en la paleta.
- Mezclar otras tipografías.
- Cambiar los radios según la sección.
- Usar el color primario como fondo de bloques grandes.
- Poner sombras, degradados o efectos que el sitio no usa.
- Crear un componente nuevo sin probar antes una variante.
- Comunicar un estado solo con color.
- Cambiar la marca para seguir una moda.

## 7. ¿Reutilizar, extender o crear?
- Reutilizar: mismo objetivo y estilo, solo cambia el contenido.
- Extender: es el mismo componente con una variante de tamaño, contenido o disposición.
- Crear: función nueva que ningún componente cubre. Antes se prueba con una variante.
