# Cómo se hace
Usa la base de plastilina (`base_plastilina`, en los archivos del proyecto): copiar `eiffel.py` y `eiffel.glsl` a su `src/` y correr desde ahí:

    python eiffel.py voz
    python eiffel.py prueba hoja.jpg 0 2.4 24.2 41.9
    python eiffel.py sonido
    python eiffel.py cuadros 0 9999
    python eiffel.py arma salida.mp4

La voz ya está grabada (`build/nar_eiffel.wav`); los cortes están en `cortes_eiffel.json`.

## Reutilizable, en `eiffel.glsl`
- `gente(...)`, ampliada del video 24. Tipos nuevos: 8 estafador (con `lf`: banda, sin bigote, traje de preso, sombrero que se levanta), 9 señor inseguro (`verde` lo pone colorado), 10 policía, 11 millonario.
- `torre` con cara (se desarma, se inclina), `paris` de fondo, `pez` con anteojos, `contrato`, `diario`, `etiqueta` de precio, `pluma`, `valija` con billetes, `lluvia` de billetes.
- En `eiffel.py`: hotel con columnas y araña, celda con rejas, camino con montañas, despertador, cartel de prohibido. Los textos impresos (contrato, diario, etiqueta) se dibujan con `_atlas`, y ningún cartel puede salirse del ancho.
