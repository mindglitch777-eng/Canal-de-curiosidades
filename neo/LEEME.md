# NEO: cómo usarlo
- `fuente/neo.py` es el modelo (malla, materiales, rig, expresiones). `fuente/estudio.py` trae luces, fondo, cámara y render. `fuente/marca.py` hace el avatar. `neo.blend` es el mismo NEO ya armado, con un marcador por expresión.
- Instalar: `pip install bpy==5.3.1 pillow numpy fonttools brotli` (Python 3.13). Corre en CPU, sin GPU ni ventana.
- Animar: `n = neo.build(); n.expresion("neutral", frame=1); n.expresion("sorpresa", frame=12)`. También `n.ojos`, `n.mano`, `n.pie`, `n.rotar`, `n.luz_antenas`, todos con `frame=`.
- El brillo de ojos y antenas se agrega después del render (`estudio.resplandor`), porque el compositor de Blender pide GPU.
- Logo: `python ../logo/logo.py ../marca/fuente/Montserrat-ExtraBold.woff2 <salida>`.
- Regla de la biblia: no cambiar proporciones, colores, cara, antenas ni traje sin autorización.

**Diseño aprobado el 2026-12-22. No modificarlo sin autorización.**
