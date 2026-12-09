# Web de Sibarys

Sitio estático (HTML + CSS + JS, sin build en Vercel).

Páginas: `index.html`, `servicios.html`, `flota.html`, `nosotros.html`, `clientes.html`, `contacto.html`.

Las páginas se generan con `python3 tools/generar.py` a partir de `tools/partes/`.
Para cambiar algo, editar el generador o las partes y volver a generar (no editar los .html a mano).

- Datos de contacto y redes: `CONTACTO` y `REDES` en `tools/generar.py`.
- WhatsApp de los botones y el formulario: constante `WHATSAPP` en `app.js`
  (formato internacional sin `+`, ej. `595981123456`).
- Ilustraciones de la flota: `img/flota/*.svg`.
