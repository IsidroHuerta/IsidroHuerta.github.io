# Presentaciones rediseñadas

Herramientas para generar las páginas de las presentaciones del apartado **Contenido**.

- `decks/<nombre>.py`: contenido y estilo de cada presentación (`DECK = {...}`).
- `generar.py`: crea `presentaciones/<slug>/index.html` a partir de un deck.
- `catalogo.py`: agrega la presentación al catálogo (y con `--portada`, a la sección Contenido de la portada).
- `fuentes/`: texto extraído de las presentaciones originales de Isidro en SlideShare.
- Imágenes: `img/presentaciones/` (generadas en Figma, archivo "Cenit · Imágenes para presentaciones").

```bash
python3 herramientas/presentaciones/generar.py . herramientas/presentaciones/decks/planes.py
python3 herramientas/presentaciones/catalogo.py . herramientas/presentaciones/decks/planes.py
```

Tipos de lámina: fotoportada, pase, mitad, fotodato, sobre, cierre, idea, pregunta, dato, curva, red, capas, triada, roles, linea, especie, especies, cifras, lista, ciclo, escalera, onda, respira, escena, ficha, versus, paso, tareas, agenda.
Los estilos están en `css/cenit.css` (sección "PRESENTACIONES REDISEÑADAS").

Hechas: Planes, Airports and Life · Crecimiento compuesto · Trabajo en equipo · Acercamiento en comunicación · Una historia del universo · Respiración y ondas cerebrales · Cliente interno · Administración del tiempo.
Pendientes: ninguna. Administración del tiempo es la parte I y Cliente interno la parte II de la historia de Raquel Vega.
