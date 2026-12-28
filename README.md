# Página web de Sivelta

- Página general: `index.html` (español) y `en/index.html` (inglés). No se editan a mano: salen de `armar.py`.
- `programas.json`: lista de programas. Los que tienen `carpeta` llevan sección y enlace; los demás aparecen como próximos. Después de cambiarla: `python3 armar.py`.
- `marca/`: logo general de Sivelta. `marca/motion/` y `marca/studio/`: logos de Sivelta Motion y Sivelta Studio.
- `lyrics/`: página de Sivelta Lyrics.
  - `lyrics/datos.js`: enlace de descarga, enlaces de pago y correo de soporte. Lo usan las dos páginas. Mientras estén vacíos, los botones dicen «pronto».
  - `lyrics/armar.py`: textos en español e inglés. Después de cambiarlos: `cd lyrics && python3 armar.py`.
- `studio/`: página de Sivelta Studio. Tiene los mismos archivos: `datos.js` y `armar.py`.
- `condiciones.html` y `en/terms.html`: llevan de las direcciones viejas a las nuevas.
