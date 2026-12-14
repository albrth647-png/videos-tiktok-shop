# Bitácora de videos

Cada versión del video queda guardada aquí. Cada render deja su hoja de
miniaturas en `evidencias/run-<número>/sheet.png`. La última está en
`evidencias/actual.png`.

## v1 — primer render (run 49377650663)

- 4 escenas, 20 s.
- Foto `product1.png`: era un retrato en blanco y negro, no un producto.
- Textos genéricos: "Producto Premium", "$19.99".
- Sin música. Sin subtítulos.
- Resultado: MP4 de 2.63 MB. Sirvió para probar el motor.

## v2 — licuadora portátil (actual)

Cambios:

- Producto de muestra: licuadora portátil USB.
- 8 fotos generadas con FLUX (Cloudflare Workers AI), estilo profesional.
- 6 escenas, 24 s:
  1. 0-3 s gancho
  2. 3-7 s problema
  3. 7-12 s producto
  4. 12-17 s beneficios (4 cortes de 1.3 s)
  5. 17-21 s oferta (precio tachado + nuevo)
  6. 21-24 s llamado a la acción
- Subtítulos palabra por palabra, grandes, con sombra.
- Música de fondo generada por código (`tools/music.py`) y mezclada con la voz.
- Barra de progreso abajo.
- Guion nuevo en `voice.txt`, voz `es-AR-TomasNeural`.

Pendiente de revisar: hoja de miniaturas del run.
